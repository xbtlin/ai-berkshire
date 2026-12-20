#!/usr/bin/env python3
"""Bulk annual fundamentals for NSE stocks via yfinance (Yahoo Finance), cached per symbol.

    python3 tools/india_fundamentals.py fetch --index nifty500 [--pause 0.4] [--refresh]
    python3 tools/india_fundamentals.py show TITAN

Source: Yahoo Finance via the yfinance package (consolidated annual statements, ~4 fiscal years, INR).
NOT an official filing: use it for screening many stocks at once. Any company that passes a screen and goes on
to a full checklist must have its numbers re-checked against Screener.in + NSE/BSE filings (skills/financial-data.md).
Checked 2026-12-20 on TITAN FY26: net income 5,073 Cr, OCF 5,590 Cr, total debt 30,621 Cr = Screener exactly.

Cache: local/yf_fund/{SYMBOL}.pkl (local/ is gitignored). One dict per symbol:
    income, cashflow, balance (DataFrames, rows = line items, columns = fiscal-year-end dates), info (dict), fetched.
"""

from __future__ import annotations

import argparse
import pickle
import sys
import time
from datetime import datetime
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
CACHE = REPO / "local" / "yf_fund"
INFO_KEYS = ("sharesOutstanding", "marketCap", "trailingPE", "forwardPE", "priceToBook", "returnOnEquity",
             "heldPercentInsiders", "industry", "sector", "currency", "financialCurrency", "longName", "trailingEps",
             "dividendYield", "currentPrice")


def fetch_one(symbol: str) -> dict:
    import yfinance as yf
    t = yf.Ticker(f"{symbol}.NS")
    info = {}
    try:
        full = t.info or {}
        info = {k: full.get(k) for k in INFO_KEYS}
    except Exception as e:  # info endpoint is the flakiest; statements may still work
        info = {"error": str(e)[:200]}
    return dict(income=t.income_stmt, cashflow=t.cashflow, balance=t.balance_sheet, info=info,
                fetched=datetime.now().isoformat(timespec="seconds"))


def load(symbol: str) -> dict | None:
    p = CACHE / f"{symbol}.pkl"
    return pickle.loads(p.read_bytes()) if p.exists() else None


def cmd_fetch(a) -> None:
    sys.path.insert(0, str(REPO / "tools"))
    import india_data  # noqa: E402
    members = india_data.load_index(a.index, refresh=False)
    CACHE.mkdir(parents=True, exist_ok=True)
    syms = members["Symbol"].tolist()
    ok = skipped = failed = 0
    for n, s in enumerate(syms, 1):
        p = CACHE / f"{s}.pkl"
        if p.exists() and not a.refresh:
            skipped += 1
            continue
        for attempt in range(3):
            try:
                d = fetch_one(s)
                p.write_bytes(pickle.dumps(d))
                ok += 1
                break
            except Exception as e:
                if attempt == 2:
                    failed += 1
                    print(f"FAIL {s}: {e}", flush=True)
                time.sleep(2 ** (attempt + 1))
        time.sleep(a.pause)
        if n % 50 == 0:
            print(f"{n}/{len(syms)} done (fetched {ok}, cached {skipped}, failed {failed})", flush=True)
    print(f"finished: fetched {ok}, already cached {skipped}, failed {failed}, cache {CACHE}")


def cmd_show(a) -> None:
    d = load(a.symbol.upper())
    if d is None:
        sys.exit(f"{a.symbol} not cached; run fetch first")
    pd.set_option("display.width", 200)
    for k in ("income", "cashflow", "balance"):
        print(f"## {k} (₹ Cr)")
        print((d[k] / 1e7).round(1).to_string())
    print(d["info"], d["fetched"])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("--index", default="nifty500")
    f.add_argument("--pause", type=float, default=0.4)
    f.add_argument("--refresh", action="store_true")
    s = sub.add_parser("show")
    s.add_argument("symbol")
    a = ap.parse_args(argv)
    {"fetch": cmd_fetch, "show": cmd_show}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
