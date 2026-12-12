"""Enumerate simple random six-firm subsets of the frozen 25-firm dev comparison."""
from itertools import combinations
import json
from math import comb, fsum, isclose
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import forecast
import forecast_metrics as metrics
import forecast_panel

SIZE = 6
KEYS = ("scaled_abs_error", "factor_two_rate", "sign_error_rate")


def _dev_deltas():
    report = forecast_panel.replay("panel50", "dev")
    cases = report["cases"]
    inputs = forecast.cases("dev", "panel50")
    if (len(cases) != 25 or len({r["firm"] for r in cases.values()}) != 25
            or set(cases) != set(inputs) or any(r["split"] != "dev" for r in cases.values())):
        raise ValueError("需要冻结开发集的 25 家不同公司")
    values = []
    for key, case in cases.items():
        row = inputs[key]
        packet = forecast.packet(row)
        y = case["actual_millions"] / (row["revenue"] / 100)
        base = metrics.score(packet["t_minus_1_profit"], packet["t_profit"], y, case["baseline"])
        values.append(tuple(case["errors"][k] - base[k] for k in KEYS))
    full = report["groups"]["dev"]["delta"]
    if any(not isclose(fsum(col) / len(values), full[k], abs_tol=metrics.EPS)
           for k, col in zip(KEYS, zip(*values))):
        raise ValueError("逐题复算与全开发组不符")
    return values


def _sign(x):
    return int(x > metrics.EPS) - int(x < -metrics.EPS)


def audit():
    rows = _dev_deltas()
    n = len(rows)
    count = comb(n, SIZE)
    full = [fsum(col) / n for col in zip(*rows)]
    signs = tuple(map(_sign, full))
    draws = [[] for _ in KEYS]
    agree = 0
    for sample in combinations(rows, SIZE):
        deltas = [fsum(col) / SIZE for col in zip(*sample)]
        agree += tuple(map(_sign, deltas)) == signs
        for column, value in zip(draws, deltas):
            column.append(value)
    summaries = {}
    for key, reference, sign, values in zip(KEYS, full, signs, draws):
        values.sort()
        summaries[key] = {
            "dev_delta": reference,
            "same_direction": sum(_sign(v) == sign for v in values) / count,
            "opposite_direction": sum(_sign(v) * sign < 0 for v in values) / count,
            "tie": sum(_sign(v) == 0 for v in values) / count,
            "delta_percentiles": {f"p{p}": values[(p * count - 1) // 100] for p in (5, 50, 95)},
        }
    return {
        "scope": "panel50 开发组冻结试跑对 growth5，简单随机无放回。仅描述这组答卷，不推断新模型或固定快测名单。",
        "definition": "差值为候选减基线，仅倍数命中率越高越好。分位数按累计频数首次达到所给比例的差值取值。",
        "firms": n, "sample_size": SIZE, "subsets": count,
        "detection_note": "若有 K 家退步，抽中至少一家且能逐题完全识别的概率。不保证样本均值能显示退步。",
        "hit_at_least_one_by_k": {str(k): 1 - comb(n - k, SIZE) / count for k in (1, 3, 5)},
        "metrics": summaries, "all_three_directions_match": agree / count,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), ensure_ascii=False, indent=2, allow_nan=False))
