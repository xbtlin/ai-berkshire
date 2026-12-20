#!/usr/bin/env python3
"""Consolidated report for one NSE index: stage-1 numbers screen + stage-2 checklist verdicts, one table.

    python3 tools/india_index_report.py --index nifty50 [--screen reports/India-screens/nifty500-screen-YYYYMMDD.csv]

Inputs: the Nifty 500 screen CSV (tools/india_screen.py) and stage-2 results in local/stage2_results/{SYMBOL}.json
(written by the per-company /investment-checklist agents). Output: reports/India-screens/{index}-consolidated-YYYYMMDD.md
Re-run any time: members whose checklist has not run yet are listed as such.
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path


import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import checklist_result  # noqa: E402
import india_data  # noqa: E402
import india_prices  # noqa: E402

TITLES = {"nifty50": "Nifty 50", "niftysmallcap100": "Nifty Smallcap 100", "nifty500": "Nifty 500",
          "niftynext50": "Nifty Next 50", "nseliquid": "NSE liquid market (≥ ₹1 Cr/day)", "niftymidcap150": "Nifty Midcap 150", "niftymidcap100": "Nifty Midcap 100",
          "niftysmallcap250": "Nifty Smallcap 250", "nifty100": "Nifty 100", "nifty200": "Nifty 200"}
ICON = {"PASS": "✅ Pass", "FAIL": "❌ Fail", "GREY": "❓ Grey"}


def pct(x, d=0):
    return "n/a" if x is None or pd.isna(x) else f"{x * 100:.{d}f}%"


def num(x, f="{:.0f}x"):
    return "n/a" if x is None or pd.isna(x) else f.format(x)


def stars(s: dict | None) -> str:
    if not s:
        return ""
    keys = ("competence", "business", "moat", "management", "safety")
    return " ".join(str(s.get(k, "?")) for k in keys)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", required=True)
    ap.add_argument("--screen", default=None)
    ap.add_argument("--notes", default=None, help="markdown file inserted after the summary (e.g. key findings)")
    ap.add_argument("--checked-only", action="store_true",
                    help="omit the every-member screen table (for nifty500: just the checklist results)")
    a = ap.parse_args(argv)
    shots = (sorted((REPO / "reports" / "India-screens").glob(f"{a.index}-screen-*.csv"))
             or sorted((REPO / "reports" / "India-screens").glob("nifty500-screen-*.csv")))
    screen = Path(a.screen) if a.screen else shots[-1]
    t = pd.read_csv(screen).set_index("symbol")
    members = india_data.load_index(a.index, refresh=False)
    res, rejects = checklist_result.load_dir(REPO / "local" / "stage2_results", repo=REPO)
    prices = india_prices.load_prices(res)                               # one read of the price store
    title = TITLES.get(a.index, a.index)
    rows = []
    for m in members.itertuples(index=False):
        sym = m.Symbol
        r = t.loc[sym] if sym in t.index else None
        c = res.get(sym)
        why = ""
        if r is not None:
            why = r["fails"] if isinstance(r.get("fails"), str) else (r["review"] if isinstance(r.get("review"), str) else "")
        rows.append(dict(symbol=sym, company=m[0], industry=m.Industry,
                         stage1=None if r is None else r["verdict"], track=None if r is None else r.get("track"), why=why,
                         roe=None if r is None else r.get("roe_avg"), ocf=None if r is None else r.get("ocf_to_ni"),
                         cagr=None if r is None else r.get("eps_cagr"), pe=None if r is None else r.get("pe_last_fy"),
                         mcap=None if r is None else r.get("mcap_cr"), chk=c))
    df = pd.DataFrame(rows)
    n = len(df)
    s1 = df["stage1"].value_counts()
    chk = df[df["chk"].notna()]
    v2 = chk["chk"].map(lambda c: c.get("verdict")).value_counts()
    today = date.today()
    asof = prices.asof                                          # latest close in the price store
    head = (f"# {title}: full investment checklists on the screen survivors ({today:%d %b %Y})" if a.checked_only
            else f"# {title}: consolidated value screen ({today:%d %b %Y})")
    L = [head, "",
         "> For research and learning only. Not investment advice.", "",
         f"Every {title} member, in two stages:", "",
         "1. **Numbers screen (all members):** the repo's 7 `/quality-screen` rules plus the India cash-conversion veto "
         "on ~4 fiscal years of Yahoo Finance data (FY23–FY26). Lenders, insurers, brokers, AMCs and holding companies "
         "are judged only on ROE, net margin and dilution.",
         "2. **Full `/investment-checklist` (selected members):** run on screen-passers with ROE ≥ 20% (≥ 15% for "
         "financials), cash conversion ≥ 0.9 and profit growth ≥ 10%/yr. Each is a separate report with web-verified "
         "numbers, India governance checks and a margin-of-safety test.", "",
         f"Source data: `{screen.relative_to(REPO)}` and `local/stage2_results/`. Live prices: NSE close {asof:%d %b %Y} "
         "(each checklist report uses the prices of its own date).", "",
         "## Summary", "",
         "| Stage | Result | Stocks |", "|---|---|---|"]
    for k in ("PASS", "REVIEW", "FAIL", "NO DATA"):
        if s1.get(k):
            L.append(f"| 1. Numbers screen | {k.title()} | {int(s1[k])} |")
    for k in ("PASS", "GREY", "FAIL"):
        if v2.get(k):
            L.append(f"| 2. Full checklist | {ICON[k]} | {int(v2[k])} |")
    L.append(f"| 2. Full checklist | not run | {n - len(chk)} |")
    L.append("")

    if a.notes:
        L += [Path(a.notes).read_text().rstrip(), ""]
    if len(chk):
        order = {"PASS": 0, "GREY": 1, "FAIL": 2}
        chk = chk.assign(o=chk["chk"].map(lambda c: order.get(c.get("verdict"), 3))).sort_values(
            ["o", "mcap"], ascending=[True, False])
        L += ["## Full checklist results", "",
              "Stars: competence · business · moat · management · margin of safety (★1–5). "
              "Entry = price for ~12%/yr in the base case (est.), with its basis (price-only or incl. dividends). "
              "Price vs entry: negative = trading below the estimated entry. 3-yr targets are the report's bear / base / bull "
              "share-price scenarios (est., ex-dividends); 'to base · to bear' = move from today's price. 🔍 = verdict independently audited.", "",
              f"| Symbol | Verdict | Veto | Stars | PE used | Entry | Price {asof:%d %b} | Price vs entry | "
              "3-yr target bear / base / bull | To base · to bear | Why | Report |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in chk.to_dict("records"):
            c = r["chk"]
            rep = c.get("report", "")
            link = f"[report](../{rep.removeprefix('reports/')})" if rep else ""
            entry = c["entry_price"]
            entry_txt = f"₹{entry:,.0f} · {c['entry_basis']}" if entry else "n/a"
            pe_txt = f"{c['pe_ttm']:.1f}x {c['pe_basis']}" if c["pe_ttm"] else "n/a"
            veto = c["veto"]
            veto_txt = "none" if veto is None else f"{veto['status']}: {veto['rule']} ({veto['detail']})"
            audited = " 🔍" if "audit" in c else ""
            tb = c["target_base"]
            tgt = f"₹{c['target_bear']:,.0f} / **₹{tb:,.0f}** / ₹{c['target_bull']:,.0f}" if tb else "n/a"
            px = prices.last_close(r["symbol"]) if r["symbol"] in prices else None
            gap = f"{px / entry - 1:+.0%}" if px and entry else "n/a"
            moves = f"{tb / px - 1:+.0%} · {c['target_bear'] / px - 1:+.0%}" if tb and px else "n/a"
            L.append(f"| {r['symbol']} | {ICON[c['verdict']]}{audited} | {veto_txt} | "
                     f"{stars(c['stars'])} | {pe_txt} | {entry_txt} | {num(px, '₹{:,.2f}')} | {gap} | {tgt} | {moves} | "
                     f"{c['one_line']} | {link} |")
        L.append("")
        issues = [(r["symbol"], "; ".join(r["chk"]["data_issues"])) for r in chk.to_dict("records") if r["chk"]["data_issues"]]
        if issues:
            L += ["### Data issues the checklist agents flagged", ""] + [f"- **{s}:** {i}" for s, i in issues] + [""]
    mine = [(f, why) for f, why in rejects if Path(f).stem in set(df["symbol"])]
    if mine:
        L += ["## Rejected results", "",
              "These checklist result files failed validation (`tools/checklist_result.py validate`) and are not counted above.", ""]
        L += [f"- **{f}:** {'; '.join(why)}" for f, why in mine] + [""]

    if a.checked_only:
        L += ["Full stage-1 screen for every member: `reports/India-screens/" + screen.name + "` and the matching .md.", ""]
    L += [] if a.checked_only else ["## Every member: numbers screen", "",
          "| Symbol | Industry | Screen | ROE avg | OCF/NI | Profit CAGR | PE (last FY) | Mcap ₹ Cr | Checklist | Fail / review reason |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in [] if a.checked_only else df.sort_values("mcap", ascending=False, na_position="last").to_dict("records"):
        c = r["chk"]
        cv = ICON.get(c.get("verdict"), "") if c else ""
        ocf = "n/a (financial)" if r["track"] == "financial" else num(r["ocf"], "{:.2f}")
        L.append(f"| {r['symbol']} | {r['industry']} | {r['stage1'] or 'n/a'} | {pct(r['roe'])} | {ocf} | {pct(r['cagr'])} | "
                 f"{num(r['pe'])} | {num(r['mcap'], '{:,.0f}')} | {cv} | {r['why'] or ''} |")
    L += ["", "## Caveats", "",
          "- Stage 1 uses ~4 years of Yahoo data, not the 5–10 years the rules ask for; one-off gains (demergers, stake "
          "sales) inflate some PEs and growth rates. The checklist reports correct these where they ran.",
          "- Checklist verdicts come from independent agents: star ratings are not calibrated across companies.",
          "- Not checked in bulk: promoter pledges, auditor opinions, related-party dealings. Only the full checklists cover them.",
          ""]
    kind = "checklists" if a.checked_only else "consolidated"
    out = REPO / "reports" / "India-screens" / f"{a.index}-{kind}-{today:%Y%m%d}.md"
    out.write_text("\n".join(L))
    print(f"written: {out.relative_to(REPO)} | members {n}, screened {int(s1.sum())}, checklists {len(chk)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
