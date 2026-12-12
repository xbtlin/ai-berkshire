"""Synthetic checks for company weighting, side-by-side losses and validation gates."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import forecast_metrics as metrics


def point(value):
    return dict(p10=value, p50=value, p90=value, p_loss=0.95 if value < 0 else 0.05)


def row(cik, year=2012, **kwargs):
    result = dict(cik=str(cik), year=year, split="validation", prev=5, base=5, actual=10,
                  baseline=point(20), candidate=point(10))
    return dict(result, **kwargs)


def panel(n=30):
    return [row("dev", split="dev")] + [
        row(i, year=2012 + i % 2, base=-5 if i % 3 == 0 else 5) for i in range(1, n + 1)
    ]


class TestForecastMetrics(unittest.TestCase):
    def test_non_saturating_loss_and_interval(self):
        pred = dict(p10=-6, p50=0, p90=6, p_loss=0.25)
        result = metrics.score(-4, 8, -6, pred)
        self.assertEqual(result["scaled_abs_error"], 1)
        self.assertAlmostEqual(result["scaled_wis"], 7 / 15)
        self.assertEqual(result["brier"], 9 / 16)
        self.assertEqual(result["coverage"], 1)
        self.assertEqual(result["scaled_width"], 2)
        self.assertEqual(metrics.score(-4, 8, 12, pred)["scaled_wis"], 22 / 15)
        self.assertEqual(metrics.score(0, 0, 1100, point(100))["scaled_abs_error"], 200)

    def test_negative_zero_and_factor_boundaries(self):
        for actual, predicted, within, wrong in (
                (-4, -8, 1, 0), (-4, -2, 1, 0), (-4, -1.99, 0, 0),
                (-4, 4, 0, 1), (0, 0, 1, 0), (0, -1, 0, 1), (10, 0, 0, 1)):
            with self.subTest(actual=actual, predicted=predicted):
                result = metrics.score(0, 0, actual, point(predicted))
                self.assertEqual(result["factor_two_rate"], within)
                self.assertEqual(result["sign_error_rate"], wrong)

    def test_reject_invalid_answers_and_pairings(self):
        for pred in (dict(point(1), p50=2), dict(point(1), p_loss=0.2), dict(point(-1), p_loss=0.8),
                     dict(point(-1), p_loss=1.01), dict(point(1), p_loss=-0.1), dict(point(1), other=0),
                     dict(point(1), p10=False), dict(point(1), p90=float("nan")), {}, None):
            with self.subTest(pred=pred), self.assertRaises(ValueError):
                metrics.validate_prediction(pred)
        for rows in ([], [{}], [row("01"), row(1)], [row(2), row(2, 2013, split="dev")],
                     [row(1, actual=float("inf"))], [row(1, base=True)], [row(1, split="test")],
                     [row(1, candidate=None)], [row(1, baseline={})], [row(" ")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                metrics.compare(rows)

    def test_equal_company_weights_and_paired_cluster_interval(self):
        one = [row(1), row(2, base=-5, baseline=point(10), candidate=point(15))]
        three = one + [row(1, 2014), row(1, 2013)]
        report = metrics.compare(three)
        self.assertEqual(report, metrics.compare(three[::-1]))
        v = report["groups"]["validation"]
        self.assertEqual((v["firms"], v["n"]), (2, 4))
        self.assertEqual(v["baseline"]["scaled_abs_error"], 1)
        self.assertEqual(v["delta"]["scaled_abs_error"], -0.5)
        self.assertEqual(v["delta_without_best_firm"], 1)
        self.assertEqual(v["ci95"], [-2, 1])
        self.assertEqual(v["ci95"], metrics.compare(one)["groups"]["validation"]["ci95"])
        self.assertEqual(v["by_year"]["2014"]["firms"], 1)
        self.assertEqual(v["by_base"]["loss"]["delta"]["scaled_abs_error"], 1)
        self.assertEqual([p["cik"] for p in report["worst_regressions"]], ["2"])

    def test_strong_improvement_only_sends_to_review(self):
        result = metrics.compare(panel())
        self.assertEqual(result["decision"], "REVIEW")
        self.assertFalse(result["automatic_promotion"])
        self.assertEqual(result["groups"]["validation"]["ci95"], [-2, -2])
        self.assertEqual(result["worst_regressions"], [])
        for rows in (panel(25), panel()[:1], panel()[1:], [dict(r, year=2014) for r in panel()],
                     [dict(r, base=5) for r in panel()], [dict(r, candidate=point(20)) for r in panel()]):
            self.assertEqual(metrics.compare(rows)["decision"], "HOLD")
        self.assertEqual(metrics.compare(panel(), rounds=40)["decision"], "HOLD")

    def test_seven_turns_to_loss_missed_in_both_arms(self):
        uncertain = dict(p10=-2, p50=0, p90=2, p_loss=0.5)
        rows = [row(i, base=i, actual=-1, candidate=uncertain,
                    split="dev" if i < 3 else "validation") for i in range(7)]
        rows += [row(7, actual=0), row(8, base=-1, actual=0), row(9, base=-1, actual=-1)]
        groups = metrics.compare(rows)["groups"]
        for name, count in (("all", 7), ("dev", 3), ("validation", 4)):
            g = groups[name]
            for subset in (g, g["by_year"]["2012"], g["by_base"]["nonloss"]):
                bucket = subset["transitions"]["profit_to_loss"]
                self.assertEqual((bucket["n"], bucket["firms"]), (count, count))
                self.assertEqual(bucket["baseline"]["predicted_losses"], 0)
                self.assertEqual(bucket["candidate"], {"predicted_losses": 0, "mean_p_loss": 0.5})
                self.assertNotIn("transitions", bucket)
        for key in ("loss_to_nonloss", "profit_to_nonloss", "loss_to_loss"):
            self.assertEqual(groups["all"]["transitions"][key]["n"], 1)
            self.assertIsNone(groups["dev"]["transitions"][key]["baseline"]["mean_p_loss"])

    def test_transition_diagnostics_count_windows_without_reweighting(self):
        rows = [row(1, year, actual=-1, candidate=point(-2)) for year in (2012, 2013)]
        rows.append(row(2, actual=-1, baseline=point(-3)))
        bucket = metrics.compare(rows)["groups"]["all"]["transitions"]["profit_to_loss"]
        self.assertEqual((bucket["n"], bucket["firms"]), (3, 2))
        self.assertEqual(bucket["baseline"]["predicted_losses"], 1)
        self.assertEqual(bucket["candidate"]["predicted_losses"], 2)
        self.assertAlmostEqual(bucket["candidate"]["mean_p_loss"], (0.95 + 0.95 + 0.05) / 3)

    def test_pooled_gains_cannot_hide_window_or_stratum_regressions(self):
        for condition, label in ((lambda r: r["year"] == 2012, "2012"), (lambda r: r["base"] < 0, "loss")):
            rows = [dict(r, candidate=point(20.01)) if condition(r) else r for r in panel()]
            result = metrics.compare(rows)
            self.assertLess(result["groups"]["validation"]["ci95"][1], 0)
            self.assertEqual(result["decision"], "HOLD")
            self.assertTrue(any(label in reason for reason in result["reasons"]))

    def test_interval_or_loss_probability_regression_vetoes_better_median(self):
        for pred, key in ((dict(point(10), p90=500), "scaled_wis"), (dict(point(10), p_loss=0.1), "brier"),
                          (point(4), "factor_two_rate"), (point(0), "sign_error_rate")):
            result = metrics.compare([dict(r, candidate=pred) for r in panel()])
            self.assertEqual(result["decision"], "HOLD")
            self.assertTrue(any(key in reason for reason in result["reasons"]))

    def test_single_winner_does_not_qualify(self):
        rows = panel()
        for r in rows[2:]:
            r["candidate"] = r["baseline"]
        report = metrics.compare(rows)
        self.assertEqual(report["decision"], "HOLD")
        self.assertEqual(report["groups"]["validation"]["delta_without_best_firm"], 0)
        self.assertEqual(report["groups"]["validation"]["ci95"][1], 0)
