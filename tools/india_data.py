#!/usr/bin/env python3
"""India (NSE) price-side data tool for AI Berkshire skills.

Reads the local NSE bhavcopy store kept by Algogains' btag_app (official NSE daily
bhavcopy files, split/bonus adjusted). READ-ONLY: this tool never downloads or
rebuilds that store; refresh it from btag_app itself.

What this covers: prices, 52-week range, adjusted returns, liquidity, delivery %,
historical PE band (with EPS you supply), market-cap check (with shares you supply),
Nifty 50 / 500 / other index constituents (official NSE CSVs).
What it does NOT cover: fundamentals (EPS, balance sheet, cash flow, share count,
shareholding/pledge). Those still come from Screener.in + NSE/BSE filings, per the
India section of skills/financial-data.md.

Usage (run from the repository root):
    python3 tools/india_data.py quote TITAN
    python3 tools/india_data.py history TITAN --years 10
    python3 tools/india_data.py pe-band TITAN --eps 2022:24.48 2023:36.61 2024:39.38 2025:37.59 2026:57.14 --current-eps 71.66
    python3 tools/india_data.py marketcap TITAN --shares 8.8779e8 --reported 4.13939e12
    python3 tools/india_data.py nifty50 [--refresh] [--prices]
    python3 tools/india_data.py nifty500 --prices --sort r3 --top 30 [--industry Consumer] [--csv local/n500.csv]
    python3 tools/india_data.py index niftymidcap150 --prices      # also: niftynext50 nifty100 nifty200 niftymidcap100 niftysmallcap100 niftysmallcap250

Data location (first match wins):
    1. env INDIA_NSE_DATA=/path/to/btag_app/data/nse
    2. local/india_nse_data_path.txt (one line; local/ is gitignored)
    3. ../btag_app/data/nse next to this repository (Algogains layout)

Notes:
    - Amounts in INR. Turnover reported in ₹ crore (1 Cr = 1e7).
    - adj_* prices are adjusted for splits/bonuses only, NOT dividends.
    - Fiscal year = April-March; "FY2026" = 1 Apr 2025 - 31 Mar 2026.
    - Requires pandas + pyarrow (unlike the stdlib-only twstock_data.py).
"""

from __future__ import annotations

import argparse
import io
import os
import sys
import urllib.request
from datetime import date, datetime
from decimal import Decimal, getcontext
from pathlib import Path

try:
    import pandas as pd
    import pyarrow  # noqa: F401  (parquet engine)
except ImportError as e:  # pragma: no cover
    sys.exit(f"india_data.py needs pandas and pyarrow: pip3 install pandas pyarrow ({e})")

getcontext().prec = 28

REPO = Path(__file__).resolve().parents[1]
LOCAL = REPO / "local"
CR = 1e7


# ---------------------------------------------------------------- data access

def data_dir() -> Path:
    env = os.environ.get("INDIA_NSE_DATA")
    if env:
        return Path(env).expanduser()
    f = LOCAL / "india_nse_data_path.txt"
    if f.exists():
        return Path(f.read_text().strip()).expanduser()
    return REPO.parent / "btag_app" / "data" / "nse"


def _require(p: Path) -> Path:
    if not p.exists():
        sys.exit(
            f"NSE data not found: {p}\n"
            "Set INDIA_NSE_DATA to btag_app/data/nse, or write that path into local/india_nse_data_path.txt."
        )
    return p


# Split/bonus factors: the btag store's list (btag/data/nse_bhavcopy.py CA_FACTORS) plus 1/6 (5:1 bonus),
# 1/8 and 1/3 x 1/2 combos seen in Nifty 500 history.
CA_FACTORS = (1 / 2, 1 / 3, 2 / 3, 1 / 4, 1 / 5, 1 / 6, 1 / 8, 2 / 5, 3 / 5, 1 / 10, 1 / 20, 1 / 50, 2.0, 5.0, 10.0)
RELAXED_OPEN_TOL = 0.12   # used only where the store already says "big move, no match" or the ISIN changed


