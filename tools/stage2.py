#!/usr/bin/env python3
"""Stage-2 batches: which companies get a full /investment-checklist, where their reports go, and how far a run got.

    python3 tools/stage2.py select --name 2027-03-01-nifty50 --index nifty50 niftysmallcap100 [--verdict PASS REVIEW]
                                   [--add SYM ...] [--stale-days 180] [--date 2027-03-01] [--screen CSV]
    python3 tools/stage2.py status 2027-03-01-nifty50          # done / invalid / not started, and what to launch next
    python3 tools/stage2.py prompt 2027-03-01-nifty50 TITAN    # the exact per-company agent prompt (--all: every one)
    python3 tools/stage2.py redate 2027-03-01-nifty50 [--date YYYY-MM-DD]   # move a not-yet-started batch to its run day
    python3 tools/stage2.py list

A Stage-2 batch (local/stage2/batches/{name}.json) is a named, dated list of companies chosen from a numbers screen:
    {"name", "date" (YYYY-MM-DD, used in every report file name), "rule" (how it was selected), "companies": [
        {"symbol", "company", "folder", "track", "industry", "stage1", "review", "fails",
         "roe", "ocf_ni", "profit_cagr", "pe_last_fy", "mcap_cr"}, ...]}
Selection: members of --index whose screen verdict is in --verdict, plus --add, minus companies that already have a
valid Checklist result dated within --stale-days. Folders: a company with a result keeps its folder; a new one gets
folder_name(company name). Results: local/stage2_results/{SYMBOL}.json (tools/checklist_result.py); a result counts
as done for a batch when it validates and its report is dated on or after the batch date.
Agents follow local/stage2_brief.md; the prompt adds the company, file names, date, stage-1 numbers and known traps.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import checklist_result  # noqa: E402

BATCHES = REPO / "local" / "stage2" / "batches"
RESULTS = REPO / "local" / "stage2_results"
SCREENS = REPO / "reports" / "India-screens"
LAUNCH_AT_ONCE = 9

# Known traps, matched on symbol or on Yahoo industry (prefix). Each matching trap goes into the agent prompt.
TRAPS = [
    dict(name="captive lender", symbols={"BAJAJ-AUTO", "M&M", "TVSMOTOR"}, industries=(),
         text="Consolidates a captive lender: judge cash conversion on STANDALONE cash flow; consolidated OCF is loan growth."),
    dict(name="holding company", symbols={"BAJAJFINSV", "CHOLAHLDNG", "TATAINVEST"}, industries=("Financial Conglomerates",),
         text="Holding company: value on sum-of-the-parts with a holdco discount; financial track."),
    dict(name="broker / AMC / exchange", symbols={"IIFL"}, industries=("Capital Markets", "Asset Management",
                                                                       "Financial Data & Stock Exchanges"),
         text="Broker / AMC / exchange: client money and margin funding swing operating cash flow; use earnings quality, "
              "AUM / volumes and payout instead of OCF/NI."),
    dict(name="bank / lender", symbols=set(), industries=("Banks", "Credit Services", "Mortgage Finance"),
         text="Lender: apply the bank metrics in skills/financial-data.md (GNPA/NNPA, credit cost, CRAR, ROA, P/B); "
              "FCF and gross margin are meaningless."),
    dict(name="insurer", symbols=set(), industries=("Insurance",),
         text="Insurer: value on embedded value (P/EV) and VNB margin, not PE alone; use the P/EV route for the entry price."),
    dict(name="commodity / PSU", symbols={"GESHIP", "WELCORP"},
         industries=("Steel", "Aluminum", "Thermal Coal", "Coking Coal", "Oil & Gas", "Utilities", "Marine Shipping",
                     "Other Industrial Metals", "Copper", "Gold", "Silver"),
         text="Cyclical / possibly state-owned: use mid-cycle earnings, not the latest year; note government ownership "
              "and capital-allocation risk."),
    dict(name="merger dilution", symbols={"HDFCBANK", "COHANCE"}, industries=(),
         text="Share count rose through a merger: dilution from that merger is allowed by R7, but check the deal terms."),
]
GENERAL_TRAPS = [
    "Bonus / split history: check it before trusting a PE band or multi-year CAGR (caveat in skills/financial-data.md).",
    "Promoter encumbrance: record pledges AND non-disposal undertakings in facts.encumbrance with what they secure "
    "(promoter_borrowing | company_funding | no_loan); the verdict command applies the >25% rulings (21 Dec 2026).",
]


def folder_name(company: str) -> str:
    """Report folder for a new company: NSE name without Ltd./Limited and a trailing Company/Co., apostrophes dropped,
    '&' -> 'and', everything else non-alphanumeric -> '-', ASCII only. "Dr. Reddy's Laboratories Ltd." ->
    Dr-Reddys-Laboratories."""
    n = unicodedata.normalize("NFKD", company).encode("ascii", "ignore").decode()
    n = re.sub(r"[\s.,]*\b(Ltd|Limited)\b\.?\s*$", "", n.strip(), flags=re.I)
    n = re.sub(r"[\s.,]*\b(Company|Co)\b\.?\s*$", "", n, flags=re.I)
    n = n.replace("'", "").replace("’", "").replace("&", " and ")
    return re.sub(r"[^A-Za-z0-9]+", "-", n).strip("-")


def result_date(r: dict) -> date | None:
    m = re.search(r"-(\d{8})\.md$", r.get("report", ""))
    return datetime.strptime(m.group(1), "%Y%m%d").date() if m else None


def load_results(folder: Path = RESULTS) -> dict:
    results, _ = checklist_result.load_dir(folder, repo=REPO)
    return results


def traps_for(c: dict) -> list[str]:
    ind = c.get("industry") or ""
    hits = [t["text"] for t in TRAPS if c["symbol"] in t["symbols"] or any(ind.startswith(i) for i in t["industries"])]
    return hits + GENERAL_TRAPS


def _num(x, nd=3):
    return None if x is None or pd.isna(x) else round(float(x), nd)


def select(screen: pd.DataFrame, members: set, verdicts=("PASS", "REVIEW"), results: dict | None = None,
           add=(), stale_days: int = 180, today: date | None = None) -> list[dict]:
    """Companies for a batch, largest market cap first. screen: a numbers-screen CSV (india_screen.py)."""
    results = {} if results is None else results
    today = today or date.today()
    s = screen.set_index("symbol")
    chosen = {x for x in members if x in s.index and s.at[x, "verdict"] in verdicts} | set(add)
    fresh = {k for k, r in results.items() if (d := result_date(r)) and (today - d).days <= stale_days}
    out = []
    for sym in chosen - fresh:
        r = s.loc[sym] if sym in s.index else pd.Series(dtype=object)
        txt = lambda k: r.get(k) if isinstance(r.get(k), str) else None  # noqa: E731
        name = txt("company") or sym
        folder = Path(results[sym]["report"]).parent.name if sym in results else folder_name(name)
        out.append(dict(symbol=sym, company=name, folder=folder, track=txt("track"),
                        industry=txt("yf_industry") or txt("nse_industry"), stage1=txt("verdict"),
                        review=txt("review") or "", fails=txt("fails") or "",
                        roe=_num(r.get("roe_avg")), ocf_ni=_num(r.get("ocf_to_ni")), profit_cagr=_num(r.get("eps_cagr")),
                        pe_last_fy=_num(r.get("pe_last_fy")), mcap_cr=_num(r.get("mcap_cr"), 1)))
    return sorted(out, key=lambda c: -(c["mcap_cr"] or 0))


def batch_path(name: str) -> Path:
    return BATCHES / f"{name}.json"


def load_batch(name: str) -> dict:
    p = batch_path(name)
    if not p.exists():
        sys.exit(f"no batch {name!r} in {BATCHES.relative_to(REPO)}; see `python3 tools/stage2.py list`")
    return json.loads(p.read_text())


def report_file(b: dict, c: dict) -> str:
    return f"reports/{c['folder']}/{c['folder']}-checklist-{b['date'].replace('-', '')}.md"


def status(b: dict, results_dir: Path = RESULTS, repo: Path = REPO) -> list[dict]:
    """Per company: 'done' (valid result dated on/after the batch), 'invalid' (problems listed) or 'not started'."""
    start = date.fromisoformat(b["date"])
    rows = []
    for c in b["companies"]:
        f = results_dir / f"{c['symbol']}.json"
        if not f.exists():
            rows.append(dict(symbol=c["symbol"], state="not started", problems=[]))
            continue
        try:
            d = json.loads(f.read_text())
        except ValueError as e:
            rows.append(dict(symbol=c["symbol"], state="invalid", problems=[f"not JSON: {e}"]))
            continue
        problems = checklist_result.validate(d, filename=f.name, repo=repo)
        when = result_date(d)
        if not problems and (when is None or when < start):
            rows.append(dict(symbol=c["symbol"], state="not started", problems=[f"only an older result ({when})"]))
        else:
            rows.append(dict(symbol=c["symbol"], state="invalid" if problems else "done", problems=problems))
    return rows


def prompt(b: dict, symbol: str, asof: str | None = None) -> str:
    c = next((x for x in b["companies"] if x["symbol"] == symbol.upper()), None)
    if c is None:
        raise KeyError(f"{symbol} is not in batch {b['name']}")
    pct = lambda x: "n/a" if x is None else f"{x:.0%}"  # noqa: E731
    ocf = "n/a" if c["ocf_ni"] is None else f"{c['ocf_ni']:.2f}"
    pe = "n/a" if c["pe_last_fy"] is None else f"{c['pe_last_fy']:.1f}x"
    mc = "n/a" if c["mcap_cr"] is None else f"₹{c['mcap_cr']:,.0f} Cr"
    nums = f"avg ROE {pct(c['roe'])}, OCF/NI {ocf}, profit CAGR {pct(c['profit_cagr'])}, PE last FY {pe}, market cap {mc}"
    stage1 = (c["stage1"] or "n/a") + (f" (review: {c['review']})" if c["review"] else "") \
        + (f" (fails: {c['fails']})" if c["fails"] else "")
    today = f"- Today is {date.fromisoformat(b['date']):%d %b %Y}" + (f"; latest NSE close in the local store: {asof}" if asof else "")
    lines = [f"Run a full investment checklist on {c['company']} (NSE: {c['symbol']}). Read local/stage2_brief.md first "
             "and follow it exactly.", "",
             today + ". Work out the latest filed results from today's date (SEBI: 45 days after a quarter, 60 after "
             "the fiscal year).",
             f"- Report: {report_file(b, c)}",
             f"- Result: local/stage2_results/{c['symbol']}.json (a Checklist result, schema 2: you record the facts, "
             f"`python3 tools/checklist_result.py verdict local/stage2_results/{c['symbol']}.json --write` decides the "
             f"verdict, then it must pass `python3 tools/checklist_result.py validate local/stage2_results/{c['symbol']}.json`)",
             f"- Screen track: {c['track']} (Yahoo industry: {c['industry']}). Stage-1 verdict: {stage1}",
             f"- Stage-1 numbers (Yahoo, re-verify): {nums}",
             "", "Known traps:"] + [f"- {t}" for t in traps_for(c)]
    return "\n".join(lines)


def latest_screen(index: str = "nifty500") -> Path:
    shots = sorted(SCREENS.glob(f"{index}-screen-*.csv"))
    if not shots:
        sys.exit(f"no {index} screen in {SCREENS.relative_to(REPO)}; run tools/india_screen.py first")
    return shots[-1]


def cmd_select(a) -> None:
    import india_data
    screen_file = Path(a.screen).resolve() if a.screen else latest_screen()
    members = set().union(*(set(india_data.load_index(i, refresh=False)["Symbol"]) for i in a.index))
    when = date.fromisoformat(a.date) if a.date else date.today()
    comps = select(pd.read_csv(screen_file), members, tuple(a.verdict), load_results(), a.add, a.stale_days, when)
    p = batch_path(a.name)
    if p.exists() and not a.force:
        sys.exit(f"{p.relative_to(REPO)} exists (use --force to overwrite)")
    src = str(screen_file.relative_to(REPO)) if screen_file.is_relative_to(REPO) else str(screen_file)
    rule = dict(screen=src, index=a.index, verdict=a.verdict, add=a.add, stale_days=a.stale_days)
    BATCHES.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(dict(name=a.name, date=when.isoformat(), rule=rule, companies=comps), ensure_ascii=False, indent=1))
    print(f"wrote {p.relative_to(REPO)}: {len(comps)} companies (est. ${2 * len(comps)}-{4 * len(comps)} at $2-4 each)")


def cmd_status(a) -> None:
    b = load_batch(a.name)
    rows = status(b)
    by = {k: [r for r in rows if r["state"] == k] for k in ("done", "invalid", "not started")}
    print(f"{b['name']} ({b['date']}): {len(by['done'])} done, {len(by['invalid'])} invalid, "
          f"{len(by['not started'])} not started, of {len(rows)}")
    for r in by["invalid"]:
        print(f"  INVALID {r['symbol']}: " + "; ".join(r["problems"]))
    todo = [r["symbol"] for r in by["invalid"] + by["not started"]]
    if todo:
        print(f"next {min(LAUNCH_AT_ONCE, len(todo))} to launch: {' '.join(todo[:LAUNCH_AT_ONCE])}")


def cmd_prompt(a) -> None:
    b = load_batch(a.name)
    try:
        import india_prices
        asof = f"{pd.read_parquet(india_prices.store_path(), columns=['date'])['date'].max():%d %b %Y}"
    except Exception:
        asof = None
    syms = [c["symbol"] for c in b["companies"]] if a.all else [a.symbol]
    try:
        print("\n\n---\n\n".join(prompt(b, s, asof) for s in syms))
    except KeyError as e:
        sys.exit(e.args[0])


def cmd_redate(a) -> None:
    b = load_batch(a.name)
    done = [r["symbol"] for r in status(b) if r["state"] != "not started"]
    if done:
        sys.exit(f"{b['name']} already has results ({' '.join(done[:5])}...): its date stays {b['date']}")
    b["date"] = a.date or date.today().isoformat()
    batch_path(a.name).write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print(f"{b['name']}: report date now {b['date']}")


def cmd_list(a) -> None:
    for p in sorted(BATCHES.glob("*.json")):
        b = json.loads(p.read_text())
        st = status(b)
        print(f"{b['name']}: {len(b['companies'])} companies, {sum(r['state'] == 'done' for r in st)} done")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("select")
    s.add_argument("--name", required=True)
    s.add_argument("--index", nargs="+", required=True)
    s.add_argument("--verdict", nargs="+", default=["PASS", "REVIEW"])
    s.add_argument("--add", nargs="*", default=[])
    s.add_argument("--stale-days", type=int, default=180)
    s.add_argument("--date", default=None, help="batch date YYYY-MM-DD (default today); used in report file names")
    s.add_argument("--screen", default=None, help="numbers-screen CSV (default: latest nifty500 screen)")
    s.add_argument("--force", action="store_true")
    t = sub.add_parser("status")
    t.add_argument("name")
    p = sub.add_parser("prompt")
    p.add_argument("name")
    p.add_argument("symbol", nargs="?")
    p.add_argument("--all", action="store_true")
    r = sub.add_parser("redate")
    r.add_argument("name")
    r.add_argument("--date", default=None)
    sub.add_parser("list")
    a = ap.parse_args(argv)
    if a.cmd == "prompt" and not (a.all or a.symbol):
        ap.error("prompt needs a SYMBOL or --all")
    {"select": cmd_select, "status": cmd_status, "prompt": cmd_prompt, "redate": cmd_redate, "list": cmd_list}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
