#!/usr/bin/env python3
"""Offline evaluator checks. Positive means an incorrect equation or an invalid quote."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from checks_l1 import check_r_d01_explicit_math
from judge_l2 import verify_quote

DATA = HERE / "verification"
SPLITS = ("dev", "validation", "challenge", "audit", "acceptance")
# Development and initial validation were frozen together, later batches separately.
FILES = {"math": ("math", "challenge", "audit", "acceptance"), "quotes": ("quotes", "audit")}


def _ratio(a, b):
    return round(a / b, 6) if b else None


def _metrics(rows):
    tp = sum(expected and predicted for _, expected, predicted in rows)
    tn = sum(not expected and not predicted for _, expected, predicted in rows)
    missed = [rid for rid, expected, predicted in rows if expected and not predicted]
    false_positives = [rid for rid, expected, predicted in rows if predicted and not expected]
    fp, fn = len(false_positives), len(missed)
    return {
        "tp": tp, "tn": tn, "fp": fp, "fn": fn,
        "precision": _ratio(tp, tp + fp), "recall": _ratio(tp, tp + fn),
        "f1": _ratio(2 * tp, 2 * tp + fp + fn),
        "missed": missed, "false_positives": false_positives,
    }


def _score(engine, records):
    groups, rows = {}, {}
    for case in records:
        rid = case["id"]
        label = case["fail" if engine == "math" else "valid"]
        if rid in rows or type(label) is not bool:
            raise ValueError(f"{engine}/{rid}: duplicate case or non-boolean label")
        if engine == "math":
            status = check_r_d01_explicit_math(case["text"])["status"]
            if status not in ("PASS", "FAIL"):
                raise ValueError(f"{engine}/{rid}: unexpected status {status}")
            expected, predicted = label, status == "FAIL"
        else:
            expected, predicted = not label, not verify_quote(case["quote"], case["text"])
        rows[rid] = (rid, expected, predicted)
        groups.setdefault(case["group"], []).append(rows[rid])
    if not groups:
        raise ValueError(f"{engine}: empty split")
    result = _metrics(rows.values())
    result["groups"] = {key: _metrics(group) for key, group in groups.items()}
    return result


def evaluate(split=None):
    """Report micro-averages by engine and split. Undefined ratios serialize as null."""
    if split is not None and split not in SPLITS:
        raise ValueError(f"Unknown split: {split}")
    result = {}
    for name, batches in FILES.items():
        by_split = {}
        for batch in batches:
            parts = ("dev", "validation") if batch == name else (batch,)
            if split and split not in parts:
                continue
            rows = json.loads((DATA / f"{batch}.json").read_text(encoding="utf-8"))
            for part in parts:
                if not split or split == part:
                    by_split[part] = _score(name, (r for r in rows if r["split"] == part
                                                  and ("quote" in r) == (name == "quotes")))
        if by_split:
            result[name] = by_split
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", choices=SPLITS)
    print(json.dumps(evaluate(parser.parse_args().split), ensure_ascii=False, indent=2))
