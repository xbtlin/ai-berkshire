"""Offline regression for the 50-company sample and the pre-outcome boundary."""
from collections import Counter
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import forecast as f
import forecast_panel as panel
import run_eval


class TestPanel(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)

    def cli(self, *args, code=0):
        log = StringIO()
        with redirect_stdout(log), redirect_stderr(log):
            actual = run_eval.main(["forecast", *map(str, args)])
        self.assertEqual(code, actual, log.getvalue())

    def test_distribution_and_no_cross_split(self):
        primary = panel.inputs()
        full = panel.inputs("multi")
        self.assertEqual(len(primary), 50)
        self.assertEqual({k: v for k, v in full.items() if v["year"] == 2014}, primary)
        self.assertEqual(Counter(r["year"] for r in full.values()), {2012: 23, 2013: 23, 2014: 50})
        self.assertEqual(Counter(Counter(r["firm"] for r in full.values()).values()), {3: 23, 1: 27})
        self.assertEqual(len({r["region"] for r in primary.values()}), 11)
        self.assertEqual(len({r["currency"] for r in primary.values()}), 8)
        self.assertEqual(sum(r["profit"] < 0 for r in primary.values()), 13)
        for split in ("dev", "validation"):
            firms = [r for r in primary.values() if r["split"] == split]
            self.assertEqual(len(firms), 25)
            self.assertEqual(len({r["industry"] for r in firms}), 11)
            self.assertEqual({r["firm"] for r in firms},
                             {r["firm"] for r in full.values() if r["split"] == split})

    def test_units_and_horizon(self):
        inputs = panel.inputs("multi")
        labels = panel.outcomes(inputs)
        by_firm = {(r["firm"], r["year"]): (r, labels[k]) for k, r in inputs.items()}
        self.assertEqual(by_firm["I11", 2014][0]["revenue"], 501330)  # INR crore to millions
        self.assertEqual(by_firm["I05", 2014][1]["profit"], 7696.118)  # CNY thousands
        self.assertAlmostEqual(by_firm["I04", 2014][1]["profit"], -49478.42921196)
        self.assertEqual(by_firm["I13", 2014][1]["profit"], 22917 + 1062)
        self.assertEqual(by_firm["2488", 2012][0]["profit"], -1183)
        for (firm, year), (row, target) in by_firm.items():
            self.assertEqual(row["ticker"], target["ticker"])
            if firm.isdecimal():
                self.assertEqual(int(target["published"][:4]), year + 11)
                self.assertIn("/" + firm + "/", target["url"])
        with self.assertRaises(ValueError):
            panel._millions({"unit": 0, "profit": 1}, "profit")

    def test_export_never_opens_labels_or_stacks_overlapping_windows(self):
        out = self.tmp / "packet.json"
        self.cli("export", "--suite", "multi", "--output-json", out, code=2)
        self.assertFalse(out.exists())
        folder = self.tmp / "panel"
        folder.mkdir()
        for path in (f.DATA / "inputs.json", panel.ROOT / "sec_inputs.csv", panel.ROOT / "firms.csv",
                     panel.ROOT / "international_inputs.json", panel.ROOT / "freeze.json"):
            shutil.copy(path, folder if path.parent == panel.ROOT else self.tmp)
        with patch.object(f, "DATA", self.tmp), patch.object(panel, "ROOT", folder):
            self.cli("export", "--suite", "multi", "--window", "2013", "--numeric",
                     "--split", "all", "--output-json", out)
            self.assertEqual(len(f.read(out)["packets"]), 23)
            self.cli("export", "--suite", "panel50", "--split", "all", "--output-json", out)
            packets = f.read(out)["packets"]
            self.assertEqual(len(packets), 50)
            for qid, item in packets.items():
                self.assertRegex(qid, r"^Q[0-9a-f]{10}$")
                self.assertEqual(set(item), {"sector", "evidence", "t_revenue", "t_profit",
                                             "t_minus_1_revenue", "t_minus_1_profit"})
                self.assertNotRegex(json.dumps(item, ensure_ascii=False), r"https?://|CIK|20(1[2-4]|2[2-4])年|贵州茅台")
            (folder / "firms.csv").write_bytes((folder / "firms.csv").read_bytes().replace(b",CN,", b",US,"))
            with self.assertRaisesRegex(ValueError, "冻结版本"):
                panel.inputs()

    def test_label_and_submission_corruption(self):
        cases = panel.inputs()
        for path in ("sec_outcomes.csv", "international_outcomes.json"):
            with self.subTest(path=path):
                def read_bytes(p, original=Path.read_bytes):
                    return original(p) + (b" " if p.name == path else b"")
                with patch.object(Path, "read_bytes", read_bytes), self.assertRaisesRegex(ValueError, "冻结版本"):
                    panel.outcomes(cases)
        submit = self.tmp / "trial.json"
        with patch.object(panel, "outcomes", side_effect=AssertionError("premature label read")):
            for raw in ('{}', '{"Q1":0,"Q1":1}', '{"wrong":1}'):
                submit.write_text(raw)
                with self.assertRaises(ValueError):
                    panel.replay(path=submit)
            trial = f.read(panel.ROOT / "trial.json")
            trial[next(iter(trial))]["p_loss"] = True
            submit.write_text(json.dumps(trial))
            with self.assertRaises(ValueError):
                panel.replay(path=submit)

    def test_frozen_predictions_and_turnaround_misses(self):
        result = panel.replay("panel50")
        g = result["groups"]["all"]
        self.assertEqual((result["decision"], result["total"]), ("HOLD", None))
        self.assertAlmostEqual(g["baseline"]["scaled_abs_error"], 4.3696, places=4)
        self.assertAlmostEqual(g["candidate"]["scaled_abs_error"], 3.387, places=3)
        self.assertEqual(g["candidate"]["factor_two_rate"], 27 / 50)
        self.assertEqual(g["candidate"]["sign_error_rate"], 9 / 50)
        flip = g["transitions"]["profit_to_loss"]
        self.assertEqual((flip["n"], flip["candidate"]["predicted_losses"]), (7, 0))
        self.assertEqual(g["candidate"]["coverage"], 34 / 50)
        multi = panel.replay("multi")
        self.assertEqual(multi["groups"]["all"]["firms"], 50)
        self.assertAlmostEqual(multi["groups"]["all"]["candidate"]["scaled_abs_error"], 3.3649, places=4)
        self.assertEqual(multi["groups"]["validation"]["firms"], 25)
        self.assertEqual(len(multi["cases"]), 96)
        self.assertFalse(multi["automatic_promotion"])

    def test_user_submission_dev_split_and_actual_cli(self):
        trial = f.read(panel.ROOT / "trial.json")
        path = self.tmp / "submitted.json"
        path.write_text(json.dumps({q: trial[q] for q in f.cases("dev", "panel50")}))
        result = self.tmp / "out.json"
        self.cli("panel", "--suite", "panel50", "--split", "dev", "--predictions", path,
                 "--against", "flat", "--output-json", result)
        record = f.read(result)
        self.assertEqual((record["source"], record["against"]), ("import", "flat"))
        self.assertEqual(record["groups"]["dev"]["n"], 25)
        self.assertEqual(set(record["groups"]), {"dev"})
        self.assertEqual(record["decision"], "HOLD")

    def test_hybrid_workflow_separates_suites_and_checks_raw_error(self):
        a, b = (f.baseline(name, suite="multi") for name in ("flat", "growth5"))
        result = f.compare(a, b)
        self.assertEqual(result["decision"], "HOLD")
        self.assertIsNone(b["groups"]["all"]["total"])
        self.assertEqual(result["profit_errors"]["groups"]["all"]["firms"], 50)
        self.assertAlmostEqual(result["profit_errors"]["groups"]["all"]["candidate"]["scaled_abs_error"],
                               panel.replay()["groups"]["all"]["baseline"]["scaled_abs_error"])
        with self.assertRaises(ValueError):
            f.compare(a, f.baseline("flat", suite="panel50"))
        b["scores"][next(iter(b["scores"]))]["actual_millions"] = 0
        with self.assertRaises(ValueError):
            f.replay(b)
