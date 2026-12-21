#!/usr/bin/env python3
"""Checklist result: the structured outcome of one /investment-checklist run (one company, one JSON file).

Single source of truth for the stage-2 contract between research agents and the reports that consume them.

    python3 tools/checklist_result.py example                 # print a valid, filled-in (schema 2) result
    python3 tools/checklist_result.py verdict FILE [--write]  # compute the verdict from the result's facts
    python3 tools/checklist_result.py audit FILE --source S [--date D]   # after an audit corrected the facts
    python3 tools/checklist_result.py validate FILE [FILE...]  # exit 1 and list problems if any file is invalid

Library use:
    results, rejects = load_dir(Path("local/stage2_results"))   # {symbol: dict}, [(filename, [problems])]
    problems = validate(data, filename="BLS.json")              # [] when valid

Invariants (enforced by validate):
- verdict is PASS, GREY or FAIL; a FIRED veto forces FAIL; a CONTESTED veto allows GREY (never PASS).
- all five stars present, whole numbers 1-5.
- target_bear / target_base / target_bull: 3-year share-price targets of the report's scenario table, ex-dividends; all
  three numbers (bear <= base <= bull) or all null. target_base is the scenario the entry price was derived from.
- entry_price / pe_ttm are numbers (or null when genuinely not meaningful), each with a basis from a fixed list.
- the symbol matches the file name; the report path exists (relative to the repo root).
- data_issues is a list of strings; audit, if present, has date (YYYY-MM-DD), source and outcome.

Schema 2 ("schema": 2): the agent records Checklist facts and the verdict is computed, not judged.
- facts: price, dividend_yield (regular only), eps_reported, eps_base_3y, price_note, encumbrance, receivables,
  auditor, other_vetoes, downgrade (see FACT_KEYS and compute_verdict()).
- verdict(), veto and computed are derived from facts + target_base by compute_verdict(); validate rejects a schema-2 result
  whose stored verdict, veto or computed block differs from a fresh computation.
Results without "schema" are schema 1 (legacy): verdict and veto as the agent recorded them, checked as before.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

VERDICTS = ("PASS", "GREY", "FAIL")
STAR_KEYS = ("competence", "business", "moat", "management", "safety")
VETO_STATUS = ("fired", "contested")
PE_BASIS = ("reported", "underlying", "normalised")
ENTRY_BASIS = ("price-only", "incl-dividends")
AUDIT_OUTCOME = ("confirmed", "downgraded", "upgraded")
TARGETS = ("target_bear", "target_base", "target_bull")
# Verdict rules. Each threshold is a user ruling; change one only with a new ruling (and a commit saying so).
HORIZON_YEARS = 3
FAIL_BELOW = 0.08          # base-case return (price CAGR to target_base + regular dividend yield) < 8%/yr => FAIL (21 Dec 2026)
PASS_FROM = 0.12           # 8% to <12% => GREY at best; >= 12% => PASS possible (21 Dec 2026)
FLAT_PASS_FROM = 0.12      # a PASS must also return >= 12%/yr at today's PE on reported EPS, else GREY (21 Dec 2026)
ENCUMBRANCE_LINE = 25.0    # % of promoter shares pledged or under a non-disposal undertaking (20-21 Dec 2026)
RECEIVABLES_OCF_PAT = 1.0  # receivables outgrowing revenue: contested at 5-yr OCF/PAT >= 1.0x, fired below (21 Dec 2026)
RETURN_DP = 3              # returns compared at 0.1 percentage point, as reports print them (22 Dec 2026)

SECURES = ("promoter_borrowing", "company_funding", "no_loan")
AUDITOR_FINDINGS = ("clean", "annual_qualified", "resignation", "quarterly_only")
FACT_KEYS = ("price", "dividend_yield", "eps_reported", "eps_base_3y", "price_note", "encumbrance", "receivables",
             "auditor", "other_vetoes", "downgrade")
COMPUTED_KEYS = ("base_return", "flat_return", "ceiling", "reasons")
RULE_ENCUMBRANCE = "Promoter pledge/encumbrance >25%"
RULE_RECEIVABLES = "Receivables outgrowing revenue"
RULE_AUDITOR = "Auditor opinion"

FIELDS = ("symbol", "verdict", "veto", "stars", "pe_ttm", "pe_basis", "pe_note", "entry_price", "entry_basis",
          "entry_note") + TARGETS + ("one_line", "report", "data_issues")
OPTIONAL = ("audit",)
V2_FIELDS = ("schema", "facts", "computed")

EXAMPLE_V1 = {
    "symbol": "CANFINHOME",
    "verdict": "PASS",
    "veto": None,
    "stars": {"competence": 4, "business": 4, "moat": 3, "management": 3, "safety": 4},
    "pe_ttm": 9.1,
    "pe_basis": "normalised",
    "pe_note": "EPS ₹81.04 (est.) after removing a one-off Q4 FY26 tax credit; 8.6x reported; 1st pct of 10-yr band",
    "entry_price": 868,
    "entry_basis": "price-only",
    "entry_note": "price for ~12%/yr in the base case (11% EPS growth, 11x exit), est.",
    "target_bear": 648,
    "target_base": 1219,
    "target_bull": 1726,
    "one_line": "~20% ROE home lender at 9x earnings / 1.5x book; risks: SMA pool, slower growth, two branch frauds.",
    "report": "reports/Can-Fin-Homes/Can-Fin-Homes-checklist-20261220.md",
    "data_issues": ["related-party note not read"],
    "audit": {"date": "2026-12-20", "source": "company filings (Q2 FY27 results, FY26 AR, Sep-26 SHP)",
              "outcome": "confirmed"},
}


EXAMPLE_FACTS = {
    "price": 740.0,
    "dividend_yield": 0.02,
    "eps_reported": 86.0,
    "eps_base_3y": 117.0,
    "price_note": "",
    "encumbrance": {"pct_promoter": 0.0, "secures": "no_loan", "detail": "no pledge or NDU in Sep-26 SHP"},
    "receivables": None,
    "auditor": {"finding": "clean", "detail": "FY26 annual opinion unmodified"},
    "other_vetoes": [],
    "downgrade": None,
}


def _num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x > 0

ORDER = {"FAIL": 0, "GREY": 1, "PASS": 2}


def _lower(a: str, b: str) -> str:
    return a if ORDER[a] <= ORDER[b] else b


def _ret(end, start, yld) -> float | None:
    if not (_num(end) and _num(start)) or not isinstance(yld, (int, float)) or isinstance(yld, bool) or yld < 0:
        return None
    return round((end / start) ** (1 / HORIZON_YEARS) - 1 + yld, RETURN_DP)


def _vetoes(f: dict) -> list[dict]:
    """Veto findings ({rule, detail, status}) from the facts; rulings decide fired vs contested."""
    out = []
    e = f.get("encumbrance")
    if e and isinstance(e.get("pct_promoter"), (int, float)) and e["pct_promoter"] > ENCUMBRANCE_LINE:
        status = "fired" if e.get("secures") == "promoter_borrowing" else "contested"
        out.append(dict(rule=RULE_ENCUMBRANCE, status=status,
                        detail=f"{e['pct_promoter']:g}% of promoter shares, secures {e.get('secures')}: {e.get('detail', '')}".rstrip(": ")))
    r = f.get("receivables")
    if r and r.get("outgrow_revenue") is True:
        ocf = r.get("ocf_pat_5y")
        known = isinstance(ocf, (int, float)) and not isinstance(ocf, bool)
        status = "fired" if known and round(ocf, 2) < RECEIVABLES_OCF_PAT else "contested"
        ocf_txt = f"5-yr OCF/PAT {ocf:.2f}x" if known else "5-yr OCF/PAT not known"
        out.append(dict(rule=RULE_RECEIVABLES, status=status, detail=f"{ocf_txt}: {r.get('detail', '')}".rstrip(": ")))
    a = f.get("auditor")
    if a and a.get("finding") in ("annual_qualified", "resignation", "quarterly_only"):
        status = "contested" if a["finding"] == "quarterly_only" else "fired"
        out.append(dict(rule=RULE_AUDITOR, status=status, detail=f"{a['finding']}: {a.get('detail', '')}".rstrip(": ")))
    out += [dict(rule=v["rule"], detail=v["detail"], status=v["status"]) for v in f.get("other_vetoes") or []]
    return out


def compute_verdict(facts: dict, target_base) -> dict:
    """The verdict from Checklist facts: {verdict, veto, computed}. Rules, in order:
    1. a fired veto => FAIL;
    2. price ceiling from the base-case return: not computable => GREY, < FAIL_BELOW => FAIL, < PASS_FROM => GREY,
       else PASS; a PASS whose flat-multiple return is not computable or < FLAT_PASS_FROM is capped at GREY;
    3. a contested veto caps at GREY; 4. the agent's downgrade (never an upgrade) lowers it further.
    Returns are rounded to 0.1 percentage point before comparing. Stars play no part."""
    f = facts or {}
    reasons: list[str] = []
    yld = f.get("dividend_yield")
    base = _ret(target_base, f.get("price"), yld)
    flat = _ret(f.get("eps_base_3y"), f.get("eps_reported"), yld)
    if base is None:
        ceiling = "GREY"
        reasons.append("price test not computable" + (f" ({f['price_note']})" if f.get("price_note") else ""))
    elif base < FAIL_BELOW:
        ceiling = "FAIL"
        reasons.append(f"base-case return {base:.1%}/yr < {FAIL_BELOW:.0%}")
    elif base < PASS_FROM:
        ceiling = "GREY"
        reasons.append(f"base-case return {base:.1%}/yr: {FAIL_BELOW:.0%} to <{PASS_FROM:.0%} caps at GREY")
    else:
        ceiling = "PASS"
        reasons.append(f"base-case return {base:.1%}/yr >= {PASS_FROM:.0%}")
        if flat is None:
            ceiling = "GREY"
            reasons.append("flat-multiple return not computable: PASS capped at GREY")
        elif flat < FLAT_PASS_FROM:
            ceiling = "GREY"
            reasons.append(f"flat-multiple return {flat:.1%}/yr < {FLAT_PASS_FROM:.0%}: PASS capped at GREY")
        else:
            reasons.append(f"flat-multiple return {flat:.1%}/yr >= {FLAT_PASS_FROM:.0%}")
    v = ceiling
    vetoes = _vetoes(f)
    fired = [x for x in vetoes if x["status"] == "fired"]
    contested = [x for x in vetoes if x["status"] == "contested"]
    for x in fired:
        reasons.append(f"fired veto: {x['rule']} => FAIL")
    for x in contested:
        reasons.append(f"contested veto: {x['rule']} => GREY at most")
    if fired:
        v = "FAIL"
    elif contested:
        v = _lower(v, "GREY")
    d = f.get("downgrade")
    if d and d.get("to") in ORDER and ORDER[d["to"]] < ORDER[v]:
        v = d["to"]
        reasons.append(f"downgraded to {v}: {d.get('reason', '')}")
    veto = (fired or contested or [None])[0]
    return dict(verdict=v, veto=veto, computed=dict(base_return=base, flat_return=flat, ceiling=ceiling, reasons=reasons))


def _facts_problems(f: object) -> list[str]:
    if not isinstance(f, dict):
        return ["facts must be an object"]
    p = []
    missing = [k for k in FACT_KEYS if k not in f]
    if missing:
        p.append(f"facts missing: {', '.join(missing)}")
    extra = [k for k in f if k not in FACT_KEYS]
    if extra:
        p.append(f"facts has unknown keys: {', '.join(extra)}")
    for k in ("price", "eps_base_3y"):
        if f.get(k) is not None and not _num(f[k]):
            p.append(f"facts.{k} must be a positive number or null")
    eps = f.get("eps_reported")
    if eps is not None and not (isinstance(eps, (int, float)) and not isinstance(eps, bool)):
        p.append("facts.eps_reported must be a number or null (zero or negative: flat-multiple not computable)")
    y = f.get("dividend_yield")
    if y is not None and not (isinstance(y, (int, float)) and not isinstance(y, bool) and 0 <= y < 0.5):
        p.append("facts.dividend_yield must be a fraction (0.012 = 1.2%), regular dividends only")
    if not isinstance(f.get("price_note", ""), str):
        p.append("facts.price_note must be a string")
    if any(f.get(k) is None for k in ("price", "dividend_yield", "eps_reported", "eps_base_3y")) and not f.get("price_note"):
        p.append("facts.price_note must say why a price fact is null")
    e = f.get("encumbrance")
    if e is not None and not (isinstance(e, dict) and isinstance(e.get("pct_promoter"), (int, float))
                              and e.get("secures") in SECURES and isinstance(e.get("detail"), str)):
        p.append(f"facts.encumbrance must be null or {{pct_promoter, secures: {'|'.join(SECURES)}, detail}}")
    r = f.get("receivables")
    if r is not None and not (isinstance(r, dict) and isinstance(r.get("outgrow_revenue"), bool)
                              and (r.get("ocf_pat_5y") is None or isinstance(r.get("ocf_pat_5y"), (int, float)))
                              and isinstance(r.get("detail"), str)):
        p.append("facts.receivables must be null or {outgrow_revenue: bool, ocf_pat_5y: number|null, detail}")
    a = f.get("auditor")
    if a is not None and not (isinstance(a, dict) and a.get("finding") in AUDITOR_FINDINGS and isinstance(a.get("detail"), str)):
        p.append(f"facts.auditor must be null or {{finding: {'|'.join(AUDITOR_FINDINGS)}, detail}}")
    ov = f.get("other_vetoes")
    if not isinstance(ov, list) or not all(isinstance(v, dict) and set(v) == {"rule", "detail", "status"}
                                           and v["status"] in VETO_STATUS for v in ov):
        p.append("facts.other_vetoes must be a list of {rule, detail, status: fired|contested}")
    dg = f.get("downgrade")
    if dg is not None and not (isinstance(dg, dict) and dg.get("to") in ("GREY", "FAIL")
                               and isinstance(dg.get("reason"), str) and dg["reason"].strip()):
        p.append("facts.downgrade must be null or {to: GREY|FAIL, reason}")
    return p


def apply_verdict(d: dict) -> dict:
    """Return a copy of a schema-2 result with verdict, veto and computed filled from its facts."""
    out = dict(d)
    out.update(compute_verdict(d.get("facts") or {}, d.get("target_base")))
    return out


def validate(d: object, filename: str | None = None, repo: Path = REPO) -> list[str]:
    """Return every problem with one result (empty list = valid). Never raises on bad data."""
    if not isinstance(d, dict):
        return ["result is not a JSON object"]
    p: list[str] = []
    v2 = "schema" in d
    if v2 and d["schema"] != 2:
        return [f"schema must be 2 (or absent for a legacy result), got {d['schema']!r}"]
    required = FIELDS + (V2_FIELDS if v2 else ())
    missing = [k for k in required if k not in d]
    if missing:
        p.append(f"missing fields: {', '.join(missing)}")
    extra = [k for k in d if k not in required + OPTIONAL]
    if extra:
        p.append(f"unknown fields: {', '.join(extra)}")

    sym = d.get("symbol")
    if not isinstance(sym, str) or not sym:
        p.append("symbol must be a non-empty string")
    elif filename and Path(filename).stem != sym:
        p.append(f"symbol {sym!r} does not match file name {Path(filename).name!r}")

    verdict = d.get("verdict")
    if verdict not in VERDICTS:
        p.append(f"verdict must be one of {VERDICTS}, got {verdict!r}")

    veto = d.get("veto")
    if veto is not None:
        if not isinstance(veto, dict) or set(veto) != {"rule", "detail", "status"}:
            p.append("veto must be null or {rule, detail, status}")
        elif veto["status"] not in VETO_STATUS:
            p.append(f"veto.status must be one of {VETO_STATUS}, got {veto['status']!r}")
        elif not (isinstance(veto["rule"], str) and veto["rule"].strip()):
            p.append("veto.rule must name the checklist rule")
        elif veto["status"] == "fired" and verdict != "FAIL":
            p.append(f"a fired veto requires verdict FAIL, got {verdict!r}")
        elif veto["status"] == "contested" and verdict == "PASS":
            p.append("a contested veto cannot PASS (use GREY until the call is made)")

    stars = d.get("stars")
    if not isinstance(stars, dict) or set(stars) != set(STAR_KEYS):
        p.append(f"stars must have exactly {STAR_KEYS}")
    else:
        bad = [k for k, v in stars.items() if not (isinstance(v, int) and not isinstance(v, bool) and 1 <= v <= 5)]
        if bad:
            p.append(f"stars must be whole numbers 1-5: {', '.join(bad)}")

    for val, basis, allowed in (("pe_ttm", "pe_basis", PE_BASIS), ("entry_price", "entry_basis", ENTRY_BASIS)):
        v, b = d.get(val), d.get(basis)
        if v is None:
            if b is not None:
                p.append(f"{basis} must be null when {val} is null")
        elif not _num(v):
            p.append(f"{val} must be a positive number or null, got {v!r}")
        elif b not in allowed:
            p.append(f"{basis} must be one of {allowed}, got {b!r}")
    for k in ("pe_note", "entry_note", "one_line"):
        if k in d and not isinstance(d[k], str):
            p.append(f"{k} must be a string")
    if verdict == "PASS" and d.get("entry_price") is None:
        p.append("a PASS needs an entry_price")
    tv = [d.get(k) for k in TARGETS]
    if all(v is None for v in tv):
        if verdict == "PASS":
            p.append("a PASS needs targets (target_bear, target_base, target_bull)")
    elif not all(_num(v) for v in tv):
        p.append("targets must be all positive numbers or all null")
    elif not tv[0] <= tv[1] <= tv[2]:
        p.append(f"targets must satisfy bear <= base <= bull, got {tv}")

    rep = d.get("report")
    if not isinstance(rep, str) or not rep.startswith("reports/") or not rep.endswith(".md"):
        p.append("report must be a path like reports/{Folder}/{Folder}-checklist-YYYYMMDD.md")
    elif not (repo / rep).is_file():
        p.append(f"report file not found: {rep}")

    di = d.get("data_issues")
    if not isinstance(di, list) or not all(isinstance(x, str) and x.strip() for x in di):
        p.append("data_issues must be a list of non-empty strings ([] when none)")

    if "audit" in d:
        a = d["audit"]
        if not isinstance(a, dict) or set(a) != {"date", "source", "outcome"}:
            p.append("audit must be {date, source, outcome}")
        else:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(a["date"])):
                p.append("audit.date must be YYYY-MM-DD")
            if a["outcome"] not in AUDIT_OUTCOME:
                p.append(f"audit.outcome must be one of {AUDIT_OUTCOME}")

    if v2 and "facts" in d:
        fp = _facts_problems(d["facts"])
        p += fp
        if not fp:
            want = compute_verdict(d["facts"], d.get("target_base"))
            for k in ("verdict", "veto", "computed"):
                if d.get(k) != want[k]:
                    p.append(f"{k} does not match the facts (computed: {json.dumps(want[k], ensure_ascii=False)}); "
                             "run `python3 tools/checklist_result.py verdict FILE --write`")
    return p


EXAMPLE = apply_verdict(dict(
    {k: v for k, v in EXAMPLE_V1.items() if k not in ("verdict", "veto", "audit")},
    schema=2, verdict=None, veto=None, facts=EXAMPLE_FACTS, computed=None,
    one_line="(illustrative schema-2 example) ~20% ROE home lender; risks: SMA pool, slower growth, two branch frauds."))


def audit(d: dict, source: str, when: str) -> dict:
    """Record an independent audit on a schema-2 result whose facts the auditor has corrected: the verdict is
    recomputed and the outcome follows from old vs new verdict."""
    old = d.get("verdict")
    out = apply_verdict(d)
    new = out["verdict"]
    outcome = "confirmed" if old == new or old not in ORDER else ("downgraded" if ORDER[new] < ORDER[old] else "upgraded")
    out["audit"] = dict(date=when, source=source, outcome=outcome)
    return out


def load_dir(folder: Path, repo: Path = REPO) -> tuple[dict[str, dict], list[tuple[str, list[str]]]]:
    """Load every *.json result in a folder: (valid results by symbol, rejects as (file name, problems))."""
    results: dict[str, dict] = {}
    rejects: list[tuple[str, list[str]]] = []
    for f in sorted(Path(folder).glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            rejects.append((f.name, [f"not valid JSON: {e}"]))
            continue
        problems = validate(d, filename=f.name, repo=repo)
        if problems:
            rejects.append((f.name, problems))
        else:
            results[d["symbol"]] = d
    return results, rejects


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("example", help="print a valid, filled-in result")
    v = sub.add_parser("validate", help="validate result files")
    v.add_argument("files", nargs="+")
    vd = sub.add_parser("verdict", help="compute verdict, veto and computed from a schema-2 result's facts")
    vd.add_argument("file")
    vd.add_argument("--write", action="store_true", help="store them in the file")
    au = sub.add_parser("audit", help="recompute after an audit corrected the facts; record the audit")
    au.add_argument("file")
    au.add_argument("--source", required=True)
    au.add_argument("--date", default=None, help="YYYY-MM-DD (default today)")
    a = ap.parse_args(argv)
    if a.cmd == "example":
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=2))
        return 0
    if a.cmd in ("verdict", "audit"):
        f = Path(a.file)
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("schema") != 2:
            print(f"{f.name}: not a schema-2 result (no facts to compute from)")
            return 1
        fp = _facts_problems(d.get("facts"))
        if fp:
            print(f"{f.name}: fix the facts first:\n  - " + "\n  - ".join(fp))
            return 1
        if a.cmd == "audit":
            from datetime import date
            out = audit(d, a.source, a.date or date.today().isoformat())
        else:
            out = apply_verdict(d)
        c = out["computed"]
        pct = lambda x: "n/a" if x is None else f"{x:.1%}"  # noqa: E731
        print(f"{d.get('symbol')}: {out['verdict']}  (base-case {pct(c['base_return'])}/yr, "
              f"flat-multiple {pct(c['flat_return'])}/yr, price ceiling {c['ceiling']})")
        for r in c["reasons"]:
            print(f"  - {r}")
        if out["veto"]:
            print(f"  veto: {out['veto']['status']}: {out['veto']['rule']} ({out['veto']['detail']})")
        if a.cmd == "audit":
            print(f"  audit: {out['audit']['outcome']}")
        if a.write or a.cmd == "audit":
            f.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"wrote {f}")
        return 0
    bad = 0
    for name in a.files:
        f = Path(name)
        try:
            problems = validate(json.loads(f.read_text(encoding="utf-8")), filename=f.name)
        except (OSError, json.JSONDecodeError) as e:
            problems = [str(e)]
        if problems:
            bad += 1
            print(f"INVALID {f.name}:")
            for x in problems:
                print(f"  - {x}")
        else:
            print(f"ok {f.name}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
