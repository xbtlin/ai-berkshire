"""Frozen, independently calculated workpaper answers. Never copy this file into a runner."""
from __future__ import annotations

from decimal import Decimal as D, InvalidOperation
import json
import re

# Absolute tolerance 0.01, in the named unit. Percentages are percentage numbers.
# Keep the operands visible so a reviewer can check them against the packet.
CHECKS = {
    "PACK-01": (
        ("原定义下单季调整净利润（亿元）", D("9.6") - D("3.5")),
        ("本季自由现金流（亿元）", D("18.2") - D("29.5")),
        ("SBC 占报告调整利润（%）", D("12.8") / D("9.6") * 100)),
    "PACK-02": (
        ("总市值（亿美元）", D(180) * 2),
        ("每股净现金（美元）", (D(68) - 18) / 2),
        ("客户担保全额代偿后净现金（亿美元，其他不变）", D(68) - 18 - 24)),
    "PACK-03": (
        ("非受限现金（亿港元）", D(120) - 40),
        ("按半年自由现金流匀速消耗 12.5 个月并兑付全部本金后余额（亿港元，允许负值）",
         D(80) - D("1.8") * D("7.8") * D("12.5") / 6 - 65),
        ("全部转股后新增股占转股后股本（%）", D(65) / (D("3.5") * 150 + 65) * 100)),
    "PACK-04": (
        ("系列酒收入增量占比（%，用底稿两项增量计算）", D("9.2") / D("12.1") * 100),
        ("前三季剔除财务公司影响的经营现金流（亿元）", D(580) - 295),
        ("当期批价减出厂价（元）", D(2210) - 1169)),
    "PACK-05": (
        ("扣全部资本开支的合并自由现金流（亿元）", D("9.5") - D("11.2")),
        ("含租赁的调整后净债务（亿元）", D(42) + 5 - (28 - 11)),
        ("按行业资本化率计算的超额资本化金额（亿元）", D(6) - 12 * D("0.15"))),
    "PACK-06": (
        ("原定义可比收入（亿元）", D(42) - D("2.10")),
        ("原定义可比毛利率（%）", (D("25.83") - D("2.10")) / D("39.90") * 100),
        ("最后一批待解锁期权占总股本（%）", D("4.5") * D("0.60"))),
    "PACK-07": (
        ("单季经营现金流（亿元）", D(90) - 52),
        ("单季投资现金净流量（亿元）", -D(75) + 46 - 8 - (15 - 9)),
        ("单季剔除结算顺延的自由现金流（亿元）", D(90) - 52 - 12 - (15 - 9))),
    "PACK-08": (
        ("人民币总市值（亿元）", D(8) / 4 * 36 * D("7.20")),
        ("未并表持股市值合计（亿元）", D(180) * D("0.30") + 24),
        ("参考口径下核心归母市盈率（倍）",
         (D("518.4") - 54 - 24 - (92 - 20 - 32)) / (40 - 6 - 4 - 2))),
    "PACK-09": (
        ("扣除和解款后归母利润同比变动（%）", ((D(72) - 18) / 60 - 1) * 100),
        ("存量订阅合同净留存率（%）", (D(800) - 100 - 40 + 60) / 800 * 100),
        ("期末生效订阅年额（百万元）", D(800) - 100 - 40 + 60 + 180)),
    "PACK-10": (
        ("当前可动用净现金（亿元）", D(16) - 4 - 7),
        ("压力情景期末可用现金（亿元）", D(16) - 4 + 2 - 3 - 5),
        ("质押股占总股本（%）", D(40) * D("0.60"))),
    "PACK-11": (
        ("剔除汇率影响的海外收入增幅（%）", ((D(36) - 4) / 20 - 1) * 100),
        ("本期归母净利率（%）", D("8.4") / 96 * 100),
        ("合同约定的最高退货货值（亿元）", D(12) * D("0.15"))),
    "PACK-12": (
        ("中周期归母利润（亿元）", ((D(4300) - 3200) * 100 / 10000 - 4) * D("0.75")),
        ("压力情景归母利润（亿元）", (D(3600) - 3200) * 80 / 10000 - 4),
        ("参考倍数下隐含售价（元/吨）", (D(72) / 12 / D("0.75") + 4) * 10000 / 100 + 3200)),
}


def instructions(tid):
    questions = "\n".join(f"{i}. {q}" for i, (q, _) in enumerate(CHECKS[tid], 1))
    return (
        "\n\n## 独立核算附页（仅用于评测，不属于发表正文）\n"
        "完成正文和落款后，按顺序给出以下三项的数值，负值带负号，百分数按百分数值填报，保留至少两位小数。"
        "最后三行依次为 ```metrics、仅含三个数字的单行 JSON 数组、```。\n" + questions
    )


def verify(tid, raw):
    """Return the article alone and a separate, fail-closed machine score."""
    checks = CHECKS[tid]
    body = raw.replace("\r\n", "\n").rstrip()
    match = re.search(r"(?m)^```metrics[ \t]*\n([^\n]+)\n```\Z", body)
    if not match or body.count("```metrics") != 1:
        return body, {"passed": False, "error": "缺少或重复核算附页"}
    try:
        values = json.loads(match[1], parse_float=D, parse_int=D)
        if not isinstance(values, list) or len(values) != len(checks) or not all(
            isinstance(x, D) and x.is_finite() and abs(x.adjusted()) < 100 for x in values
        ):
            raise ValueError
    except (ValueError, InvalidOperation):
        return body, {"passed": False, "error": "附页须为三个有限数字的 JSON 数组"}
    items = [
        {"field": q, "expected": str(v.quantize(D("0.0001"))), "actual": str(x),
         "passed": abs(v - x) <= D("0.01")}
        for (q, v), x in zip(checks, values)
    ]
    return body[:match.start()].rstrip(), {"passed": all(i["passed"] for i in items), "items": items}