def fix_isin_splits(df: pd.DataFrame) -> pd.DataFrame:
    """Repair corporate actions the store misses, then rebuild adj_* from one factor chain.

    1. ISIN change (face-value split): the store adjusts per ISIN, so the first new-ISIN day is neither adjusted nor
       flagged (seen: BAJFINANCE 2025-06-16, NESTLEIND 2024-01-05, DRREDDY, KOTAKBANK, SHRIRAMFIN, ADANIPOWER, ...).
    2. Store-flagged ca_suspect days (big move, no factor match): often a combined split+bonus (360ONE 1/4), a 5:1
       bonus (NYKAA 1/6) or a strong ex-date rally breaking the store's 15% close tolerance (COCHINSHIP).
    On those days only, open/prev-close is snapped to a factor within 12%; a match clears ca_suspect and sets
    isin_fix. Any remaining day where the adjusted close moves below 0.6x or above 1.5x is marked `jump` (a likely
    data error or unhandled action) so callers can warn instead of trusting long-run returns.
    """
    df = df.copy()
    df["isin_fix"] = ""
    prev_close = df["close"].shift(1)
    r_open = df["open"] / prev_close
    boundary = (df["isin"] != df["isin"].shift(1)) & (df.index > 0)
    # The store's adj_* is kept (it carries demerger/scheme factors that are not in ca_factor). Extra multiplier g on
    # day j: the missed split factor F (if matched), and at an ISIN boundary also the store's own adj/raw ratio of the
    # newer segment, which the older segment never received.
    g = pd.Series(1.0, index=df.index)
    store_ratio = df["adj_close"] / df["close"]
    cand = (boundary | df["ca_suspect"]) & (df.index > 0) & (df["ca_factor"] == 1.0)
    for i in df.index[cand]:
        r_cl = df.at[i, "close"] / prev_close[i]
        # Same rule as btag's second pass: deep factors (<= 0.4) open within 12%, shallow ones within 6%;
        # close within 25% either way.
        F = next((x for x in CA_FACTORS if abs(r_open[i] / x - 1) <= (RELAXED_OPEN_TOL if x <= 0.4 else 0.06)
                  and abs(r_cl / x - 1) <= 0.25), None)
        if F is None:
            r_close = df.at[i, "close"] / prev_close[i]
            if r_close < 0.70 or r_close > 1.40:
                df.at[i, "ca_suspect"] = True
        else:
            g[i] = F
            df.at[i, "ca_suspect"] = False
            df.at[i, "isin_fix"] = f"{F:.4g}"
    for i in df.index[boundary]:
        g[i] *= float(store_ratio[i])
    later = g[::-1].cumprod()[::-1] / g          # product of g over all later rows
    for c in ("open", "high", "low", "close"):
        df[f"adj_{c}"] = df[f"adj_{c}"] * later
    r_adj = df["adj_close"] / df["adj_close"].shift(1)
    df["jump"] = ((r_adj < 0.6) | (r_adj > 1.5)) & ~df["ca_suspect"]
    return df


def load_eq(symbol: str) -> pd.DataFrame:
    p = _require(data_dir() / "bhavcopy" / "eq_daily.parquet")
    df = pd.read_parquet(p, filters=[("symbol", "==", symbol.upper())])
    df = df[df["series"] == "EQ"].sort_values("date").reset_index(drop=True)
    if df.empty:
        sys.exit(f"No EQ-series rows for {symbol.upper()} in {p}. Check the NSE symbol (e.g. TITAN, HDFCBANK).")
    return fix_isin_splits(df)


def load_optional(name: str, symbol: str) -> pd.DataFrame | None:
    p = data_dir() / name
    if not p.exists():
        return None
    return pd.read_parquet(p, filters=[("symbol", "==", symbol.upper())]).sort_values("date")


