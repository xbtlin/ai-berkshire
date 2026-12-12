"""Paired ten-year profit replay. Lower errors are better. No model votes or composite score."""
from __future__ import annotations

from collections import defaultdict
from math import fsum
import random

import forecast

SEED = 20261213
EPS = 1e-12
SIDES = ("baseline", "candidate")


def validate_prediction(prediction):
    forecast.exact(prediction, (*forecast.LEVELS, "p_loss"), "十年预测")
    p = forecast.number(prediction["p_loss"], 0, 1)
    values = [forecast.number(prediction[key]) for key in forecast.LEVELS]
    if values != sorted(values):
        raise ValueError("净利润分位数交叉")
    for value, q in zip(values, (0.1, 0.5, 0.9)):
        if (value < 0 and p < q) or (value >= 0 and p > q):
            raise ValueError("净利润分位数与亏损概率矛盾")


def score(prev, base, actual, prediction):
    """All profits are expressed in units of 1% of starting revenue."""
    validate_prediction(prediction)
    s = forecast.scale({"t_minus_1_profit": forecast.number(prev), "t_profit": forecast.number(base)})
    y = forecast.number(actual)
    lo, mid, hi = (prediction[key] for key in forecast.LEVELS)
    error = abs(y - mid)
    same_sign = (mid > 0) - (mid < 0) == (y > 0) - (y < 0)
    return {
        "scaled_abs_error": error / s,
        "scaled_wis": (0.5 * error + 0.1 * forecast.interval_score(lo, hi, y)) / (1.5 * s),
        "brier": (prediction["p_loss"] - int(y < 0)) ** 2,
        "sign_error_rate": int(not same_sign),
        "factor_two_rate": int(same_sign and abs(y) <= 2 * abs(mid) and abs(mid) <= 2 * abs(y)),
        "coverage": int(lo <= y <= hi),
        "scaled_width": (hi - lo) / s,
    }


def _mean(values):
    return fsum(values) / len(values)


def _transitions(pairs):
    """Post-outcome counts per company-window. Only 'firms' deduplicates CIKs."""
    buckets = {"profit_to_loss": [], "loss_to_nonloss": [],
               "profit_to_nonloss": [], "loss_to_loss": []}
    for p in pairs:
        start = "loss" if p["base_loss"] else "profit"
        end = "loss" if p["actual"] < 0 else "nonloss"
        buckets[f"{start}_to_{end}"].append(p)
    out = {}
    for key, rows in buckets.items():
        bucket = out[key] = {"n": len(rows), "firms": len({p["cik"] for p in rows})}
        for side in SIDES:
            bucket[side] = {
                "predicted_losses": sum(p[f"{side}_p50"] < 0 for p in rows),
                "mean_p_loss": _mean([p[f"{side}_p_loss"] for p in rows]) if rows else None,
            }
    return out


def _summary(pairs):
    # Aggregate within each firm FIRST, including when the slice has an unbalanced panel.
    firms = defaultdict(list)
    for pair in pairs:
        firms[pair["cik"]].append(pair)
    out = {"n": len(pairs), "firms": len(firms), "transitions": _transitions(pairs)}
    for side in (*SIDES, "delta"):
        out[side] = {
            key: _mean([_mean([p[side][key] for p in group]) for group in firms.values()])
            for key in pairs[0][side]
        }
    return out


def _bootstrap(pairs, rounds):
    """Resample matched company deltas, keeping overlapping windows together."""
    per_firm = defaultdict(list)
    for pair in pairs:
        per_firm[pair["cik"]].append(pair["delta"]["scaled_abs_error"])
    deltas = sorted(_mean(values) for values in per_firm.values())
    rng = random.Random(SEED)
    draws = sorted(_mean(rng.choices(deltas, k=len(deltas))) for _ in range(rounds))
    tail = (rounds - 1) // 40
    return {"ci95": [draws[tail], draws[-1 - tail]],
            "delta_without_best_firm": _mean(deltas[1:]) if len(deltas) > 1 else None}


