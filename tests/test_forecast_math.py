"""十年利润回放的手算样例。独立于真实公司和结局数据。"""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import forecast as f


def company(multiplier=1):
    return dict(ticker="SYN", sector="制造", split="dev", currency="CNY",
                revenue_2013=160 * multiplier, profit_2013=-8 * multiplier,
                revenue=200 * multiplier, profit=16 * multiplier,
                drivers=["新产品销量在本期增长", "增设生产线使折旧上升"])


def answer(lo=-6, mid=0, hi=6, probability=0.25):
    def scenario(value):
        return dict(sales_cagr_pct=0, net_margin_pct=value, profit=value)
    return dict(p10=scenario(lo), p50=scenario(mid), p90=scenario(hi), loss_probability=probability,
                facts=dict(revenue_growth_pct=25, prior_margin_pct=-5, margin_change_bp=1300, profit_change=12),
                evidence=dict(D1="新产品销量在本期增长", D2="增设生产线使折旧上升"),
                thesis="销量上升[D1]，但产线扩张带来折旧压力[D2]。假定竞争者跟进降价，销量增长只够抵消价格下滑，"
                       "十年后营收持平，折旧使净利率降到零。如果连续两年产能利用率超过九成且售价稳定，"
                       "则上调收入预测和净利率，因为每件产品分摊的折旧下降。")


class TestForecastMath(unittest.TestCase):
    def setUp(self):
        self.p = f.packet(company())

    def test_turnaround_and_baselines(self):
        self.assertEqual(f.workpaper(self.p), answer()["facts"])
        # 归一后上期亏 4、本期赚 8，区间半宽为 6。增长基线用 8 × 1.05^10。
        for name, center in (("flat", 8), ("growth5", 13.031157014219532)):
            base = f.naive(self.p, name)
            for key, expected in zip(("p10", "p50", "p90"), (center - 6, center, center + 6)):
                self.assertAlmostEqual(base[key]["profit"], expected)
            self.assertEqual(base["loss_probability"], 0.05)
            self.assertEqual(f.validate_answer(self.p, base, mechanical=True), ({"facts": 20, "evidence": 10}, []))
            with self.assertRaises(ValueError):
                f.validate_answer(self.p, base)
            with self.assertRaises(ValueError):
                f.score(company(), 0, base, mechanical=True, ballot={})

    def test_scale_floor_for_small_losses_without_judging(self):
        row = dict(company(), profit_2013=0, profit=-2)
        base = f.naive(f.packet(row), "flat")
        result = f.score(row, 0, base, mechanical=True)
        self.assertEqual(result["predicted_millions"], [-12, -2, 8])
        self.assertEqual(result["loss_probability"], 0.70)
        self.assertIsNone(result["total"])
        self.assertTrue({"depth", "logic"}.isdisjoint(result["points"]))

    def test_interval_width_and_misses(self):
        for y, expected in ((-12, 72), (-6, 12), (0, 12), (6, 12), (12, 72)):
            self.assertEqual(f.interval_score(-6, 6, y), expected)
        tight = f.score(company(), 0, answer())
        wide = f.score(company(), 0, answer(-600, 0, 600))
        self.assertEqual(tight["loss_event"], 0)
        self.assertGreater(tight["points"]["interval"], wide["points"]["interval"])
        self.assertAlmostEqual(wide["scaled_wis"], 100 * tight["scaled_wis"])

    def test_scores_at_lower_endpoint_and_above_upper_endpoint(self):
        loss = f.score(company(), -12, answer())
        # 归一利润 -6、0、6 映射为 1/4、1/2、3/4。实际值恰等于下界。
        self.assertEqual(loss["points"], dict(facts=20, evidence=10, point=22.5, interval=9.5, loss=2.1875))
        self.assertEqual((loss["forecast45"], loss["vr"]), (34.1875, 64.1875))
        self.assertEqual(loss["predicted_millions"], [-12, 0, 12])
        self.assertEqual((loss["signed_error_millions"], loss["scaled_abs_error"]), (12, 1))
        self.assertTrue(loss["interval_hit"])
        self.assertEqual(loss["brier"], 9 / 16)
        self.assertAlmostEqual(loss["scaled_wis"], 7 / 15)
        gain = f.score(company(), 24, answer())
        self.assertFalse(gain["interval_hit"])
        self.assertEqual(gain["brier"], 1 / 16)
        self.assertAlmostEqual(gain["scaled_wis"], 22 / 15)
        report = f.summary([loss, gain])
        self.assertEqual((report["n"], report["hits"], report["brier"]), (2, 1, 5 / 16))
        self.assertAlmostEqual(report["scaled_wis"], 29 / 30)
        self.assertIsNone(loss["total"])
        self.assertIsNone(report["total"])
        with self.assertRaises(ValueError):
            f.summary([loss, dict(gain, total=80)])

    def test_change_of_units(self):
        original, scaled = (f.score(company(k), 24 * k, answer()) for k in (1, 1000))
        for key in ("points", "scaled_wis", "scaled_width", "scaled_abs_error", "brier"):
            self.assertEqual(original[key], scaled[key])
        self.assertEqual(scaled["absolute_error_millions"], 24000)

    def test_penalize_unverified_claims_separately(self):
        a = answer()
        a["facts"]["prior_margin_pct"] = 5
        a["p10"]["sales_cagr_pct"] = 5
        a["evidence"]["D1"] = "客户已经签订多年合同"
        a["thesis"] = a["thesis"].replace("[D2]", "")
        points, errors = f.validate_answer(self.p, a)
        self.assertEqual(points, dict(facts=14.5, evidence=0))
        self.assertCountEqual(errors, ["prior_margin_pct", "p10", "D1", "D2"])

    def test_reject_crossed_quantiles_and_impossible_probabilities(self):
        for a in (answer(mid=7), answer(probability=0.09), answer(probability=0.51),
                  answer(1, 2, 3, -0.01), answer(-3, -2, -1, 1.01), answer(-3, -2, -1, 0.89)):
            with self.subTest(a=a), self.assertRaises(ValueError):
                f.validate_answer(self.p, a)

    def test_malformed_fields(self):
        for section, key, value in (("p50", "profit", False), ("p10", "profit", -1e13),
                                    ("p90", "net_margin_pct", 10001), ("p50", "sales_cagr_pct", -101),
                                    ("facts", "profit_change", float("nan")), ("p10", "profit", None),
                                    ("evidence", "D2", None), ("", "facts", None),
                                    ("", "loss_probability", float("nan")), ("", "extra", 1)):
            a = answer()
            fields = a[section] if section else a
            if value is None:
                del fields[key]
            else:
                fields[key] = value
            with self.subTest(section=section, key=key, value=value), self.assertRaises(ValueError):
                f.validate_answer(self.p, a)
