"""Exercise the SEC verifier without downloading archives."""
import csv
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from long_horizon.panel import build


class SecBuildTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.panel = Path(temp.name)
        self.output = self.panel / "full.csv"
        (self.panel / "firms.csv").write_text("firm\nH01\n100\n", encoding="utf-8")
        self.selected = [dict(cik="100", year=str(y), profit=1, status="matched", target_profit=0)
                         for y in build.BASE_YEARS]
        self.controls = [dict(cik=cik, year=y, status=s, profit=a, target_profit=b)
                         for (cik, y), (s, a, b) in build.ATTRITION.items()]
        self.save("full.csv", self.selected + self.controls)
        self.save("sec_inputs.csv", self.selected)
        self.save("sec_outcomes.csv", self.selected)

    def save(self, name, rows):
        fields = build.FIELDS
        if name == "sec_inputs.csv":
            fields = [k for k in fields if k != "status" and not k.startswith("target_")]
        elif name == "sec_outcomes.csv":
            fields = ["cik", "year", "target_adsh", "target_filed", "target_profit"]
        with (self.panel / name).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)

    def test_reordered_rows_and_explicit_zero(self):
        self.save("sec_outcomes.csv", self.selected[::-1])
        self.assertEqual(build.verify(self.output, self.panel), (1, 3, 6))

    def test_exact_membership_and_values_on_both_sides(self):
        for name, field in (("sec_inputs.csv", "profit"), ("sec_outcomes.csv", "target_profit")):
            for altered in ([], [self.selected[0], self.selected[0]],
                            [dict(self.selected[0], **{field: "2"})],
                            [self.selected[0], dict(self.selected[0], year="2011")]):
                with self.subTest(file=name, altered=altered):
                    self.save(name, altered + self.selected[1:])
                    with self.assertRaisesRegex(ValueError, name):
                        build.verify(self.output, self.panel)
            self.save(name, self.selected)

    def test_controls_reject_relabeling_and_imputation(self):
        for change in ({"target_profit": 0}, {"status": "missing_profit"}, {"profit": 0}):
            self.save("full.csv", self.selected + [dict(self.controls[0], **change)] + self.controls[1:])
            with self.assertRaisesRegex(ValueError, "attrition.md"):
                build.verify(self.output, self.panel)


if __name__ == "__main__":
    unittest.main()