def staleness_note(last: pd.Timestamp) -> str:
    days = (date.today() - last.date()).days
    if days > 5:
        return f"⚠️ data is {days} days old (last {last:%Y-%m-%d}); refresh the bhavcopy store in btag_app before relying on 'latest'"
    return f"data current to {last:%Y-%m-%d} ({days} day(s) ago)"


def cagr(start: float, end: float, years: float) -> float | None:
    if start <= 0 or years <= 0:
        return None
    return (end / start) ** (1 / years) - 1


def price_on_or_before(df: pd.DataFrame, when: pd.Timestamp, col: str = "adj_close") -> float | None:
    s = df[df["date"] <= when]
    return None if s.empty else float(s.iloc[-1][col])


def fy_of(ts: pd.Timestamp) -> int:
    """Fiscal year label (year in which the April-March FY ends)."""
    return ts.year + 1 if ts.month >= 4 else ts.year


def pct(x: float | None) -> str:
    return "n/a" if x is None or pd.isna(x) else f"{x * 100:+.1f}%"


# ---------------------------------------------------------------- commands

def cmd_quote(a) -> None:
    df = load_eq(a.symbol)
    last = df.iloc[-1]
    ld = last["date"]
    yr = df[df["date"] > ld - pd.Timedelta(days=365)]
    m20 = df.tail(20)
    print(f"# {a.symbol.upper()} (NSE, EQ series) — source: NSE bhavcopy via local store")
    print(f"{staleness_note(ld)}\n")
    print("| Item | Value |\n|---|---|")
    print(f"| Close ({ld:%d %b %Y}) | ₹{last['close']:,.2f} |")
    print(f"| Previous close | ₹{last['prev_close']:,.2f} ({(last['close'] / last['prev_close'] - 1) * 100:+.2f}%) |")
    print(f"| 52-week high / low (split/bonus adjusted) | ₹{yr['adj_high'].max():,.2f} / ₹{yr['adj_low'].min():,.2f} |")
    print(f"| From 52-week high | {(last['adj_close'] / yr['adj_high'].max() - 1) * 100:+.1f}% |")
    for y in (1, 3, 5, 10):
        start = price_on_or_before(df, ld - pd.DateOffset(years=y))
        if start is None:
            print(f"| {y}-yr price CAGR (adjusted, ex-dividends) | n/a (history starts {df['date'].iloc[0]:%Y-%m-%d}) |")
        else:
            print(f"| {y}-yr price CAGR (adjusted, ex-dividends) | {pct(cagr(start, float(last['adj_close']), y))} |")
    print(f"| Avg daily turnover, last 20 sessions | ₹{m20['turnover'].mean() / CR:,.1f} Cr |")
    dl = load_optional("delivery.parquet", a.symbol)
    if dl is not None and not dl.empty:
        print(f"| Avg delivery %, last 20 sessions | {dl.tail(20)['deliv_pct'].mean() * 100:.1f}% |")
    oi = load_optional("fut_oi.parquet", a.symbol)
    if oi is not None and not oi.empty and oi.iloc[-1]["date"] >= ld - pd.Timedelta(days=7):
        print(f"| In F&O segment | yes (futures OI ₹{oi.iloc[-1]['fut_oi_value'] / CR:,.0f} Cr on {oi.iloc[-1]['date']:%Y-%m-%d}) |")
    else:
        print("| In F&O segment | no current futures OI in store |")
    fixed = df[df["isin_fix"] != ""]
    for _, r in fixed.iterrows():
        print(f"\nℹ️ Corporate action on {r['date']:%Y-%m-%d} (factor {r['isin_fix']}) was missing from the store's adjustment; corrected here.")
    jumps = df[df["jump"]]
    if not jumps.empty:
        print(f"\n⚠️ {len(jumps)} unexplained one-day move(s) beyond 0.6x/1.5x (likely data error or unhandled action), latest "
              f"{jumps['date'].max():%Y-%m-%d}: long-run returns spanning it are unreliable.")
    sus = df[df["ca_suspect"]]
    if not sus.empty:
        print(f"\n⚠️ {len(sus)} session(s) flagged ca_suspect (possible unadjusted corporate action), latest {sus['date'].max():%Y-%m-%d}: check adjusted history before using long-run returns.")
    print("\nMarket cap is not computed here: shares outstanding are not in the bhavcopy. Use `marketcap --shares N`.")