def _issues(groups, rounds):
    reasons = []
    if "validation" not in groups or "dev" not in groups:
        reasons.append("未同时评测开发组与公开验证组")
    if "validation" not in groups:
        return reasons
    v = groups["validation"]
    if v["firms"] < 30:
        reasons.append(f"验证组仅 {v['firms']} 家公司，少于 30 家")
    if rounds < 1000:
        reasons.append("重抽样少于 1000 次")
    if len(v["by_year"]) < 2 or len(v["by_base"]) < 2:
        reasons.append("验证组需至少两个起点，同时覆盖基期亏损与非亏损公司")
    if v["delta"]["scaled_abs_error"] >= -EPS or v["ci95"][1] >= -EPS:
        reasons.append("验证组利润绝对误差未可靠下降")
    if v["delta_without_best_firm"] is None or v["delta_without_best_firm"] >= -EPS:
        reasons.append("移除改善最大的公司后验证组无增益")
    for label, subset in {**v["by_year"], **v["by_base"]}.items():
        if subset["delta"]["scaled_abs_error"] > EPS:
            reasons.append(f"验证组 {label} 的利润绝对误差增加")
    for key in ("scaled_wis", "brier", "sign_error_rate", "factor_two_rate"):
        if v["delta"][key] * (-1 if key == "factor_two_rate" else 1) > EPS:
            reasons.append(f"验证组 {key} 退步")
    return reasons


def compare(rows, *, rounds=2000):
    """Score complete pairs. The caller checks membership against a frozen case manifest."""
    if not isinstance(rows, (list, tuple)) or not rows or type(rounds) is not int or rounds < 1:
        raise ValueError("配对题目不能为空，重抽样次数应为正整数")
    pairs, seen, splits = [], set(), {}
    for row in rows:
        if not isinstance(row, dict) or not {"cik", "year", "split", "prev", "base", "actual", *SIDES} <= row.keys():
            raise ValueError("配对字段不完整")
        cik, year, split = row["cik"], row["year"], row["split"]
        if (not isinstance(cik, str) or not cik.strip() or cik != cik.strip()
                or type(year) is not int or split not in ("dev", "validation")):
            raise ValueError("公司、起点年份或分组无效")
        if cik.isdecimal():
            cik = str(int(cik))
        if (cik, year) in seen or splits.setdefault(cik, split) != split:
            raise ValueError("同公司同年重复，或同公司跨分组")
        seen.add((cik, year))
        a, b = (score(row["prev"], row["base"], row["actual"], row[side]) for side in SIDES)
        pairs.append(dict(cik=cik, year=year, split=split, base_loss=row["base"] < 0,
                          baseline=a, candidate=b, delta={key: b[key] - a[key] for key in a},
                          actual=row["actual"], baseline_p50=row["baseline"]["p50"],
                          candidate_p50=row["candidate"]["p50"], baseline_p_loss=row["baseline"]["p_loss"],
                          candidate_p_loss=row["candidate"]["p_loss"]))
    groups = {}
    for name in ("all", "dev", "validation"):
        subset = [p for p in pairs if name == "all" or p["split"] == name]
        if not subset:
            continue
        result = groups[name] = _summary(subset)
        by_year, by_base = defaultdict(list), defaultdict(list)
        for p in subset:
            by_year[str(p["year"])].append(p)
            by_base["loss" if p["base_loss"] else "nonloss"].append(p)
        result["by_year"] = {k: _summary(v) for k, v in sorted(by_year.items())}
        result["by_base"] = {k: _summary(v) for k, v in sorted(by_base.items())}
        if name == "validation":
            result.update(_bootstrap(subset, rounds))
    issues = _issues(groups, rounds)
    regressions = sorted((p for p in pairs if p["delta"]["scaled_abs_error"] > EPS),
                         key=lambda p: (-p["delta"]["scaled_abs_error"], p["cik"], p["year"]))
    return {"decision": "HOLD" if issues else "REVIEW", "automatic_promotion": False,
            "transition_unit": "事后诊断按公司×起点逐行统计，仅 firms 按公司去重。零利润归入非亏损。",
            "reasons": issues, "rounds": rounds, "seed": SEED, "groups": groups,
            "worst_regressions": regressions[:5]}
