"""Frozen public panel. Inputs and outcomes are separate, including in the SEC extracts."""
from __future__ import annotations

from calendar import monthrange
from collections import Counter
import csv
import hashlib
from datetime import date
import re

import forecast as f
import forecast_metrics as metrics

ROOT = f.DATA / "panel"
SUITES = ("pilot12", "panel50", "multi")
SEC_YEARS = (2012, 2013, 2014)
NUMERIC_PROMPT = """仅依据各题独立材料，预测十年后单年归母净利润的三个分位数和亏损概率。
T 年收入设为 100，所有利润均以同一尺度表示。只输出以题号为键的 JSON，每题仅含 p10、p50、p90、p_loss
四个数，p_loss 是利润严格小于零的概率，取 0 到 1。禁止使用外部资料、真实身份、年份和后续事件。"""
CONTEXT = {
    "NetCashProvidedByUsedInOperatingActivities": "全年经营活动现金流量净额",
    "ResearchAndDevelopmentExpense": "本期列支的研发费用",
    "PaymentsToAcquirePropertyPlantAndEquipment": "本期购置固定资产等支付的现金",
    "OperatingIncomeLoss": "本期营业利润（亏损为负）",
    "Assets": "期末资产总额",
    "Liabilities": "期末负债总额",
    "StockholdersEquity": "期末归母股东权益",
}


def _frozen(*names):
    # Check only the files needed at this stage. A packet export must never read labels.
    frozen = f.read(ROOT / "freeze.json")
    for name in names:
        data = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(data).hexdigest() != frozen[name]:
            raise ValueError(f"{name} 与冻结版本不符，请复核数据并另行版本化")


def _millions(row, field):
    if type(row["unit"]) is not int or row["unit"] not in (1, 1000, 1000000, 10000000):
        raise ValueError("无效报表单位")
    return f.number(row[field], -1e16, 1e16) * row["unit"] / 1e6


def table(name, *keys):
    with (ROOT / name).open(encoding="utf-8", newline="") as handle:
        rows = {}
        for r in csv.DictReader(handle):
            key = tuple(r[k] for k in keys)
            if key in rows or None in r or None in r.values():
                raise ValueError(f"{name} 重复记录或缺列 {key}")
            rows[key] = r
        return rows


def _sec_url(cik, accession):
    if not re.fullmatch(r"\d{10}-\d\d-\d{6}", accession):
        raise ValueError("无效的 SEC 文件编号")
    return (f"https://www.sec.gov/Archives/edgar/data/{cik}/"
            f"{accession.replace('-', '')}/{accession}-index.html")


def _sec_row(row):
    revenue = f.number(int(row["revenue"]), 1, 1e15)
    drivers = [f"{label}相当于本期营业收入的{int(row[key])/revenue:.2%}。"
               for key, label in CONTEXT.items() if row[key]][:2]
    if row["revenue_tag"] not in ("Revenues", "SalesRevenueNet"):
        raise ValueError("收入标签超出白名单")
    return dict(company=row["name"], ticker="CIK" + row["cik"], currency="USD",
                url=_sec_url(row["cik"], row["adsh"]), locator=row["revenue_tag"] + ", NetIncomeLoss",
                published=row["filed"], drivers=drivers,
                **{k: int(row[k]) / 1e6 for k in ("prev_revenue", "prev_profit", "revenue", "profit")})


def _source(row, year, month):
    end = date(year, month, monthrange(year, month)[1])
    if row["ticker"].startswith("CIK") and date.fromisoformat(row["published"]) > date(year + 1, 3, 31):
        raise ValueError("所选 SEC 季度与披露日期不匹配")
    if not end < date.fromisoformat(row["published"]) <= date(year + 1, 6, 30):
        raise ValueError("披露日期与财年不匹配")
    if not row["url"].startswith("https://") or not row["locator"].strip():
        raise ValueError("缺少原始披露或定位")
    f.number(row["profit"])


def _key(firm, year):
    # The exported ID does not expose the sampling order, cohort, split or issuer.
    return "Q" + f.digest(["profit50", firm, year])[:10]


