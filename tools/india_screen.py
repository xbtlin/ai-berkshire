#!/usr/bin/env python3
"""Numbers-only first pass of /investment-checklist + /quality-screen over an NSE index.

    python3 tools/india_screen.py --index nifty500 [--out reports/India-screens/nifty500-screen-YYYYMMDD]

Reads cached Yahoo fundamentals (tools/india_fundamentals.py) and NSE prices (tools/india_data.py). Writes
<out>.csv (every metric for every stock) and <out>.md (summary, pass list, manual-review list, data gaps).

What it applies (skills/quality-screen.md, adapted to the ~4 fiscal years Yahoo serves instead of 5-10):
  R1 avg ROE < 8%                 -> fail   (exemption A: listed < 10y AND gross margin > 30% AND OCF > 0 last 2y)
  R2 cumulative FCF < 0           -> fail
  R3 EBIT / interest < 2x         -> fail   (not for lenders/insurers)
  R4 avg gross margin < 15%       -> fail   (exemption C needs a business-model judgement -> "manual review")
  R5 cumulative OCF / NI < 0.7    -> fail
  R6 avg net margin < 5%          -> fail   (exemption B: GM > 30% AND net margin >= 5% or rising in last 2y;
                                             exemption C -> "manual review")
  R7 share count up > 20%         -> fail   (M&A is an allowed reason: flagged for manual check, not auto-excused)
  India veto (investment-checklist): cumulative OCF / NI < 0.5 -> veto (stricter subset of R5, reported separately)
Lenders and insurers (Yahoo industry Banks / Credit Services / Mortgage Finance / Insurance): only R1, R6, R7 apply;
FCF, gross margin, OCF/NI and interest cover are meaningless for them. They are listed on a separate track.

What it does NOT do: checklist gates 1 (circle of competence), 3 (moat) and 4 (management), promoter pledge,
auditor, related parties, SEBI actions. Those need per-company research: the full /investment-checklist (stage 2).
Valuation (gate 5) is reported for ranking, not used to fail anyone here.
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import india_data  # noqa: E402
import india_prices  # noqa: E402
import india_fundamentals as F  # noqa: E402

CR = 1e7
FIN_INDUSTRY = ("Banks", "Credit Services", "Mortgage Finance", "Insurance",
                # holding companies, brokers, wealth managers and AMCs: client money, margin funding and investment
                # books swing operating cash flow, so FCF and OCF/NI say nothing about them (added 20 Dec 2026)
                "Financial Conglomerates", "Capital Markets", "Asset Management")
# Industrial companies that consolidate a large captive lender: consolidated FCF and OCF/NI are dominated by loan
# growth. R2/R5 failures become "manual review: check standalone cash flow" instead of a fail.
PARENT_WITH_LENDER = {"BAJAJ-AUTO": "Bajaj Auto Credit", "M&M": "Mahindra Finance", "TVSMOTOR": "TVS Credit"}
# R7 allows dilution from M&A. Known mergers in the window (verify before relying on the exemption):
KNOWN_MERGERS = {"HDFCBANK": "HDFC Ltd merger, Jul 2023", "COHANCE": "Suven-Cohance merger, 2025"}
_FX: dict[str, float] = {}


def fx_to_inr(cur: str | None) -> float:
    """Current rate to convert a non-INR reporting currency (Yahoo serves e.g. INFY, HCLTECH in USD)."""
    if not cur or cur == "INR":
        return 1.0
    if cur not in _FX:
        import yfinance as yf
        _FX[cur] = float(yf.Ticker(f"{cur}INR=X").fast_info["last_price"])
    return _FX[cur]


def row(df: pd.DataFrame, *names: str) -> pd.Series | None:
    for n in names:
        if df is not None and n in df.index:
            s = df.loc[n]
            if s.notna().any():
                return s
    return None


def metrics(sym: str, nse_industry: str, px: pd.DataFrame | None = None) -> dict:
    """px: the symbol's adjusted history from india_prices (None when the store has no rows for it)."""
    d = F.load(sym)
    out = {"symbol": sym, "nse_industry": nse_industry}
    if d is None:
        return out | {"data": "not fetched"}
    inc, cf, bs, info = d["income"], d["cashflow"], d["balance"], d["info"]
    out["yf_industry"] = info.get("industry")
    cur = info.get("financialCurrency") or "INR"
    if cur != "INR":
        # Yahoo's currency label is not reliable (INFY: real USD; HCLTECH: labelled USD, numbers already INR).
        # Convert only if it moves our PE closer to Yahoo's own trailing PE.
        fx = fx_to_inr(cur)
        ni_last = row(inc, "Net Income Common Stockholders", "Net Income")
        mc, tpe = info.get("marketCap"), info.get("trailingPE")
        if ni_last is not None and mc and tpe and ni_last.dropna().iloc[0] > 0:
            raw_pe = mc / float(ni_last.dropna().iloc[0])
            if abs(np.log(raw_pe / fx / tpe)) < abs(np.log(raw_pe / tpe)):
                out["reported_currency"] = f"{cur} (converted at {fx:.2f}, today's rate)"
                share_rows = [r for r in bs.index if ("Share" in r and "Number" in r) or r == "Share Issued"]
                inc, cf = inc * fx, cf * fx
                bs = bs.copy()
                money = [r for r in bs.index if r not in share_rows]
                bs.loc[money] = bs.loc[money] * fx
    rev = row(inc, "Total Revenue", "Operating Revenue")
    ni = row(inc, "Net Income Common Stockholders", "Net Income", "Net Income From Continuing Operation Net Minority Interest")
    if rev is None or ni is None:
        return out | {"data": "no revenue/net income"}
    years = [c for c in inc.columns if pd.notna(rev.get(c)) and pd.notna(ni.get(c))]
    years = sorted(years)[-5:]
    if len(years) < 3:
        return out | {"data": f"only {len(years)} fiscal years"}
    out["years"] = len(years)
    out["fy_last"] = years[-1].year if hasattr(years[-1], "year") else str(years[-1])
    rev, ni = rev[years].astype(float), ni[years].astype(float)
    gp = row(inc, "Gross Profit")
    ebit = row(inc, "EBIT", "Operating Income")
    intr = row(inc, "Interest Expense", "Interest Expense Non Operating")
    ocf = row(cf, "Operating Cash Flow", "Cash Flow From Continuing Operating Activities")
    capex = row(cf, "Capital Expenditure")
    eq = row(bs, "Stockholders Equity", "Common Stock Equity")
    debt = row(bs, "Total Debt")
    shares = row(bs, "Ordinary Shares Number", "Share Issued")
    get = lambda s: None if s is None else s.reindex(years).astype(float)  # noqa: E731
    gp, ebit, intr, ocf, capex, eq, debt, shares = map(get, (gp, ebit, intr, ocf, capex, eq, debt, shares))

    fin = any(k in (out["yf_industry"] or "") for k in FIN_INDUSTRY)
    out["track"] = "financial" if fin else "standard"
    out["revenue_cr"] = rev.iloc[-1] / CR
    out["net_income_cr"] = ni.iloc[-1] / CR
    out["net_margin_avg"] = (ni / rev).mean()
    out["net_margin_last2"] = list((ni / rev).iloc[-2:].round(4))
    if eq is not None and eq.notna().sum() >= 2:
        out["roe_avg"] = (ni / eq).replace([np.inf, -np.inf], np.nan).dropna().mean()
    if gp is not None and gp.notna().sum() >= 2 and not np.allclose(gp.dropna(), rev[gp.notna()]):
        out["gross_margin_avg"] = (gp / rev).mean()
    if ocf is not None and ocf.notna().sum() >= 3:
        both = ocf.notna()
        out["ocf_to_ni"] = ocf[both].sum() / ni[both].sum() if ni[both].sum() > 0 else np.nan
        out["ocf_positive_last2"] = bool((ocf.dropna().iloc[-2:] > 0).all())
        if capex is not None:
            fcf = (ocf + capex.fillna(0))[both]
            out["fcf_cum_cr"] = fcf.sum() / CR
            out["fcf_avg_cr"] = fcf.mean() / CR
    if ebit is not None and intr is not None and intr.abs().sum() > 0:
        out["interest_cover"] = ebit.sum() / intr.abs().sum()
    elif ebit is not None:
        out["interest_cover"] = np.inf
    if debt is not None and debt.notna().any():
        out["debt_to_ni"] = debt.dropna().iloc[-1] / ni.iloc[-1] if ni.iloc[-1] > 0 else np.nan
    # listing age from the NSE price store (store starts 2016: "<10y" only when the first trade is after mid-2016)
    if px is not None:
        out["close"] = float(px.iloc[-1]["close"])
        out["price_date"] = px.iloc[-1]["date"].date()
        out["listed_lt_10y"] = px["date"].iloc[0] > pd.Timestamp("2016-07-01")
    else:
        out["listed_lt_10y"] = None
    if shares is not None and shares.notna().sum() >= 2:
        sh = shares.dropna()
        growth = sh.iloc[-1] / sh.iloc[0]
        if px is not None:
            # undo splits/bonuses between the two balance-sheet dates: adj/raw = product of all later factors
            ratio = (px["adj_close"] / px["close"]).set_axis(px["date"])
            at = lambda d: float(ratio[ratio.index <= pd.Timestamp(d)].iloc[-1]) if (ratio.index <= pd.Timestamp(d)).any() else 1.0  # noqa: E731
            f = at(sh.index[0]) / at(sh.index[-1])
            std = (1, 1 / 2, 1 / 3, 1 / 4, 1 / 5, 1 / 6, 1 / 8, 1 / 10, 1 / 20, 2 / 3, 2 / 5, 3 / 5)
            # Use f only if it is a standard split/bonus ratio (not a demerger factor) AND it explains the change
            # (Yahoo sometimes restates old share counts for a later bonus, sometimes not).
            if any(abs(f / x - 1) < 0.01 for x in std) and abs(np.log(growth * f)) < abs(np.log(growth)):
                out["split_bonus_factor"] = round(f, 4)
                growth *= f
        out["share_growth"] = growth - 1
    sh_out = info.get("sharesOutstanding")
    if out.get("close") and sh_out:
        mcap = out["close"] * sh_out
        out["mcap_cr"] = mcap / CR
        if info.get("marketCap"):
            out["mcap_vs_yahoo"] = mcap / info["marketCap"] - 1
        out["pe_last_fy"] = mcap / ni.iloc[-1] if ni.iloc[-1] > 0 else np.nan
        if out.get("fcf_avg_cr") is not None:
            out["fcf_yield"] = out["fcf_avg_cr"] * CR / mcap
    out["pe_ttm_yahoo"] = info.get("trailingPE")
    out["eps_cagr"] = (ni.iloc[-1] / ni.iloc[0]) ** (1 / (len(years) - 1)) - 1 if ni.iloc[0] > 0 and ni.iloc[-1] > 0 else np.nan
    out["data"] = "ok"
    return out


