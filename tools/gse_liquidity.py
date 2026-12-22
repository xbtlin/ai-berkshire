#!/usr/bin/env python3
"""GSE 流动性分析工具 —— 零依赖，基于免费 GSE-API 的 /live 全市场快照。

用途：在质量筛选/建仓前评估 GSE 个股的可交易性（GSE 成交高度集中，MTNGH 常占 70-90%）。
指标（按 2026-12 研究建议的阈值）:
  - 当日成交量/成交额占比
  - 流动性分级: A 高(成交活跃) / B 中 / C 低 / D 极低(零或近零成交)
  - 建议最大仓位 = 中位日成交额 × 最大参与率(默认5%) × 可接受退出天数(默认5)
    （仅为示意估算，非投资建议；真实成交取决于订单簿）

用法：
  python3 tools/gse_liquidity.py            # 全市场流动性快照+分级
  python3 tools/gse_liquidity.py MTNGH     # 单股流动性与建议仓位上限
"""
import argparse
import json
import sys
import urllib.request
from datetime import datetime, timezone
from decimal import Decimal, getcontext

getcontext().prec = 28
BASE = "https://dev.kwayisi.org/apis/gse"
TIMEOUT = 20
SYMBOL_RE_OK = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")


ALLOWED_PATHS = ("/live",)


def _get(path):
    # BASE 为硬编码 https 常量；path 只能是白名单 /live 或 /live/<经校验的代码>
    assert path == "/live" or (path.startswith("/live/") and set(path[6:].upper()) <= SYMBOL_RE_OK and len(path) <= 16), f"非法路径: {path!r}"
    url = BASE + path  # nosec B310 — 硬编码 https 前缀 + 白名单路径 + 已校验 symbol
    req = urllib.request.Request(url, headers={"User-Agent": "ai-berkshire-research/1.0"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read().decode("utf-8"))


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def classify(volume, turnover_ghs):
    """流动性分级：成交活跃度 + 成交额双指标，取较弱者（保守）。"""
    if volume <= 0:
        return "D 极低（今日零成交）"
    if volume >= 100_000 and turnover_ghs >= 500_000:
        return "A 高"
    if volume >= 10_000 and turnover_ghs >= 100_000:
        return "B 中"
    if volume >= 1_000 and turnover_ghs >= 10_000:
        return "C 低"
    return "D 极低"


def cmd_all(_args):
    data = _get("/live")
    rows = []
    for d in data:
        vol = d.get("volume", 0)
        price = Decimal(str(d.get("price", 0)))
        turnover = vol * price
        rows.append((d["name"], price, d.get("change", 0), vol, turnover, classify(vol, turnover)))
    rows.sort(key=lambda r: -r[4])
    total_turnover = sum(r[4] for r in rows) or Decimal(1)
    print(f"# GSE 流动性全景  as_of={_now()}  source={BASE}/live  币种=GHS  共{len(rows)}只")
    print(f"{'代码':<10}{'价格':>9}{'涨跌':>7}{'成交量':>12}{'成交额GHS':>14}{'占比':>7}  分级")
    for name, price, chg, vol, to, cls in rows:
        print(f"{name:<10}{price:>9.2f}{chg:>7.2f}{vol:>12,}{to:>14,.0f}{to/total_turnover*100:>6.1f}%  {cls}")
    conc = rows[0][4] / total_turnover * 100 if rows else 0
    print(f"\n⚠️ 头部集中度：{rows[0][0]} 成交额占比 {conc:.1f}%（2026 年 MTNGH 常年占 70-90%）——小盘股可能多日零成交，价格暂稳不等于可交易")


def cmd_one(args):
    sym = args.symbol.upper()
    if not sym or set(sym) - SYMBOL_RE_OK or len(sym) > 10:
        print(f"❌ 非法股票代码: {args.symbol!r}", file=sys.stderr)
        sys.exit(1)
    d = _get(f"/live/{sym}")
    vol = d.get("volume", 0)
    price = Decimal(str(d.get("price", 0)))
    turnover = Decimal(vol) * price
    cls = classify(vol, turnover)
    part = Decimal(str(args.participation))  # 最大参与率 默认5%
    exit_days = Decimal(str(args.exit_days))  # 可接受退出天数 默认5
    max_pos = turnover * part * exit_days
    print(f"# GSE:{sym} 流动性  as_of={_now()}  source={BASE}/live/{sym}")
    print(f"价格 GH₵{price}  今日成交量 {vol:,}  今日成交额 GH₵{turnover:,.0f}  分级: {cls}")
    print(f"建议最大仓位（示意）= 今日成交额 × {part*100:.0f}% 参与率 × {exit_days:.0f} 天退出 = GH₵{max_pos:,.0f}")
    print("⚠️ 仅为示意估算，非投资建议；真实流动性取决于订单簿深度，大单会显著滑点")


def main():
    p = argparse.ArgumentParser(description="GSE 流动性分析（免费API，零依赖）")
    sub = p.add_subparsers(dest="command")
    sub.add_parser("all", help="全市场流动性快照").set_defaults(func=cmd_all)
    po = sub.add_parser("one", help="单股流动性+建议仓位上限")
    po.add_argument("symbol")
    po.add_argument("--participation", type=float, default=0.05, help="最大参与率，默认0.05")
    po.add_argument("--exit-days", type=float, default=5, help="可接受退出天数，默认5")
    po.set_defaults(func=cmd_one)
    args = p.parse_args()
    if not getattr(args, "command", None):
        args = p.parse_args(["all"])
    try:
        args.func(args)
    except urllib.error.HTTPError as e:
        print(f"❌ HTTP {e.code} as_of={_now()} source={BASE}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