def cmd_history(a) -> None:
    df = load_eq(a.symbol)
    df["fy"] = df["date"].map(fy_of)
    first_fy = fy_of(df["date"].iloc[-1]) - a.years
    g = df[df["fy"] > first_fy].groupby("fy")
    out = g.agg(fy_close=("adj_close", "last"), fy_high=("adj_high", "max"), fy_low=("adj_low", "min"),
                last_date=("date", "max"), turnover_cr=("turnover", "sum"))
    out["return"] = out["fy_close"].pct_change()
    print(f"# {a.symbol.upper()} — fiscal-year prices (adjusted for splits/bonuses, not dividends)")
    print(f"{staleness_note(df['date'].iloc[-1])}\n")
    print("| FY | Close | High | Low | FY return | Turnover (₹ Cr) | Last date |\n|---|---|---|---|---|---|---|")
    for fy, r in out.iterrows():
        partial = " (partial)" if r["last_date"] < pd.Timestamp(year=fy, month=3, day=25) else ""
        print(f"| FY{fy}{partial} | {r['fy_close']:,.2f} | {r['fy_high']:,.2f} | {r['fy_low']:,.2f} | "
              f"{pct(None if pd.isna(r['return']) else r['return'])} | {r['turnover_cr'] / CR:,.0f} | {r['last_date']:%Y-%m-%d} |")


def _parse_eps(items: list[str]) -> dict[int, float]:
    eps = {}
    for it in items:
        try:
            y, v = it.split(":")
            eps[int(y)] = float(v)
        except ValueError:
            sys.exit(f"Bad --eps item '{it}': use FYYEAR:EPS, e.g. 2026:57.14")
    return eps


def cmd_pe_band(a) -> None:
    df = load_eq(a.symbol)
    eps = _parse_eps(a.eps)
    df["fy"] = df["date"].map(fy_of)
    rows, all_pe = [], []
    for fy, e in sorted(eps.items()):
        if e <= 0:
            rows.append((fy, e, None))
            continue
        # Trailing PE: prices during FY+1 against FY's EPS (results lag of ~2 months ignored).
        px = df[df["fy"] == fy + 1]
        if px.empty:
            rows.append((fy, e, None))
            continue
        pe = px["adj_close"] / e
        all_pe.append(pe)
        rows.append((fy, e, (pe.min(), pe.median(), pe.max(), px["date"].iloc[0], px["date"].iloc[-1])))
    print(f"# {a.symbol.upper()} — historical trailing PE band")
    print("Method: daily adjusted close during FY(N+1) ÷ EPS of FY N. EPS must be on today's share basis "
          "(adjusted for any later split/bonus). EPS source: whatever you passed in (state it in the report).\n")
    print("| EPS year | EPS (₹) | Priced over | PE min | PE median | PE max |\n|---|---|---|---|---|---|")
    for fy, e, r in rows:
        if r is None:
            print(f"| FY{fy} | {e:,.2f} | n/a | n/a | n/a | n/a |")
        else:
            full_start = pd.Timestamp(year=fy, month=4, day=10)
            full_end = pd.Timestamp(year=fy + 1, month=3, day=25)
            part = " (partial window)" if r[3] > full_start or r[4] < full_end else ""
            print(f"| FY{fy} | {e:,.2f} | {r[3]:%Y-%m-%d} → {r[4]:%Y-%m-%d}{part} | {r[0]:.1f}x | {r[1]:.1f}x | {r[2]:.1f}x |")
    if all_pe:
        s = pd.concat(all_pe)
        q = s.quantile([0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0])
        print(f"\nWhole period ({len(s)} sessions): min {q[0.0]:.1f}x · p10 {q[0.1]:.1f}x · p25 {q[0.25]:.1f}x · "
              f"median {q[0.5]:.1f}x · p75 {q[0.75]:.1f}x · p90 {q[0.9]:.1f}x · max {q[1.0]:.1f}x")
        px_now = float(df.iloc[-1]["adj_close"])
        last_fy = max(e for e in eps)
        if eps[last_fy] > 0:
            same = px_now / eps[last_fy]
            print(f"Current on the band's own basis: ₹{px_now:,.2f} ÷ FY{last_fy} EPS {eps[last_fy]} = {same:.1f}x → "
                  f"{(s < same).mean() * 100:.0f}th percentile")
        if a.current_eps:
            cur = px_now / a.current_eps
            print(f"Current on --current-eps: ₹{px_now:,.2f} ÷ {a.current_eps} = {cur:.1f}x → {(s < cur).mean() * 100:.0f}th percentile "
                  "(note: the band uses last-FY EPS, which lags; a TTM EPS makes today look cheaper than a like-for-like comparison)")


