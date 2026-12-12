"""Frozen reference data, paired safeguards and pilot diagnostics."""
import copy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import forecast as f


def fixture():
    return f.read(f.DATA / "pilot_answers.json"), f.read(f.DATA / "pilot_ballots.json")


def settings(label):
    return {"type": "generated", "method_sha256": f.digest(label),
            "runner": {"backend": "codex", "model": "gpt-example", "timeout": 180},
            "judge": {"backend": "anthropic", "model": "claude-example", "timeout": 180}}


class TestForecastRecords(unittest.TestCase):
    def test_frozen_replay(self):
        result = f.pilot()
        g = result["groups"]["all"]
        self.assertAlmostEqual(g["forecast45"], 39.009117, places=5)
        self.assertEqual(sum(f.WEIGHTS.values()), 100)
        self.assertEqual((g["n"], g["hits"], g["within_factor_two"], g["sign_errors"]), (12, 8, 6, 2))
        self.assertEqual(g["defective"], 0)
        self.assertEqual((result["repeat"]["equal_items"], result["repeat"]["item_n"]), (29, 30))
        self.assertEqual(sum(v["n"] for v in g["loss_bins"].values()), 12)
        self.assertEqual(result["groups"]["validation"]["hits"], 3)
        self.assertFalse(result["automatic_promotion"])
        self.assertAlmostEqual(result["against"]["growth5"]["all"]["forecast45_delta"], 5.005615, places=5)
        self.assertEqual(result["scores"]["H06"]["actual_millions"], -18756)

    def test_shifted_dates_mismatched_issuer_and_contamination(self):
        original = f.read
        for filename, changed in [
            ("inputs", {"published": "2016-01-01"}),
            ("inputs", {"period_end": "2015-01-01"}),
            ("inputs", {"drivers": ["2024年实际结果已公开", "无其他公开证据可以核对"]}),
            ("outcomes", {"ticker": "OTHER"}),
            ("outcomes", {"period_end": "2023-12-31"}),
            ("outcomes", {"published": "2024-01-01"}),
        ]:
            def contaminated(path):
                contents = original(path)
                if path.stem == filename:
                    contents["H01"].update(changed)
                return contents

            with self.subTest(changed=changed), patch.object(f, "read", side_effect=contaminated):
                with self.assertRaises(ValueError):
                    f.baseline("flat")

    def test_input_checks_precede_judging(self):
        answers, ballots = fixture()
        with self.assertRaises(ValueError):
            f.loads('{"H02": 0, "H02": 1}')
        for term in ("msft", "2024Q4", "https://example.org"):
            altered = copy.deepcopy(answers)
            altered["H01"]["thesis"] += term
            with self.assertRaises(ValueError):
                f.evaluate("all", altered, method=settings("A"), ballots=ballots)
        answers["H01"]["evidence"]["D1"] = "这里替换成了编造的引文"
        with self.assertRaises(ValueError):
            f.evaluate("all", answers, method=settings("A"), ballots=ballots)

    def test_only_matching_model_protocol_can_enter_review(self):
        candidate, votes = fixture()
        # Deliberately poor synthetic forecasts exercise the positive control.
        old = copy.deepcopy(candidate)
        for article in old.values():
            for key, value in zip(f.LEVELS, (-220, -200, -180)):
                article[key] = dict(sales_cagr_pct=0, net_margin_pct=value, profit=value)
            article["loss_probability"] = 1
        a = f.evaluate("all", old, method=settings("A"), ballots=votes)
        b = f.evaluate("all", candidate, method=settings("B"), ballots=votes)
        self.assertEqual(f.compare(a, b)["decision"], "REVIEW")
        self.assertEqual(f.compare(b, a)["decision"], "HOLD")
        changed = settings("B")
        changed["judge"]["model"] += "-other"
        c = f.evaluate("all", candidate, method=changed, ballots=votes)
        comp = f.compare(a, c)
        self.assertNotIn("total_delta", comp["groups"]["validation"])
        self.assertEqual(comp["decision"], "HOLD")

    def test_aggregate_improvement_does_not_hide_bad_inputs(self):
        a, votes = fixture()
        run_a = f.evaluate("all", a, method=settings("A"), ballots=votes)
        self.assertEqual(f.compare(run_a, run_a)["decision"], "HOLD")
        broken = copy.deepcopy(a)
        broken["H03"]["facts"]["profit_change"] = 500
        run_b = f.evaluate("all", broken, method=settings("B"), ballots=votes)
        self.assertEqual(f.compare(run_a, run_b)["decision"], "BLOCK")
        forged = settings("B")
        forged["judge"] = forged["runner"]
        with self.assertRaises(ValueError):
            f.evaluate("all", a, method=forged, ballots=votes)
        with self.assertRaises(ValueError):
            f.evaluate("all", a, method={"type": "generated", "method_sha256": "a"*64}, ballots=votes)
        with self.assertRaises(ValueError):
            f.compare(run_a, f.baseline("flat", "dev"))
        for key in ("vr", "total", "forecast45"):
            tampered = copy.deepcopy(run_a)
            tampered["scores"]["H01"][key] += 1
            with self.assertRaises(ValueError):
                f.replay(tampered)


if __name__ == "__main__":
    unittest.main()
