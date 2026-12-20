#!/usr/bin/env python3
"""Checklist result: the structured outcome of one /investment-checklist run (one company, one JSON file).

Single source of truth for the stage-2 contract between research agents and the reports that consume them.

    python3 tools/checklist_result.py example                 # print a valid, filled-in result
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
FIELDS = ("symbol", "verdict", "veto", "stars", "pe_ttm", "pe_basis", "pe_note", "entry_price", "entry_basis",
          "entry_note") + TARGETS + ("one_line", "report", "data_issues")
OPTIONAL = ("audit",)

EXAMPLE = {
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


def _num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x > 0


def validate(d: object, filename: str | None = None, repo: Path = REPO) -> list[str]:
    """Return every problem with one result (empty list = valid). Never raises on bad data."""
    if not isinstance(d, dict):
        return ["result is not a JSON object"]
    p: list[str] = []
    missing = [k for k in FIELDS if k not in d]
    if missing:
        p.append(f"missing fields: {', '.join(missing)}")
    extra = [k for k in d if k not in FIELDS + OPTIONAL]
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
    return p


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
    a = ap.parse_args(argv)
    if a.cmd == "example":
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=2))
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
