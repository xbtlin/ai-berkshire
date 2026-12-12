"""Offline coverage and split isolation for the six-question rotation."""
from collections import Counter
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import forecast_panel as panel
from forecast_sampling import select


class SamplingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = panel.inputs("panel50")
        cls.dev = {k: r for k, r in cls.rows.items() if r["split"] == "dev"}

    def test_cycle_and_exposure(self):
        counts = Counter()
        for i in range(1, 7):
            result = select(self.rows, i)
            self.assertEqual(len(result), 6)
            self.assertTrue(set(result) <= self.dev.keys())
            rows = list(result.values())
            self.assertEqual([r["firm"] for r in rows[:2]], ["I01", "1093557"])
            self.assertGreaterEqual(len({r["industry"] for r in rows}), 5)
            self.assertGreaterEqual(len({r["region"] for r in rows}), 2)
            self.assertEqual({r["profit"] < 0 for r in rows[2:]}, {False, True})
            usd = [r["revenue"] for r in rows if r["currency"] == "USD"]
            self.assertLess(min(usd), 300)
            self.assertGreater(max(usd), 1000)
            self.assertTrue(any(r["industry"] in {"工业", "能源", "原材料"} for r in rows[2:]))
            counts.update(result.keys())
        self.assertEqual(set(counts), set(self.dev))
        self.assertEqual(Counter(counts.values()), {1: 22, 2: 1, 6: 2})

    def test_deterministic_with_no_outcomes_or_stored_predictions(self):
        dev = dict(reversed(list(self.dev.items())))
        with patch.object(panel, "outcomes", side_effect=AssertionError), \
                patch.object(panel.f, "read", side_effect=AssertionError):
            for i in range(1, 7):
                self.assertEqual(list(select(dev, i)), list(select(self.rows, i + 6)))

    def test_reject_invalid_round_or_other_cohort(self):
        for value in (None, 0, -1, 1.0, True, "1"):
            with self.assertRaises(ValueError):
                select(self.rows, value)
        foreign = next(k for k in self.rows if k not in self.dev)
        forged = dict(self.dev)
        forged.pop(next(iter(forged)))
        forged[foreign] = dict(self.rows[foreign], split="dev")
        for rows in (forged, panel.inputs("multi"), {}):
            with self.assertRaises(ValueError):
                select(rows, 1)
