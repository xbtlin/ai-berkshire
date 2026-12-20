"""india_prices: one read of the store, per-symbol histories, errors instead of exits.
    python3 -m unittest discover -s tests -p "test_india_prices.py"
Uses a small synthetic store in a temp folder, never the real btag data."""
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import india_prices as P  # noqa: E402


def row(sym, day, close, series="EQ", adj=None, suspect=False):
    return dict(date=pd.Timestamp(day), symbol=sym, series=series, isin="INE000A01011", open=close, high=close,
                low=close, close=close, turnover=1e7, ca_factor=1.0, ca_suspect=suspect, adj_open=adj or close,
                adj_high=adj or close, adj_low=adj or close, adj_close=adj or close)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Path(self.tmp.name) / "bhavcopy" / "eq_daily.parquet"
        self.store.parent.mkdir(parents=True)
        rows = [row("AAA", "2026-01-05", 100), row("AAA", "2026-01-06", 102), row("AAA", "2026-01-07", 101),
                # BBB moves to the BE segment, and has one duplicate day in both segments
                row("BBB", "2026-01-05", 50), row("BBB", "2026-01-06", 51, series="BE"),
                row("BBB", "2026-01-07", 52), row("BBB", "2026-01-07", 99, series="BE"),
                # CCC: an unexplained 0.4x move (jump) and a flagged one (ca_suspect, not a jump)
                row("CCC", "2026-01-05", 100), row("CCC", "2026-01-06", 40), row("CCC", "2026-01-07", 10, suspect=True),
                row("ETF", "2026-01-08", 10, series="ZZ")]
        pd.DataFrame(rows).to_parquet(self.store, index=False)
        self.old_env = os.environ.get("INDIA_NSE_DATA")
        os.environ["INDIA_NSE_DATA"] = self.tmp.name

    def tearDown(self):
        if self.old_env is None:
            os.environ.pop("INDIA_NSE_DATA", None)
        else:
            os.environ["INDIA_NSE_DATA"] = self.old_env
        self.tmp.cleanup()


class TestLoad(Base):
    def test_one_read_gives_each_symbol_oldest_first(self):
        p = P.load_prices(["aaa", "BBB"])
        self.assertEqual(sorted(p), ["AAA", "BBB"])
        self.assertEqual(p["AAA"]["close"].tolist(), [100, 102, 101])
        self.assertEqual(p.last_close("aaa"), 101)

    def test_asof_is_the_whole_store_latest_day(self):
        self.assertEqual(P.load_prices(["AAA"]).asof, pd.Timestamp("2026-01-08"))

    def test_be_days_fill_in_and_eq_wins_a_shared_day(self):
        b = P.load_prices(["BBB"])["BBB"]
        self.assertEqual(b["series"].tolist(), ["EQ", "BE", "EQ"])
        self.assertEqual(b["close"].tolist(), [50, 51, 52])

    def test_other_series_are_ignored(self):
        p = P.load_prices(["ETF"])
        self.assertNotIn("ETF", p)
        self.assertEqual(p.missing, ["ETF"])

    def test_jump_flags_unexplained_moves_only(self):
        c = P.load_prices(["CCC"])["CCC"]
        self.assertEqual(c["jump"].tolist(), [False, True, False])

    def test_all_symbols_when_none_given(self):
        self.assertEqual(sorted(P.load_prices()), ["AAA", "BBB", "CCC"])


class TestErrors(Base):
    def test_unknown_symbol_raises_key_error_not_exit(self):
        p = P.load_prices(["AAA", "NOPE"])
        self.assertEqual(p.missing, ["NOPE"])
        self.assertIsNone(p.get("NOPE"))
        with self.assertRaises(P.UnknownSymbol):
            p["NOPE"]
        self.assertTrue(issubclass(P.UnknownSymbol, KeyError))

    def test_missing_store_raises_file_not_found(self):
        os.environ["INDIA_NSE_DATA"] = str(Path(self.tmp.name) / "nowhere")
        with self.assertRaises(FileNotFoundError):
            P.load_prices(["AAA"])


if __name__ == "__main__":
    unittest.main()
