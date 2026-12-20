#!/usr/bin/env python3
"""Bulk annual fundamentals for NSE stocks via yfinance (Yahoo Finance), cached per symbol.

    python3 tools/india_fundamentals.py fetch --index nifty500 [--pause 0.4] [--refresh]
    python3 tools/india_fundamentals.py show TITAN
    python3 tools/india_fundamentals.py fx            # refresh the cached exchange rates (fetch does this too)

    from india_fundamentals import company
    c = company("TITAN")    # Company fundamentals: annual figures in ₹, oldest year first (None if not fetched)

Source: Yahoo Finance via the yfinance package (consolidated annual statements, ~4 fiscal years, INR).
NOT an official filing: use it for screening many stocks at once. Any company that passes a screen and goes on
to a full checklist must have its numbers re-checked against Screener.in + NSE/BSE filings (skills/financial-data.md).
Checked 2026-12-20 on TITAN FY26: net income 5,073 Cr, OCF 5,590 Cr, total debt 30,621 Cr = Screener exactly.

Cache: local/yf_fund/{SYMBOL}.pkl (local/ is gitignored). One dict per symbol:
    income, cashflow, balance (DataFrames, rows = line items, columns = fiscal-year-end dates), info (dict), fetched.
Exchange rates: local/fx_rates.json, {"USD": {"rate": 92.31, "date": "2026-12-20"}}, written by `fetch` / `fx`.
Reading company fundamentals never touches the network.
"""

from __future__ import annotations

import argparse
import json
import pickle
import sys
import time
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
CACHE = REPO / "local" / "yf_fund"
INFO_KEYS = ("sharesOutstanding", "marketCap", "trailingPE", "forwardPE", "priceToBook", "returnOnEquity",
             "heldPercentInsiders", "industry", "sector", "currency", "financialCurrency", "longName", "trailingEps",
             "dividendYield", "currentPrice")


FX_FILE = REPO / "local" / "fx_rates.json"
# Company fundamentals line -> (statement, Yahoo row names in order of preference; the first with any value wins)
LINES = {
    "revenue": ("income", ("Total Revenue", "Operating Revenue")),
    "net_income": ("income", ("Net Income Common Stockholders", "Net Income",
                              "Net Income From Continuing Operation Net Minority Interest")),
    "gross_profit": ("income", ("Gross Profit",)),
    "ebit": ("income", ("EBIT", "Operating Income")),
    "interest": ("income", ("Interest Expense", "Interest Expense Non Operating")),
    "ocf": ("cashflow", ("Operating Cash Flow", "Cash Flow From Continuing Operating Activities")),
    "capex": ("cashflow", ("Capital Expenditure",)),
    "equity": ("balance", ("Stockholders Equity", "Common Stock Equity")),
    "debt": ("balance", ("Total Debt",)),
    "shares": ("balance", ("Ordinary Shares Number", "Share Issued")),     # a count, never converted
}


class FxMissing(LookupError):
    pass


@dataclass
class Company:
    """Company fundamentals: one company's annual figures from the Yahoo cache, in ₹ (shares as a count).
    annual: rows = fiscal-year-end dates, oldest first; columns = LINES (NaN where Yahoo has nothing).
    info: Yahoo's industry, sharesOutstanding, marketCap, trailingPE, ... (INFO_KEYS).
    currency_note: None when Yahoo's figures were already in ₹, else what was converted and at which rate."""
    symbol: str
    annual: pd.DataFrame
    info: dict
    currency_note: str | None
    fetched: str


def fx_rates() -> dict:
    return json.loads(FX_FILE.read_text()) if FX_FILE.exists() else {}


