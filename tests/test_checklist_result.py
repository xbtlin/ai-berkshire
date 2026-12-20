#!/usr/bin/env python3
"""Checklist result module: tests through its interface (validate, load_dir) with synthetic results."""
import copy
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import checklist_result as C  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        (self.repo / "reports" / "X").mkdir(parents=True)
        (self.repo / "reports" / "X" / "X-checklist-20261220.md").write_text("# X\n")
        self.good = copy.deepcopy(C.EXAMPLE)
        self.good.update(symbol="XYZ", report="reports/X/X-checklist-20261220.md")

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, d, filename="XYZ.json"):
        return C.validate(d, filename=filename, repo=self.repo)


class TestValidate(Base):
    def test_valid_result_has_no_problems(self):
        self.assertEqual(self.check(self.good), [])

    def test_example_is_valid_in_the_real_repo(self):
        self.assertEqual(C.validate(C.EXAMPLE, filename="CANFINHOME.json"), [])

    def test_missing_field_is_reported(self):
        d = dict(self.good)
        del d["entry_basis"]
        self.assertTrue(any("missing fields: entry_basis" in p for p in self.check(d)))

    def test_fired_veto_requires_fail(self):
        d = dict(self.good, verdict="GREY", veto={"rule": "Promoter pledge >25%", "detail": "x", "status": "fired"})
        self.assertTrue(any("fired veto requires verdict FAIL" in p for p in self.check(d)))
        d["verdict"] = "FAIL"
        self.assertEqual(self.check(d), [])

    def test_contested_veto_allows_grey_not_pass(self):
        veto = {"rule": "Promoter pledge/encumbrance >25%", "detail": "NDU", "status": "contested"}
        self.assertEqual(self.check(dict(self.good, verdict="GREY", veto=veto)), [])
        self.assertTrue(any("contested veto cannot PASS" in p for p in self.check(dict(self.good, veto=veto))))

    def test_unknown_entry_basis_rejected(self):
        self.assertTrue(any("entry_basis must be one of" in p for p in self.check(dict(self.good, entry_basis="total"))))

    def test_free_text_entry_price_rejected(self):
        # the pre-schema shape: "₹868 (est.; ...)" in one string
        self.assertTrue(any("entry_price must be a positive number" in p
                            for p in self.check(dict(self.good, entry_price="₹868 (est.)"))))

    def test_null_entry_allowed_for_non_pass_only(self):
        d = dict(self.good, verdict="FAIL", entry_price=None, entry_basis=None)
        self.assertEqual(self.check(d), [])
        self.assertTrue(any("PASS needs an entry_price" in p for p in self.check(dict(d, verdict="PASS"))))

    def test_stars_must_be_whole_1_to_5(self):
        d = dict(self.good, stars=dict(self.good["stars"], moat=3.5))
        self.assertTrue(any("stars must be whole numbers" in p for p in self.check(d)))

    def test_symbol_must_match_file_name(self):
        self.assertTrue(any("does not match file name" in p for p in self.check(self.good, filename="ABC.json")))

    def test_missing_report_file(self):
        d = dict(self.good, report="reports/Nope/Nope-checklist-20261220.md")
        self.assertTrue(any("report file not found" in p for p in self.check(d)))

    def test_data_issues_must_be_list(self):
        self.assertTrue(any("data_issues must be a list" in p for p in self.check(dict(self.good, data_issues="none"))))

    def test_bad_audit_outcome(self):
        d = dict(self.good, audit={"date": "2026-12-20", "source": "filings", "outcome": "maybe"})
        self.assertTrue(any("audit.outcome" in p for p in self.check(d)))

    def test_non_object_never_raises(self):
        self.assertEqual(C.validate([1, 2]), ["result is not a JSON object"])


class TestTargets(Base):
    def test_targets_must_be_ordered(self):
        d = dict(self.good, target_bear=1300)
        self.assertTrue(any("bear <= base <= bull" in p for p in self.check(d)))

    def test_targets_all_or_nothing(self):
        d = dict(self.good, target_bull=None)
        self.assertTrue(any("all positive numbers or all null" in p for p in self.check(d)))

    def test_pass_needs_targets_but_fail_may_omit(self):
        none = dict(target_bear=None, target_base=None, target_bull=None)
        self.assertTrue(any("PASS needs targets" in p for p in self.check(dict(self.good, **none))))
        self.assertEqual(self.check(dict(self.good, verdict="FAIL", **none)), [])


class TestLoadDir(Base):
    def test_valid_loaded_invalid_rejected_with_reasons(self):
        folder = self.repo / "results"
        folder.mkdir()
        (folder / "XYZ.json").write_text(json.dumps(self.good))
        (folder / "BAD.json").write_text(json.dumps(dict(self.good, symbol="BAD", verdict="MAYBE")))
        (folder / "BROKEN.json").write_text("{not json")
        results, rejects = C.load_dir(folder, repo=self.repo)
        self.assertEqual(list(results), ["XYZ"])
        reasons = dict(rejects)
        self.assertEqual(set(reasons), {"BAD.json", "BROKEN.json"})
        self.assertTrue(any("verdict must be one of" in p for p in reasons["BAD.json"]))
        self.assertTrue(reasons["BROKEN.json"][0].startswith("not valid JSON"))


if __name__ == "__main__":
    unittest.main()
