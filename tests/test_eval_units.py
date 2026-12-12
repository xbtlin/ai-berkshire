"""Unit conversion regression: 7³ representations × 4 equations × 2 outcomes."""
from decimal import Decimal
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from checks_l1 import check_r_d01_explicit_math


class TestUnits(unittest.TestCase):
    def test_scale_changes_preserve_results_and_expose_tenfold_errors(self):
        scales = {"": 0, "千": 3, "万": 4, "百万": 6, "千万": 7, "亿": 8, "万亿": 12}
        equations = [("+", "元", "元", 7000), ("-", "元", "元", -3000),
                     ("×", "股", "元", 10_000_000), ("÷", "股", "元/股", Decimal("0.4"))]

        def amount(value, scale, unit, factor=1):
            return f"{Decimal(value) / 10 ** scales[scale] * factor:f}{scale}{unit}"

        for op, unit, result_unit, expected in equations:
            for a, b, c in product(scales, repeat=3):
                lhs = f"{amount(2000, a, '元')} {op} {amount(5000, b, unit)}"
                for factor, status in ((1, "PASS"), (10, "FAIL")):
                    text = f"{lhs} = {amount(expected, c, result_unit, factor)}"
                    self.assertEqual(check_r_d01_explicit_math(text)["status"], status, text)