def judge(m: dict) -> dict:
    if m.get("data") != "ok":
        return {"verdict": "NO DATA", "fails": m.get("data", "")}
    fails, review, exempt = [], [], []
    fin = m["track"] == "financial"
    gm = m.get("gross_margin_avg")
    nm2 = m["net_margin_last2"]
    roe = m.get("roe_avg")
    if roe is None or pd.isna(roe):
        review.append("ROE n/a")
    elif roe < 0.08:
        if m.get("listed_lt_10y") and gm is not None and gm > 0.30 and m.get("ocf_positive_last2"):
            exempt.append("A")
        else:
            fails.append(f"R1 ROE {roe:.0%}")
    if not fin:
        fcf = m.get("fcf_cum_cr")
        if fcf is None or pd.isna(fcf):
            review.append("FCF n/a")
        elif fcf < 0:
            fails.append(f"R2 FCF {fcf:,.0f} Cr")
        ic = m.get("interest_cover")
        if ic is not None and not pd.isna(ic) and ic < 2:
            fails.append(f"R3 cover {ic:.1f}x")
        ocf_ni = m.get("ocf_to_ni")
        if ocf_ni is None or pd.isna(ocf_ni):
            review.append("OCF/NI n/a")
        elif ocf_ni < 0.7:
            fails.append(f"R5 OCF/NI {ocf_ni:.2f}" + (" (India veto <0.5)" if ocf_ni < 0.5 else ""))
        c_candidate = (roe or 0) > 0.20 and (ocf_ni or 0) > 1.0
        if gm is not None and gm < 0.15:
            (review if c_candidate else fails).append(f"R4 GM {gm:.0%}" + (" -> exemption C?" if c_candidate else ""))
    nm = m["net_margin_avg"]
    if nm < 0.05:
        rising = len(nm2) == 2 and (nm2[1] >= 0.05 or nm2[1] > nm2[0])
        if not fin and gm is not None and gm > 0.30 and rising:
            exempt.append("B")
        elif not fin and (roe or 0) > 0.20 and (m.get("ocf_to_ni") or 0) > 1.0:
            review.append(f"R6 NM {nm:.1%} -> exemption C?")
        else:
            fails.append(f"R6 NM {nm:.1%}")
    sg = m.get("share_growth")
    if sg is not None and not pd.isna(sg) and sg > 0.20:
        if m["symbol"] in KNOWN_MERGERS:
            exempt.append(f"R7 M&A ({KNOWN_MERGERS[m['symbol']]}; verify)")
        else:
            fails.append(f"R7 shares +{sg:.0%} (check if M&A)")
    mv = m.get("mcap_vs_yahoo")
    if mv is not None and not pd.isna(mv) and abs(mv) > 0.10:
        review.append(f"market cap {mv:+.0%} vs Yahoo: check share count") if not fails else None
    if m["symbol"] in PARENT_WITH_LENDER:
        cash = [f for f in fails if f.startswith(("R2", "R5"))]
        if cash:
            fails = [f for f in fails if f not in cash]
            review.append("consolidates " + PARENT_WITH_LENDER[m["symbol"]] + ": " + "; ".join(cash)
                          + " -> check standalone cash flow")
    verdict = "FAIL" if fails else ("REVIEW" if review else "PASS")
    return {"verdict": verdict, "fails": "; ".join(fails), "review": "; ".join(review), "exempt": ",".join(exempt),
            "india_veto": bool(not fin and m["symbol"] not in PARENT_WITH_LENDER and m.get("ocf_to_ni") is not None and not pd.isna(m.get("ocf_to_ni"))
                               and m["ocf_to_ni"] < 0.5)}