def cmd_marketcap(a) -> None:
    df = load_eq(a.symbol)
    last = df.iloc[-1]
    price = Decimal(str(last["close"]))
    shares = Decimal(str(a.shares))
    mc = price * shares
    print(f"# {a.symbol.upper()} market cap check (close {last['date']:%Y-%m-%d})")
    print(f"Price ₹{price} × shares {shares:,.0f} = ₹{mc:,.0f} = ₹{mc / Decimal(CR):,.0f} Cr")
    if a.reported:
        rep = Decimal(str(a.reported))
        dev = abs(mc - rep) / rep * 100
        flag = "✅" if dev <= 1 else ("⚠️" if dev <= 5 else "❌")
        print(f"Reported ₹{rep / Decimal(CR):,.0f} Cr → deviation {dev:.2f}% {flag}")


INDEXES = ("nifty50", "niftynext50", "nifty100", "nifty200", "nifty500", "niftymidcap150", "niftymidcap100", "niftysmallcap100", "niftysmallcap250",
           "nseliquid")
# Market-wide universes built from the price store (not NSE indices): name -> minimum average daily turnover, ₹ Cr,
# over the last 63 sessions, main-board EQ series only.
MARKET = {"nseliquid": 1.0}
EQUITY_LIST = "https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv"


def index_url(name: str) -> str:
    return f"https://archives.nseindia.com/content/indices/ind_{name}list.csv"


def market_universe(min_cr: float) -> pd.DataFrame:
    """Every EQ-series stock averaging >= min_cr ₹ Cr/day over the last 63 sessions, in the NSE index-CSV layout.
    Names from NSE's equity list; industry from the Nifty 500 list where available, else blank (Yahoo fills it later)."""
    p = _require(data_dir() / "bhavcopy" / "eq_daily.parquet")
    last = pd.read_parquet(p, columns=["date"])["date"].drop_duplicates().nlargest(63).min()
    eq = pd.read_parquet(p, columns=["date", "symbol", "series", "isin", "turnover"],
                         filters=[("date", ">=", last), ("series", "==", "EQ")])
    t = eq.groupby("symbol").agg(turnover=("turnover", "sum"), isin=("isin", "last"))
    t["cr_day"] = t["turnover"] / 1e7 / eq["date"].nunique()
    t = t[t["cr_day"] >= min_cr]
    req = urllib.request.Request(EQUITY_LIST, headers={"User-Agent": "Mozilla/5.0"})
    names = pd.read_csv(io.BytesIO(urllib.request.urlopen(req, timeout=30).read()))
    names.columns = [c.strip() for c in names.columns]
    name = names.set_index("SYMBOL")["NAME OF COMPANY"]
    ind = load_index("nifty500", refresh=False).set_index("Symbol")["Industry"]
    return pd.DataFrame({"Company Name": [name.get(s, s) for s in t.index],
                         "Industry": [ind.get(s, "") for s in t.index], "Symbol": t.index, "Series": "EQ",
                         "ISIN Code": t["isin"].values})


