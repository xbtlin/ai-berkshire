#!/usr/bin/env python3
"""GSE（加纳证券交易所）取数工具 —— 零依赖，直接调用免费公开的 GSE-API。

数据源：https://dev.kwayisi.org/apis/gse （社区公开 API，无需注册）
  - /live            全市场实时行情（价格/涨跌/成交量）
  - /live/{symbol}   单股实时行情
  - /equities        全部上市股票价格列表
  - /equities/{sym}  单股含 fundamentals（price, capital 市值, shares 股本, dps, eps, company 资料）
  - /index           GSE-CI 大盘指数
已知限制（2026-12-22 实测）：无历史K线、无多年财务报表、无分红历史接口；
多年基本面（10年ROE/5年FCF）需人工从年报PDF录入本地缓存 —— 见 skills/financial-data.md 加纳章节的
"数据完整度降级模式"。所有输出自动附 as_of 时间戳与来源，满足报告可追溯要求。

用法：
  python3 tools/gse_data.py live                 # 全市场快照
  python3 tools/gse_data.py quote MTNGH           # 单股行情 + 市值验算
  python3 tools/gse_data.py quote MTNGH --fx 12.0275   # 附 USD 折算（汇率须显式给出）
  python3 tools/gse_data.py index                 # GSE-CI 指数
  python3 tools/gse_data.py search MTN            # 名称搜索
币种：GSE 原生披露币种为加纳塞地 GHS；任何折算 USD 须显式标注汇率基准（--fx）与日期。
"""
import argparse
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from decimal import Decimal, getcontext

getcontext().prec = 28
BASE = "https://dev.kwayisi.org/apis/gse"
TIMEOUT = 20
# GSE 代码只含大写字母与数字（如 MTNGH、GCB、AGA）；严格校验防止路径注入
SYMBOL_RE = re.compile(r"^[A-Z0-9]{1,10}$")


def _symbol(raw):
    s = raw.upper()
    if not SYMBOL_RE.match(s):
        raise ValueError(f"非法股票代码: {raw!r}（只允许 1-10 位大写字母/数字）")
    return s


# 固定端点白名单：path 只能是这些前缀之一，杜绝任何动态 URL 拼接
ALLOWED_PATHS = ("/live", "/equities", "/index")


def _get(path):
    # BASE 为硬编码 https 常量；path 仅允许白名单前缀 + 经 SYMBOL_RE 校验的代码
    assert any(path == p or path.startswith(p + "/") for p in ALLOWED_PATHS), f"非法路径: {path!r}"
    url = BASE + path  # nosec B310 — url 由硬编码常量 BASE 与白名单 path 拼接，symbol 已过 SYMBOL_RE
    req = urllib.request.Request(url, headers={"User-Agent": "ai-berkshire-research/1.0"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read().decode("utf-8"))


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def cmd_live(_args):
    data = _get("/live")
    print(f"# GSE 全市场实时快照  as_of={_now()}  source={BASE}/live  币种=GHS  共{len(data)}只")
    print(f"{'代码':<10}{'价格':>10}{'涨跌':>8}{'成交量':>12}")
    for d in sorted(data, key=lambda x: -x.get("volume", 0)):
        print(f"{d['name']:<10}{d['price']:>10.2f}{d.get('change', 0):>8.2f}{d.get('volume', 0):>12,}")


def cmd_quote(args):
    sym = _symbol(args.symbol)
    d = _get(f"/equities/{sym}")
    price = Decimal(str(d["price"]))
    shares = Decimal(str(d.get("shares") or 0))
    cap = Decimal(str(d.get("capital") or 0))
    calc = price * shares
    diff = (calc - cap) / cap * 100 if cap else Decimal(0)
    print(f"# GSE:{sym} 行情  as_of={_now()}  source={BASE}/equities/{sym}")
    print(f"公司: {d.get('company', {}).get('name', '?')}  板块: {d.get('company', {}).get('sector', '?')} / {d.get('company', {}).get('industry', '?')}")
    print(f"价格: GH₵{price}   股本: {shares:,.0f}   报告市值: GH₵{cap:,.0f}")
    print(f"市值验算: 价格×股本 = GH₵{calc:,.0f}   偏差 {diff:+.2f}%  {'✅一致' if abs(diff) < 1 else '⚠️>1%核对'}")
    if d.get("eps"):
        pe = price / Decimal(str(d["eps"]))
        print(f"EPS: {d['eps']}  PE(简单) ≈ {pe:.1f}x")
    if d.get("dps"):
        print(f"DPS: {d['dps']}  股息率 ≈ {(Decimal(str(d['dps'])) / price * 100):.2f}% (未扣 8% 预扣税)")
    else:
        print("DPS/EPS: 本接口本期未披露 ⚠️ 数据不足——股息/估值须查年报或交易APP")
    if args.fx:
        fx = Decimal(str(args.fx))
        print(f"\n# 折算（显式汇率）: GH₵{fx}/$ @{_now()[:10]}")
        print(f"价格 ≈ ${price / fx:.4f}   市值 ≈ ${cap / fx / Decimal(10**9):.2f}B")
    print("\n⚠️ 已知缺口：本API无历史价格/多年财报/分红历史——7条去劣筛的多年指标需人工从年报补录（见 financial-data.md 加纳章节）")


def cmd_index(_args):
    d = _get("/index")
    print(f"# GSE-CI 大盘指数  as_of={_now()}  source={BASE}/index")
    print(f"{d['code']}: {d['value']:,.2f}")


def cmd_search(args):
    data = _get("/equities")
    kw = args.keyword.upper()
    hits = [d for d in data if kw in d["name"]]
    live = {d["name"]: d for d in _get("/live")}
    print(f"# 搜索 '{args.keyword}'  as_of={_now()}  命中{len(hits)}只")
    for d in hits:
        l = live.get(d["name"], {})
        print(f"  {d['name']:<10} 价格 GH₵{d['price']:.2f}  涨跌 {l.get('change', 0):+.2f}  成交量 {l.get('volume', 0):,}")


def main():
    p = argparse.ArgumentParser(description="GSE 加纳证交所取数（免费公开API，零依赖）")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("live", help="全市场实时快照").set_defaults(func=cmd_live)
    pq = sub.add_parser("quote", help="单股行情+市值验算")
    pq.add_argument("symbol")
    pq.add_argument("--fx", help="美元汇率 GH₵/$，用于USD折算（须显式给出）")
    pq.set_defaults(func=cmd_quote)
    sub.add_parser("index", help="GSE-CI 指数").set_defaults(func=cmd_index)
    ps = sub.add_parser("search", help="按代码搜索")
    ps.add_argument("keyword")
    ps.set_defaults(func=cmd_search)
    args = p.parse_args()
    try:
        args.func(args)
    except urllib.error.HTTPError as e:
        print(f"❌ HTTP {e.code} — 接口可能变更或限流；as_of={_now()} source={BASE}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"❌ 取数失败: {e}  as_of={_now()}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
