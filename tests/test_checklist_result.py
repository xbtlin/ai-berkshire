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
        self.good = copy.deepcopy(C.EXAMPLE_V1)
        self.good.update(symbol="XYZ", report="reports/X/X-checklist-20261220.md")

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, d, filename="XYZ.json"):
        return C.validate(d, filename=filename, repo=self.repo)


class TestValidate(Base):
    def test_valid_result_has_no_problems(self):
        self.assertEqual(self.check(self.good), [])

    def test_examples_are_valid_in_the_real_repo(self):
        self.assertEqual(C.validate(C.EXAMPLE, filename="CANFINHOME.json"), [])
        self.assertEqual(C.validate(C.EXAMPLE_V1, filename="CANFINHOME.json"), [])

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


def facts(**kw):
    f = copy.deepcopy(C.EXAMPLE_FACTS)
    f.update(kw)
    return f


def V(target_base=1219, **kw):
    return C.compute_verdict(facts(**kw), target_base)


class TestVerdict(unittest.TestCase):
    """compute_verdict(facts, target_base): price = 740, yield 2%, EPS 86 -> 117 unless overridden."""

    def test_clean_pass(self):
        r = V()
        self.assertEqual((r["verdict"], r["veto"]), ("PASS", None))
        self.assertEqual((r["computed"]["base_return"], r["computed"]["flat_return"]), (0.201, 0.128))

    def test_price_ceiling_bands(self):
        # (target/price)^(1/3) - 1 + yield, price 100, yield 0
        for target, want in ((125.0, "FAIL"), (126.0, "GREY"), (140.4, "PASS"), (140.0, "GREY")):
            self.assertEqual(V(target, price=100.0, dividend_yield=0.0, eps_base_3y=130.0)["verdict"], want, target)

    def test_exactly_8_is_grey_and_12_rounded_is_pass(self):
        r = V(100 * 1.08 ** 3, price=100.0, dividend_yield=0.0)
        self.assertEqual((r["computed"]["base_return"], r["verdict"]), (0.08, "GREY"))
        r = V(100 * 1.1196 ** 3, price=100.0, dividend_yield=0.0, eps_base_3y=130.0)    # 11.96% prints as 12.0%
        self.assertEqual((r["computed"]["base_return"], r["computed"]["ceiling"]), (0.12, "PASS"))

    def test_flat_multiple_caps_pass_only(self):
        r = V(eps_base_3y=100.0)            # flat ~7.1%
        self.assertEqual(r["verdict"], "GREY")
        self.assertTrue(any("flat-multiple" in x for x in r["computed"]["reasons"]))
        # never turns a FAIL into anything else, never lifts a GREY
        self.assertEqual(V(800, eps_base_3y=200.0)["verdict"], "FAIL")

    def test_special_dividends_are_the_agents_job_but_yield_counts(self):
        self.assertEqual(V(1219, dividend_yield=0.0)["computed"]["base_return"], 0.181)

    def test_missing_price_facts_give_grey_never_fail_or_pass(self):
        r = V(price=None, price_note="recently listed")
        self.assertEqual(r["verdict"], "GREY")
        self.assertIn("recently listed", r["computed"]["reasons"][0])
        self.assertEqual(V(None)["verdict"], "GREY")
        self.assertEqual(V(eps_reported=-5.0)["verdict"], "GREY")     # loss-making: flat test n/a caps PASS

    def test_encumbrance_rulings(self):
        def enc(pct, secures):
            return V(encumbrance={"pct_promoter": pct, "secures": secures, "detail": "x"})
        self.assertEqual(enc(40.31, "promoter_borrowing")["verdict"], "FAIL")     # Affle, Sagility
        self.assertEqual(enc(40.31, "company_funding")["verdict"], "GREY")        # Aadhar NHB NDU
        self.assertEqual(enc(54.0, "no_loan")["veto"]["status"], "contested")     # lock-in / retention
        self.assertEqual(enc(25.0, "promoter_borrowing")["veto"], None)           # line is >25%

    def test_receivables_ruling(self):
        def rec(ocf, grows=True):
            return V(receivables={"outgrow_revenue": grows, "ocf_pat_5y": ocf, "detail": "x"})
        self.assertEqual(rec(1.10)["verdict"], "GREY")    # Elecon
        self.assertEqual(rec(0.81)["verdict"], "FAIL")    # AIAENG, Caplin
        self.assertEqual(rec(None)["verdict"], "GREY")    # unknown never fires
        self.assertEqual(rec(0.5, grows=False)["veto"], None)

    def test_auditor_ruling(self):
        def aud(finding):
            return V(auditor={"finding": finding, "detail": "x"})["verdict"]
        self.assertEqual([aud(x) for x in ("clean", "quarterly_only", "annual_qualified", "resignation")],
                         ["PASS", "GREY", "FAIL", "FAIL"])

    def test_other_vetoes_and_fired_beats_contested(self):
        other = [{"rule": "Related-party loans", "detail": "x", "status": "contested"}]
        self.assertEqual(V(other_vetoes=other)["verdict"], "GREY")
        r = V(other_vetoes=other, auditor={"finding": "annual_qualified", "detail": "x"})
        self.assertEqual((r["verdict"], r["veto"]["status"]), ("FAIL", "fired"))

    def test_downgrade_lowers_never_raises(self):
        self.assertEqual(V(downgrade={"to": "GREY", "reason": "weak moat"})["verdict"], "GREY")
        self.assertEqual(V(800, downgrade={"to": "GREY", "reason": "x"})["verdict"], "FAIL")

    def test_stars_have_no_effect(self):
        d = copy.deepcopy(C.EXAMPLE)
        d["stars"] = dict.fromkeys(C.STAR_KEYS, 1)
        self.assertEqual(C.apply_verdict(d)["verdict"], "PASS")