def load_index(name: str, refresh: bool) -> pd.DataFrame:
    LOCAL.mkdir(exist_ok=True)
    cache = LOCAL / f"{name}.csv"
    if name in MARKET and (refresh or not cache.exists()):
        market_universe(MARKET[name]).to_csv(cache, index=False)
    elif refresh or not cache.exists():
        req = urllib.request.Request(index_url(name), headers={"User-Agent": "Mozilla/5.0"})
        raw = urllib.request.urlopen(req, timeout=30).read()
        if len(pd.read_csv(io.BytesIO(raw))) == 0:  # validate before caching
            sys.exit(f"Empty constituent list from {index_url(name)}")
        cache.write_bytes(raw)
    df = pd.read_csv(cache)
    df.attrs["fetched"] = datetime.fromtimestamp(cache.stat().st_mtime)
    return df


def index_table(members: pd.DataFrame) -> pd.DataFrame:
    """One row per constituent: latest close, distance from 52w high, 1/3/5-yr adjusted returns, 20d turnover."""
    p = _require(data_dir() / "bhavcopy" / "eq_daily.parquet")
    eq = pd.read_parquet(p, filters=[("symbol", "in", members["Symbol"].tolist())],
                         columns=["date", "symbol", "series", "isin", "open", "high", "low", "close", "turnover",
                                  "ca_suspect", "ca_factor", "adj_open", "adj_high", "adj_low", "adj_close"])
    eq = eq[eq["series"] == "EQ"].sort_values("date")
    groups = {s: fix_isin_splits(g.reset_index(drop=True)) for s, g in eq.groupby("symbol")}
    rows = []
    for r in members.itertuples(index=False):
        d = groups.get(r.Symbol)
        row = {"symbol": r.Symbol, "company": r[0], "industry": r.Industry}
        if d is None or d.empty:
            rows.append(row | {"note": "not in store"})
            continue
        last = d.iloc[-1]
        ld = last["date"]
        yr = d[d["date"] > ld - pd.Timedelta(days=365)]
        ret = {}
        for y in (1, 3, 5):
            start = price_on_or_before(d, ld - pd.DateOffset(years=y))
            ret[y] = None if start is None or d["date"].iloc[0] > ld - pd.DateOffset(years=y) + pd.Timedelta(days=7) \
                else cagr(start, float(last["adj_close"]), y)
        recent = d["date"] > ld - pd.DateOffset(years=5)
        sus = d[(d["ca_suspect"] | d["jump"]) & recent]
        rows.append(row | {
            "close": float(last["close"]), "date": ld, "from_high": float(last["adj_close"] / yr["adj_high"].max() - 1),
            "r1": ret[1], "r3": ret[3], "r5": ret[5], "turnover_cr": float(d.tail(20)["turnover"].mean() / CR),
            "note": f"⚠️ check {sus['date'].max():%Y-%m-%d}: unexplained one-day move (crash, data error or missed action)" if not sus.empty else ""})
    return pd.DataFrame(rows)


