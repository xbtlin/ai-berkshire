"""Integrity of the frozen fixtures and metrics. No candidate check is executed."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import meta_eval
import offline


class TestEvaluatorFixtures(unittest.TestCase):
    def check_set(self, name, ids, counts, label):
        rows = json.loads((meta_eval.DATA / f"{name}.json").read_text(encoding="utf-8"))
        self.assertEqual(Counter(r["id"] for r in rows), Counter(ids))
        texts = set()
        for row in rows:
            with self.subTest(case=row["id"]):
                self.assertIs(type(row[label]), bool)
                keys = ("text", "quote") if name == "quotes" else ("text",)
                fields = tuple(row[k].strip() for k in keys)
                self.assertTrue(all(fields) and row["group"].strip() and row["why"].strip())
                texts.add(fields)
        self.assertEqual(len(texts), len(rows), "Duplicate input, possibly across splits")
        expected = {(split, flag): n for split, n in counts.items() for flag in (False, True)}
        self.assertEqual(Counter((r["split"], r[label]) for r in rows), expected)

    def test_math(self):
        ids = {f"MATH-{i:03}" for i in range(1, 81)}
        self.check_set("math", ids, {"dev": 16, "validation": 24}, "fail")

    def test_fresh_challenge(self):
        ids = {f"FRESH-{i:03}" for i in range(1, 41)}
        self.check_set("challenge", ids, {"challenge": 20}, "fail")
        old = json.loads((meta_eval.DATA / "math.json").read_text(encoding="utf-8"))
        new = json.loads((meta_eval.DATA / "challenge.json").read_text(encoding="utf-8"))
        self.assertFalse({x["text"] for x in old} & {x["text"] for x in new})

    def test_acceptance(self):
        ids = {f"FINAL-{i:02}" for i in range(1, 41)}
        self.check_set("acceptance", ids, {"acceptance": 20}, "fail")

    def test_no_overlapping_math_examples(self):
        seen = set()
        for batch in meta_eval.FILES["math"]:
            for row in json.loads((meta_eval.DATA / (batch + ".json")).read_text(encoding="utf-8")):
                if "fail" in row:
                    key = "".join(row["text"].split())
                    self.assertNotIn(key, seen)
                    seen.add(key)

    def test_independent_audit(self):
        audit = json.loads((meta_eval.DATA / "audit.json").read_text(encoding="utf-8"))
        self.assertEqual(len(audit), 48)
        self.assertEqual(len({row["id"] for row in audit}), 48)
        inputs = {row["text"] for name in ("math", "quotes", "challenge")
                  for row in json.loads((meta_eval.DATA / (name + ".json")).read_text(encoding="utf-8"))}
        for key, n in (("fail", 16), ("valid", 8)):
            rows = [row for row in audit if key in row]
            self.assertEqual(Counter(row[key] for row in rows), Counter({True: n, False: n}))
            for row in rows:
                self.assertEqual(row["split"], "audit")
                self.assertNotIn(row["text"], inputs)
                self.assertIs(type(row[key]), bool)
                self.assertEqual("quote" in row, key == "valid")
                self.assertTrue(row["why"].strip())

    def test_frozen_data_and_failure_references(self):
        ref = json.loads((meta_eval.DATA / "reference.json").read_text(encoding="utf-8"))
        datasets = {name for batches in meta_eval.FILES.values() for name in batches}
        seen = set()
        self.assertEqual(set(ref["sha256"]), datasets)
        for name, digest in ref["sha256"].items():
            raw = (meta_eval.DATA / (name + ".json")).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), digest)
            for row in json.loads(raw.decode("utf-8")):
                self.assertNotIn(row["id"], seen)
                seen.add(row["id"])
        for entry in ref["first_use"] + [ref["known_errors"]]:
            self.assertTrue(set(entry["missed"] + entry["false_positives"]) <= seen)
            self.assertTrue(set(entry["missed"]).isdisjoint(entry["false_positives"]))

    def test_same_error_rate_cannot_hide_a_regression(self):
        known = {"missed": ["a"], "false_positives": ["b"]}
        scores = {"math": {"dev": {"missed": ["c"], "false_positives": ["b"]}}}
        self.assertEqual(offline.regressions(scores, known), {"c"})
        scores["math"]["dev"]["missed"] = []
        self.assertFalse(offline.regressions(scores, known))

    def test_quotes(self):
        ids = {f"{prefix}{i:02}" for prefix in ("D", "V") for i in range(1, 11)}
        self.check_set("quotes", ids, {"dev": 5, "validation": 5}, "valid")

    def test_confusion_matrix(self):
        rows = [
            ("a", True, True), ("b", True, True),
            ("c", False, False), ("d", False, False),
            ("e", False, True),
            ("f", True, False), ("g", True, False), ("h", True, False),
        ]
        self.assertEqual(meta_eval._metrics(rows), {
            "tp": 2, "tn": 2, "fp": 1, "fn": 3,
            "precision": 0.666667, "recall": 0.4, "f1": 0.5,
            "missed": ["f", "g", "h"], "false_positives": ["e"],
        })

    def test_undefined_ratios_are_not_perfect_scores(self):
        result = meta_eval._metrics([("a", False, False)])
        for key in ("precision", "recall", "f1"):
            self.assertIsNone(result[key])