class TestSchema2(Base):
    def setUp(self):
        super().setUp()
        self.v2 = copy.deepcopy(C.EXAMPLE)
        self.v2.update(symbol="XYZ", report="reports/X/X-checklist-20261220.md")

    def test_example_shape_is_valid(self):
        self.assertEqual(self.check(self.v2), [])

    def test_hand_set_verdict_rejected(self):
        d = dict(self.v2, verdict="GREY")
        self.assertTrue(any("verdict does not match the facts" in p for p in self.check(d)))

    def test_stale_computed_rejected_after_facts_change(self):
        d = copy.deepcopy(self.v2)
        d["facts"]["price"] = 1100.0
        self.assertTrue(any("does not match the facts" in p for p in self.check(d)))
        self.assertEqual(self.check(C.apply_verdict(d)), [])

    def test_facts_shape_checked(self):
        d = copy.deepcopy(self.v2)
        d["facts"]["dividend_yield"] = 2.0
        d["facts"]["encumbrance"] = {"pct_promoter": 40, "secures": "sponsor", "detail": ""}
        probs = self.check(d)
        self.assertTrue(any("dividend_yield must be a fraction" in p for p in probs))
        self.assertTrue(any("facts.encumbrance" in p for p in probs))

    def test_null_price_fact_needs_a_note(self):
        d = copy.deepcopy(self.v2)
        d["facts"]["eps_base_3y"] = None
        self.assertTrue(any("price_note must say why" in p for p in self.check(C.apply_verdict(d))))
        d["facts"]["price_note"] = "trough earnings"
        self.assertEqual(self.check(C.apply_verdict(d)), [])

    def test_missing_facts_and_bad_schema(self):
        d = dict(self.v2)
        del d["facts"]
        self.assertTrue(any("missing fields: facts" in p for p in self.check(d)))
        self.assertTrue(self.check(dict(self.v2, schema=3))[0].startswith("schema must be 2"))

    def test_legacy_result_may_not_carry_facts_without_schema(self):
        self.assertTrue(any("unknown fields" in p for p in self.check(dict(self.good, facts={}))))

    def test_audit_outcome_derived_from_verdict_change(self):
        d = copy.deepcopy(self.v2)
        self.assertEqual(C.audit(d, "filings", "2026-12-22")["audit"]["outcome"], "confirmed")
        d["facts"]["encumbrance"] = {"pct_promoter": 30.0, "secures": "promoter_borrowing", "detail": "x"}
        a = C.audit(d, "filings", "2026-12-22")
        self.assertEqual((a["verdict"], a["audit"]["outcome"]), ("FAIL", "downgraded"))
        self.assertEqual(self.check(a), [])

    def test_cli_verdict_write(self):
        f = self.repo / "XYZ.json"
        f.write_text(json.dumps(dict(self.v2, verdict=None, veto=None, computed=None)))
        self.assertEqual(C.main(["verdict", str(f), "--write"]), 0)
        self.assertEqual(C.validate(json.loads(f.read_text()), filename=f.name, repo=self.repo), [])


if __name__ == "__main__":
    unittest.main()