def inputs(suite="panel50"):
    """Never opens target files. Monetary amounts internally use millions of reporting currency."""
    if suite not in ("panel50", "multi"):
        raise ValueError("未知面板")
    _frozen("../inputs.json", "firms.csv", "international_inputs.json", "sec_inputs.csv")
    firms = table("firms.csv", "firm")
    old = f.cases()
    world = f.read(ROOT / "international_inputs.json")
    sec = table("sec_inputs.csv", "cik", "year")
    f.exact(firms, {(i,) for i in [*old, *world]} | {(cik,) for cik, y in sec}, "样本清单")
    f.exact(sec, {(cik, str(y)) for cik, in firms if cik.isdecimal() for y in SEC_YEARS}, "跨年原始披露")
    if Counter(r["split"] for r in firms.values()) != {"dev": 25, "validation": 25}:
        raise ValueError("分组应各 25 家")
    out = {}
    for (firm,), meta in firms.items():
        if not all(meta.values()):
            raise ValueError("行业、地区或分组缺失")
        years = SEC_YEARS if firm.isdecimal() and suite == "multi" else (2014,)
        for y in years:
            if firm in old:
                row = old[firm].copy()
                if meta["split"] != row["split"]:
                    raise ValueError("原试跑分组变动")
                row["prev_revenue"] = row.pop("revenue_2013")
                row["prev_profit"] = row.pop("profit_2013")
                month = date.fromisoformat(row["period_end"]).month
            elif firm.isdecimal():
                row = _sec_row(sec[firm, str(y)])
                month = 12  # SEC archive rounds to month end
            else:
                r = world[firm]
                month = r["month"]
                row = dict(company=r["company"], ticker=r["ticker"], currency=r["currency"],
                           published=r["filed"], url=r["source"], locator=r["locator"], drivers=r["drivers"],
                           **{k: _millions(r, k) for k in ("prev_revenue", "prev_profit", "revenue", "profit")})
            row.update(meta, year=y, month=month)
            _source(row, y, month)
            f.number(row["revenue"], 1e-6)
            f.number(row["prev_revenue"], 1e-6)
            f.number(row["prev_profit"])
            if (len(row["drivers"]) != 2 or len(set(row["drivers"])) != 2
                    or min(map(len, row["drivers"])) < 8 or not re.fullmatch("[A-Z]{3}", row["currency"])):
                raise ValueError(f"{firm} 缺少经营依据或币种")
            out[_key(firm, y)] = row
    names = {r["company"].strip().casefold() for r in out.values() if r["year"] == 2014}
    expected = 50 + (2 * len(sec) // 3 if suite == "multi" else 0)
    if len(names) != 50 or len({r["ticker"] for r in out.values()}) != 50 or len(out) != expected:
        raise ValueError("公司重复或题号冲突")
    f._anonymous(" ".join(s for row in out.values() for s in (row["sector"], *row["drivers"])), out.values())
    return dict(sorted(out.items()))


def outcomes(universe):
    _frozen("../outcomes.json", "international_outcomes.json", "sec_outcomes.csv")
    old = f.read(f.DATA / "outcomes.json")
    world = f.read(ROOT / "international_outcomes.json")
    sec = table("sec_outcomes.csv", "cik", "year")
    f.exact(old, {r["firm"] for r in universe.values() if r["firm"].startswith("H")}, "原试跑结局")
    f.exact(world, {r["firm"] for r in universe.values() if r["firm"].startswith("I")}, "跨市场结局")
    f.exact(sec, {(r["firm"], str(y)) for r in universe.values() if r["firm"].isdecimal()
                  for y in SEC_YEARS}, "SEC 结局")
    out = {}
    for qid, row in universe.items():
        firm, year = row["firm"], row["year"]
        if firm.isdecimal():
            r = sec[firm, str(year)]
            label = dict(ticker="CIK" + r["cik"], published=r["target_filed"],
                         url=_sec_url(firm, r["target_adsh"]), locator="NetIncomeLoss",
                         profit=int(r["target_profit"]) / 1e6)
        elif firm in old:
            label = old[firm]
        else:
            r = world[firm]
            if row["currency"] != r["currency"]:
                raise ValueError("两端币种不同")
            label = dict(ticker=r["ticker"], published=r["target_filed"], url=r["target_source"],
                         locator=r["note"], profit=_millions(r, "target_profit"))
        if label["ticker"] != row["ticker"]:
            raise ValueError("结局身份不符")
        _source(label, year + 10, row["month"])
        out[qid] = label
    return out


def predictions(run):
    return {k: dict(p_loss=v["loss_probability"], **{q: v[q]["profit"] for q in f.LEVELS})
            for k, v in run["answers"].items()}


def paired(rows, labels, baseline, candidate):
    pairs = []
    for predictions_by_id in (baseline, candidate):
        f.exact(predictions_by_id, rows, "成对预测")
    for key, r in rows.items():
        packet = f.packet(r)
        pairs.append(dict(cik=r["firm"], year=r["year"], split=r["split"],
                          prev=packet["t_minus_1_profit"], base=packet["t_profit"],
                          actual=labels[key]["profit"] / (r["revenue"] / 100),
                          baseline=baseline[key], candidate=candidate[key]))
    report = metrics.compare(pairs)
    if len(report["groups"]) == 2:  # only one split was submitted
        del report["groups"]["all"]
    return report


def replay(suite="multi", split="all", *, path=None, against="growth5"):
    """Validate the whole specified submission before reading even one outcome."""
    rows = f.cases(split, suite)
    if path:
        candidate = f.read(path)
    else:
        _frozen("trial.json")
        submitted = f.read(ROOT / "trial.json")
        f.exact(submitted, inputs("multi"), "冻结试跑")
        candidate = {k: submitted[k] for k in rows}
    return diagnose(rows, candidate, suite, split, against, "import" if path else "frozen-trial")


def diagnose(rows, candidate, suite, split, against, source):
    f.exact(candidate, rows, "数值答卷")
    for item in candidate.values():
        metrics.validate_prediction(item)
    naive = {key: f.naive(f.packet(r), against) for key, r in rows.items()}
    baseline = predictions({"answers": naive})
    labels = outcomes(inputs(suite))
    result = paired(rows, labels, baseline, candidate)
    detail = {}
    for key, r in rows.items():
        p, y = f.packet(r), labels[key]["profit"]
        unit = r["revenue"] / 100
        pred = candidate[key]
        detail[key] = dict(firm=r["firm"], company=r["company"], year=r["year"], split=r["split"],
                           region=r["region"], industry=r["industry"], currency=r["currency"],
                           source=r["url"], target_source=labels[key]["url"],
                           actual_millions=y, p50_millions=unit * pred["p50"],
                           absolute_error_millions=abs(unit * pred["p50"] - y),
                           baseline=baseline[key], candidate=pred,
                           errors=metrics.score(p["t_minus_1_profit"], p["t_profit"], y / unit, pred))
    result.update(suite=suite, split=split, sha256=f.protocol(suite), predictions_sha256=f.digest(candidate),
                  source=source, against=against, cases=detail,
                  decision="HOLD", total=None)
    result["reasons"].append("公开数值回放，无完整盲评，只作诊断")
    return result