def refresh_fx(currencies) -> dict:
    """Fetch today's ₹ rate for each currency from Yahoo and merge into local/fx_rates.json."""
    import yfinance as yf
    rates = fx_rates()
    for cur in sorted(set(currencies) - {"INR", None}):
        rates[cur] = {"rate": float(yf.Ticker(f"{cur}INR=X").fast_info["last_price"]), "date": date.today().isoformat()}
    FX_FILE.parent.mkdir(parents=True, exist_ok=True)
    FX_FILE.write_text(json.dumps(rates, indent=1))
    return rates


def _line(d: dict, statement: str, names: tuple) -> pd.Series | None:
    df = d.get(statement)
    for n in names:
        if df is not None and n in df.index and df.loc[n].notna().any():
            return df.loc[n]
    return None


def company(symbol: str, rates: dict | None = None) -> Company | None:
    """Company fundamentals for one cached symbol, or None if it was never fetched. Raises FxMissing when Yahoo
    reports in a currency with no cached rate (run `india_fundamentals.py fx`).

    Currency: Yahoo's financialCurrency label is not reliable (INFY: real USD; HCLTECH: labelled USD, numbers already
    ₹). Figures are converted only when that moves market cap / latest net income closer to Yahoo's own trailing PE."""
    d = load(symbol.upper())
    if d is None:
        return None
    info = d.get("info") or {}
    lines = {k: _line(d, st, names) for k, (st, names) in LINES.items()}
    cols = sorted({c for s in lines.values() if s is not None for c in s.index})
    annual = pd.DataFrame({k: (s.reindex(cols).astype(float) if s is not None else np.nan) for k, s in lines.items()},
                          index=pd.Index(cols))
    note = None
    cur = info.get("financialCurrency") or "INR"
    if cur != "INR":
        rates = fx_rates() if rates is None else rates
        if cur not in rates:
            raise FxMissing(f"{symbol}: Yahoo reports in {cur} and there is no cached {cur}/INR rate; "
                            "run `python3 tools/india_fundamentals.py fx`")
        fx, when = float(rates[cur]["rate"]), rates[cur]["date"]
        ni = lines["net_income"]
        mc, tpe = info.get("marketCap"), info.get("trailingPE")
        if ni is not None and mc and tpe and ni.dropna().iloc[0] > 0:
            raw_pe = mc / float(ni.dropna().iloc[0])            # Yahoo's columns are newest first
            if abs(np.log(raw_pe / fx / tpe)) < abs(np.log(raw_pe / tpe)):
                money = [k for k in LINES if k != "shares"]
                annual[money] = annual[money] * fx
                note = f"{cur} (converted at {fx:.2f}, rate of {when})"
    return Company(symbol.upper(), annual, info, note, d.get("fetched", ""))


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
    curs = {((load(s) or {}).get("info") or {}).get("financialCurrency") for s in syms}
    print("exchange rates:", refresh_fx(curs - {None, "INR"}))


def cmd_show(a) -> None:
    try:
        c = company(a.symbol)
    except FxMissing as e:
        sys.exit(str(e))
    if c is None:
        sys.exit(f"{a.symbol} not cached; run fetch first")
    pd.set_option("display.width", 200)
    t = c.annual.copy()
    money = [k for k in LINES if k != "shares"]
    t[money] = t[money] / 1e7
    t["shares"] = t["shares"] / 1e7
    print(f"## {c.symbol} company fundamentals (₹ Cr; shares in crore){' -- ' + c.currency_note if c.currency_note else ''}")
    print(t.round(1).T.to_string())
    print(c.info, c.fetched)


def cmd_fx(a) -> None:
    print(refresh_fx(a.currencies))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("--index", default="nifty500")
    f.add_argument("--pause", type=float, default=0.4)
    f.add_argument("--refresh", action="store_true")
    s = sub.add_parser("show")
    s.add_argument("symbol")
    x = sub.add_parser("fx", help="refresh cached exchange rates to INR")
    x.add_argument("currencies", nargs="*", default=["USD"])
    a = ap.parse_args(argv)
    {"fetch": cmd_fetch, "show": cmd_show, "fx": cmd_fx}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