def pct(x, d=0):
    return "n/a" if x is None or pd.isna(x) else f"{x * 100:.{d}f}%"


def num(x, fmt="{:,.1f}"):
    return "n/a" if x is None or pd.isna(x) or x == np.inf else fmt.format(x)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", default="nifty500")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    today = date.today().strftime("%Y%m%d")
    out = Path(a.out).resolve() if a.out else REPO / "reports" / "India-screens" / f"{a.index}-screen-{today}"
    out.parent.mkdir(parents=True, exist_ok=True)
    members = india_data.load_index(a.index, refresh=False)
    prices = india_prices.load_prices(members["Symbol"].tolist())       # one read of the price store
    rows = []
    for r in members.itertuples(index=False):
        m = metrics(r.Symbol, r.Industry if isinstance(r.Industry, str) and r.Industry else "", prices.get(r.Symbol))
        m["company"] = r[0]
        rows.append(m | judge(m))
    t = pd.DataFrame(rows)
    t.to_csv(out.with_suffix(".csv"), index=False)

    std = t[t.get("track") == "standard"]
    fin = t[t.get("track") == "financial"]
    vc = t["verdict"].value_counts()
    L = [f"# {a.index} numbers-only screen ({date.today():%d %b %Y})", "",
         "Stage 1 of `/investment-checklist` across the whole index: the repo's 7 `/quality-screen` rules plus the "
         "India cash-conversion veto, on Yahoo Finance annual data. **Not a buy list.** Passing means \"not ruled out "
         "by the numbers\"; gates 1, 3, 4 (competence, moat, management) and the India governance checks need the full "
         "per-company checklist.", "",
         "**Data:** Yahoo Finance via yfinance, consolidated, about 4 fiscal years (FY23–FY26); the repo's rules ask for "
         "5–10 years, so averages here are shorter-run. Prices: NSE bhavcopy (local store). Yahoo is not an official "
         "filing: re-verify every number for any company taken to stage 2.", "",
         "| Result | Stocks |", "|---|---|"]
    for k in ("PASS", "REVIEW", "FAIL", "NO DATA"):
        L.append(f"| {k} | {int(vc.get(k, 0))} |")
    L += ["", f"Standard track {len(std)}, financial track (lenders/insurers: only ROE, net margin, dilution apply) {len(fin)}.", ""]
    # failure reasons
    reasons = t.loc[t["verdict"] == "FAIL", "fails"].str.findall(r"R\d").explode().value_counts()
    names = {"R1": "ROE < 8%", "R2": "cumulative FCF negative", "R3": "interest cover < 2x", "R4": "gross margin < 15%",
             "R5": "OCF / net income < 0.7", "R6": "net margin < 5%", "R7": "share count +20%"}
    L += ["## Why stocks failed (a stock can fail several rules)", "", "| Rule | Stocks |", "|---|---|"]
    L += [f"| {k} {names.get(k, '')} | {v} |" for k, v in reasons.items()]
    L += ["", f"India cash-conversion veto (OCF/NI < 0.5, standard track): {int(t['india_veto'].astype('boolean').fillna(False).sum())} stocks.", ""]

    def table(df, title):
        if df.empty:
            return [f"## {title}", "", "None.", ""]
        df = df.sort_values("roe_avg", ascending=False)
        lines = [f"## {title} ({len(df)})", "",
                 "| Symbol | Industry | ROE avg | Net margin | Gross margin | OCF/NI | FCF yield | PE (last FY) | Mcap ₹ Cr | Profit CAGR | Notes |",
                 "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in df.to_dict("records"):
            note = "; ".join(x for x in (r.get("review") or "", ("exempt " + r["exempt"]) if r.get("exempt") else "") if x)
            lines.append(f"| {r['symbol']} | {r['nse_industry'] or r.get('yf_industry') or ''} | {pct(r.get('roe_avg'))} | {pct(r.get('net_margin_avg'), 1)} | "
                         f"{pct(r.get('gross_margin_avg'))} | {num(r.get('ocf_to_ni'), '{:.2f}')} | {pct(r.get('fcf_yield'), 1)} | "
                         f"{num(r.get('pe_last_fy'), '{:.0f}x')} | {num(r.get('mcap_cr'), '{:,.0f}')} | {pct(r.get('eps_cagr'))} | {note} |")
        return lines + [""]

    L += table(t[(t["verdict"] == "PASS") & (t.get("track") == "standard")], "Passed: standard track")
    L += table(t[(t["verdict"] == "PASS") & (t.get("track") == "financial")], "Passed: financial track (lenders / insurers)")
    L += table(t[t["verdict"] == "REVIEW"], "Manual review (a rule could not be computed, or exemption C may apply)")
    nd = t[t["verdict"] == "NO DATA"]
    L += [f"## No usable data ({len(nd)})", "", ", ".join(f"{s} ({w})" for s, w in zip(nd["symbol"], nd["fails"])) or "None.", ""]
    L += ["## Method notes", "",
          "- Ratios are averages of each fiscal year's value (ROE = net income / year-end equity); OCF/NI and FCF are sums over the years available.",
          "- Gross margin is n/a when Yahoo reports gross profit equal to revenue (common for Indian services/financials); R4 then does not apply.",
          "- R7 does not know whether dilution came from an acquisition (an allowed reason): failing stocks marked 'check if M&A' may deserve a second look.",
          "- R7 share growth is corrected for splits/bonuses using the NSE price store's adjustment factors; mergers listed in KNOWN_MERGERS are exempted (verify).",
          "- Companies reporting to Yahoo in another currency (INFY, HCLTECH: USD) are converted at today's rate; ratios are unaffected.",
          "- Exemption C (Costco-style membership / high-turnover models) needs judgement, so candidates are listed for manual review instead of auto-passing.",
          f"- Full data for all {len(t)} stocks: `{out.with_suffix('.csv').relative_to(REPO)}`.", ""]
    out.with_suffix(".md").write_text("\n".join(L))
    print("\n".join(L[:20]))
    print(f"\nwritten: {out.with_suffix('.md')} and .csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