def cmd_index(a) -> None:
    name = a.name
    members = load_index(name, a.refresh)
    if a.industry:
        members = members[members["Industry"].str.contains(a.industry, case=False, na=False)]
    print(f"# {name} constituents ({len(members)}) — {index_url(name)}")
    print(f"(list cached {members.attrs.get('fetched', datetime.now()):%Y-%m-%d %H:%M}; use --refresh after an index rebalance)\n")
    if not a.prices:
        print("| # | Symbol | Company | Industry |\n|---|---|---|---|")
        for i, r in enumerate(members.itertuples(index=False), 1):
            print(f"| {i} | {r.Symbol} | {r[0]} | {r.Industry} |")
        return
    t = index_table(members)
    if a.csv:
        t.to_csv(a.csv, index=False)
        print(f"Full table written to {a.csv}")
    if a.sort:
        t = t.sort_values(a.sort, ascending=a.sort == "from_high" or a.asc, na_position="last")
    if a.top:
        t = t.head(a.top)
    last_dates = t["date"].dropna() if "date" in t else pd.Series(dtype="datetime64[ns]")
    if len(last_dates):
        print(f"{staleness_note(last_dates.max())}\n")
    print("| Symbol | Industry | Close | From 52w high | 1-yr | 3-yr CAGR | 5-yr CAGR | Turnover 20d (₹ Cr) | Note |\n"
          "|---|---|---|---|---|---|---|---|---|")
    for r in t.to_dict("records"):
        if "close" not in r or pd.isna(r.get("close")):
            print(f"| {r['symbol']} | {r['industry']} | not in store | | | | | | |")
            continue
        print(f"| {r['symbol']} | {r['industry']} | {r['close']:,.2f} | {r['from_high'] * 100:+.1f}% | {pct(r['r1'])} | "
              f"{pct(r['r3'])} | {pct(r['r5'])} | {r['turnover_cr']:,.0f} | {r['note']} |")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="India (NSE) price-side data for AI Berkshire (read-only local bhavcopy store)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("quote", help="latest close, 52w range, adjusted returns, liquidity")
    q.add_argument("symbol")
    h = sub.add_parser("history", help="fiscal-year (Apr-Mar) adjusted close/high/low")
    h.add_argument("symbol")
    h.add_argument("--years", type=int, default=10)
    pb = sub.add_parser("pe-band", help="historical trailing PE band from EPS you supply")
    pb.add_argument("symbol")
    pb.add_argument("--eps", nargs="+", required=True, help="FYYEAR:EPS pairs, e.g. 2025:37.59 2026:57.14")
    pb.add_argument("--current-eps", type=float, help="current (TTM / underlying) EPS to place today's PE in the band")
    mc = sub.add_parser("marketcap", help="price × shares, optional check vs reported")
    mc.add_argument("symbol")
    mc.add_argument("--shares", type=float, required=True, help="shares outstanding (absolute count, e.g. 8.8779e8)")
    mc.add_argument("--reported", type=float, help="reported market cap in rupees (absolute, e.g. 4.13939e12)")
    for cmd, default in (("index", None), ("nifty50", "nifty50"), ("nifty500", "nifty500")):
        n = sub.add_parser(cmd, help="index constituents (official NSE CSV), optionally with prices/returns")
        if default is None:
            n.add_argument("name", choices=INDEXES)
        else:
            n.set_defaults(name=default)
        n.add_argument("--refresh", action="store_true", help="re-download the constituent list")
        n.add_argument("--prices", action="store_true", help="add close, 52w distance, 1/3/5-yr returns, turnover")
        n.add_argument("--industry", help="filter by NSE industry text, e.g. 'Financial', 'Consumer'")
        n.add_argument("--sort", choices=("r1", "r3", "r5", "from_high", "turnover_cr"),
                       help="sort column (descending; from_high ascending = furthest below high first)")
        n.add_argument("--asc", action="store_true", help="ascending sort")
        n.add_argument("--top", type=int, help="show only the first N rows after sorting")
        n.add_argument("--csv", help="also write the full table to this CSV path")
    a = ap.parse_args(argv)
    handler = {"quote": cmd_quote, "history": cmd_history, "pe-band": cmd_pe_band, "marketcap": cmd_marketcap}
    handler.get(a.cmd, cmd_index)(a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
