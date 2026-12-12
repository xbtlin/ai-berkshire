"""Regression checks for the narrow one-operation arithmetic sensor."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from checks_l1 import check_r_d01_explicit_math


class TestEquationChecks(unittest.TestCase):
    def test_independent_round_trip_and_wrong_sign_or_magnitude(self):
        for lhs, correct, wrong in (
            ("43.2 亿股 × 38.0 港元", "1,641.6 亿港元", "164.16 亿港元"),
            ("−1.8 亿美元 ÷ 4 千万股", "-4.5 美元/股", "4.5 美元/股"),
            ("18.2 亿元 − 29.5 亿元", "-11.3 亿元", "11.3 亿元"),
            ("-2 亿元 + 5 亿元", "3 亿元", "7 亿元"),
            ("0.85 万亿 * 6％", "510 亿", "51 亿"),
            ("1,937 亿 / 2,159 亿", "89.72%", "897.2%"),
            ("35.5% - 28.5%", "700 基点", "70 基点"),
            ("33 + 67", "100 亿元", "160 亿元"),
            ("50 - 90", "-40 亿元", "40 亿元"),
            ("亏损 −1.25 亿美元 × 2", "-2.5 亿美元", "2.5 亿美元"),
            ("市盈率 = 150 / 3", "50x", "5x"),
            ("7,000 元 + 5,000 元", "1.2 万元", "12 万元"),
            ("30,000 股 - 8,000 股", "2.2 万股", "22 万股"),
            ("18,000 美元 + 2,000 美元", "2 万美元", "20,000 万美元"),
            ("18.5% - 12.5%", "6 个百分点", "60 个百分点"),
            ("24 万吨 × 5,000 元/吨", "12 亿元", "120 亿元"),
            ("4 千美元/台 × 3 万台", "1.2 亿美元", "12 亿美元"),
            ("1.6 亿元 ÷ 80 家", "200 万元/家", "20 万元/家"),
            ("1.2 亿元 ÷ 5 万平方米", "2,400 元/平方米", "240 元/平方米"),
            ("2.5 亿元 × 40 个基点", "100 万元", "10 万元"),
            ("4 万台 + 2 千台", "4.2 万台", "6 万台"),
            ("80 家 - 35 家", "45 家", "60 家"),
            ("12 家 × 6", "72 家", "60 家"),
            ("4 次 × 3 万件", "12 万件", "1.2 万件"),
            ("100 × 0", "0", "100"),
        ):
            with self.subTest(lhs=lhs):
                self.assertEqual(check_r_d01_explicit_math(f"{lhs} = {correct}")["status"], "PASS")
                self.assertEqual(check_r_d01_explicit_math(f"{lhs} = {wrong}")["status"], "FAIL")

    def test_leading_unicode_minus_is_not_a_markdown_bullet(self):
        for prefix in ("− ", "－ ", "- − ", "* － ", "+ − "):
            with self.subTest(prefix=prefix):
                lhs = f"{prefix}1.25 亿元 × 8 = "
                self.assertEqual(check_r_d01_explicit_math(lhs + "−10 亿元")["status"], "PASS")
                self.assertEqual(check_r_d01_explicit_math(lhs + "10 亿元")["status"], "FAIL")
        for bullet in ("-", "*", "+"):
            with self.subTest(bullet=bullet):
                lhs = f"{bullet} 1.25 亿元 × 8 = "
                self.assertEqual(check_r_d01_explicit_math(lhs + "10 亿元")["status"], "PASS")
                self.assertEqual(check_r_d01_explicit_math(lhs + "−10 亿元")["status"], "FAIL")

    def test_avoid_fragments_and_implicit_units(self):
        for expr in (
            "市值（亿元）= 180 × 2.00 = 360 亿元",
            "US$ 2 × 10 亿股 ≈ 156 亿港元",
            "1.2 × 50 亿美元 = 468 亿港元",
            "1 ÷ 4 ≈ 0.3",
            "1 / 1,000 ≈ 0.00",
            "1e6 × 4 = 4,000,000",
            "1 × 0.25 + 20 × 0.75 = 15.25",
            "100 ÷ 8 = 2.5 × 5",
            "3 x 4 x 5 = 60",
            "5 × 3 = 3² + 6",
            "4 × 500 = 20 百元",
            "FY25/26 = 16%",
            "200 + 300 = 0.5 千",
            "$240 + $360 = $600 亿",
            "净利 = 350.00 ÷ 35 ≈ 10 亿元",
            "A 20% × 25 + 中性 80% × 10 = 13元",
            "单位：百万美元\n16,500 - 4,450 = 120.5 亿美元",
            "摘录（千美元）\n-1,000 ÷ 200,000 = -5 美元",
            "每个百分点 20 亿元\n5% × 20 亿元 = 100 亿元",
            "2 万台 × 800 元/件 = 16 万元",
            "15 亿元 ÷ 250 家 = 60 万元/人",
            "32 万吨 × 30 美元/吨 = 7,480 万港元",
            "40 吨 × 30 元/千克 = 120 万元",
            "2 吨 + 300 千克 = 2.3 吨",
            "错误样例 `1 × 10 = 100`。",
        ):
            with self.subTest(expr=expr):
                self.assertEqual(check_r_d01_explicit_math(expr)["status"], "PASS")

    def test_only_exclude_the_corrected_or_fx_equation(self):
        for line, offending in (
            ("利润率（9 × 0.05 = 45%），收入（17 × 8 = 13.6）。", "17 × 8"),
            ("(2 × 8 = 160)；(4 × 5 = 20)", "2 × 8"),
            ("原误写 7 × 8 = 560，现已更正为 56，另有 8 × 4 = 320。", "8 × 4"),
            ("9 × 4 = 360，已修正为 3.6。", "9 × 4"),
            ("按汇率换算 2 × 5 = 80。另有 18.2 亿美元 - 4.2 亿美元 = 140 亿美元。", "18.2 亿美元"),
            ("利润率 20% - 5% = 1.5 个百分点；海外收入按各期汇率折合。", "20% - 5%"),
        ):
            with self.subTest(line=line):
                findings = check_r_d01_explicit_math(line)["findings"]
                self.assertEqual(len(findings), 1, findings)
                self.assertIn(offending, findings[0]["quote"])

    def test_withdrawal_requires_a_verified_replacement_for_the_same_calculation(self):
        old = "18 亿元 / 3 亿股 = 60 元/股"
        new = "18 亿元 ÷ 3 亿股 = 6 元/股"
        for line, status in (
            (f"已撤回原稿“{old}”，现采用 {new}。", "PASS"),
            (f"“{old}”已作废，终稿改为 {new}。", "PASS"),
            (f"“{old}”标有错误，附表采用 {new}。", "FAIL"),
            (f"未撤回“{old}”，附表采用 {new}。", "FAIL"),
            (f"旧表已撤回。正文“{old}”，附表采用 {new}。", "FAIL"),
            (f"“{old}”已作废，改为 18 亿元 / 3 亿股 = 12 元/股。", "FAIL"),
            (f"“{old}”已作废，附表改为 30 亿元 / 3 亿股 = 10 元/股。", "FAIL"),
            (f"“{old}”已作废，改为 {new}；但 42 / 6 = 70。", "FAIL"),
        ):
            with self.subTest(line=line):
                self.assertEqual(check_r_d01_explicit_math(line)["status"], status)

    def test_quoted_equations_require_explicit_rejection_or_a_valid_correction(self):
        old = "16 亿元 - 4 亿元 = 120 亿元"
        for line, status in (
            (f"初稿“{old}”。已更正为 12 亿元。", "PASS"),
            (f"初稿“{old}”。已更正为 1.2 亿元。", "FAIL"),
            (f"旧版“{old}”。该行已撤回，终稿为 16 亿元 - 4 亿元 = 12 亿元。", "PASS"),
            (f"引述“{old}。”原式有误，已剔除原估算。", "PASS"),
            (f"原文“{old}”。本报告不再采用该结果。", "PASS"),
            (f"历史公告“{old}”。本期沿用。", "FAIL"),
            (f"历史公告“{old}”。该行未撤回。", "FAIL"),
            (f"初稿“{old}”已作废，仍用于估值。", "FAIL"),
            (f"调整后 {old}，已剔除处置损益。", "FAIL"),
            (f"未采纳“{old}”。实际净额为 9 亿元 - 4 亿元 = 50 亿元。", "FAIL"),
        ):
            with self.subTest(line=line):
                self.assertEqual(check_r_d01_explicit_math(line)["status"], status)

    def test_explanation_has_line_and_offending_formula(self):
        result = check_r_d01_explicit_math("# 汇总\n\n* 市值 650 × 2亿股 = 130亿元。")
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["findings"][0]["line"], 3)
        self.assertIn("650 × 2亿股 = 130亿元", result["findings"][0]["quote"])
