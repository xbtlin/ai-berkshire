"""Company fundamentals (india_fundamentals.company) and the stage-1 screen (india_screen.measure / judge).
    python3 -m unittest discover -s tests -p "test_india_screen.py"
Synthetic companies only: a temp Yahoo cache and temp exchange-rate file, never the real local/ data."""
from __future__ import annotations

import pickle
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import india_fundamentals as F  # noqa: E402
import india_screen as S  # noqa: E402

YEARS = [pd.Timestamp(f"{y}-03-31") for y in (2026, 2025, 2024, 2023)]     # Yahoo order: newest first
CR = 1e7


def statements(rev=1000, ni=150, gp=500, ebit=220, intr=10, ocf=170, capex=-40, eq=750, debt=100,
               shares=(100, 100, 100, 100), industry="Specialty Chemicals", cur="INR", mcap=None, tpe=None,
               **over):
    """One cached-Yahoo dict; money in ₹ Cr per year (newest first) unless a list is given."""
    def s(v):
        return [x * CR for x in v] if isinstance(v, (list, tuple)) else [v * CR] * 4
    inc = pd.DataFrame({"Total Revenue": s(rev), "Net Income Common Stockholders": s(ni), "Gross Profit": s(gp),
                        "EBIT": s(ebit), "Interest Expense": s(intr)}, index=YEARS).T
    cf = pd.DataFrame({"Operating Cash Flow": s(ocf), "Capital Expenditure": s(capex)}, index=YEARS).T
    bs = pd.DataFrame({"Stockholders Equity": s(eq), "Total Debt": s(debt),
                       "Ordinary Shares Number": [x * 1e6 for x in shares]}, index=YEARS).T
    info = {"industry": industry, "financialCurrency": cur, "sharesOutstanding": shares[0] * 1e6,
            "marketCap": mcap, "trailingPE": tpe}
    d = dict(income=inc, cashflow=cf, balance=bs, info=info, fetched="2026-12-20T00:00:00")
    for k, v in over.items():
        d[k] = v
    return d


def prices(close=300.0, first="2015-01-01", bonus_on=None, factor=0.5):
    """A daily history; with bonus_on, adj_close = close x factor before that date."""
    d = pd.bdate_range(first, "2026-12-18")
    adj = pd.Series(1.0, index=d)
    if bonus_on:
        adj[d < pd.Timestamp(bonus_on)] = factor
    return pd.DataFrame({"date": d, "close": close, "adj_close": close * adj.values})


class Cache(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old = F.CACHE, F.FX_FILE
        F.CACHE, F.FX_FILE = Path(self.tmp.name) / "yf", Path(self.tmp.name) / "fx.json"
        F.CACHE.mkdir()
        F.FX_FILE.write_text('{"USD": {"rate": 90.0, "date": "2026-12-20"}}')

    def tearDown(self):
        F.CACHE, F.FX_FILE = self.old
        self.tmp.cleanup()

    def put(self, sym, d):
        (F.CACHE / f"{sym}.pkl").write_bytes(pickle.dumps(d))

    def screen(self, sym, d, px=None):
        self.put(sym, d)
        m = S.measure(F.company(sym), "", px if px is not None else prices())
        return m, S.judge(m)


class TestCompanyFundamentals(Cache):
    def test_lines_in_rupees_oldest_first(self):
        self.put("AAA", statements())
        c = F.company("AAA")
        self.assertEqual(list(c.annual.index), sorted(YEARS))
        self.assertEqual(c.annual["revenue"].iloc[-1], 1000 * CR)
        self.assertIsNone(c.currency_note)

    def test_not_fetched_is_none(self):
        self.assertIsNone(F.company("NOPE"))

    def test_real_usd_reporter_is_converted_but_shares_are_not(self):
        # INFY-style: figures in USD; market cap ₹ / NI USD gives a PE 90x Yahoo's -> convert
        self.put("USDCO", statements(rev=100, ni=15, cur="USD", mcap=15 * CR * 90 * 20, tpe=20))
        c = F.company("USDCO")
        self.assertEqual(c.annual["net_income"].iloc[-1], 15 * CR * 90)
        self.assertEqual(c.annual["shares"].iloc[-1], 100e6)
        self.assertIn("rate of 2026-12-20", c.currency_note)

    def test_mislabelled_usd_reporter_is_left_alone(self):
        # HCLTECH-style: labelled USD, numbers already ₹ (PE already matches Yahoo's)
        self.put("LBL", statements(cur="USD", mcap=150 * CR * 20, tpe=20))
        c = F.company("LBL")
        self.assertEqual(c.annual["net_income"].iloc[-1], 150 * CR)
        self.assertIsNone(c.currency_note)

    def test_missing_rate_raises_instead_of_fetching(self):
        self.put("EURCO", statements(cur="EUR", mcap=1e12, tpe=20))
        with self.assertRaises(F.FxMissing):
            F.company("EURCO")


class TestScreen(Cache):
    def test_clean_company_passes(self):
        m, j = self.screen("GOOD", statements())
        self.assertEqual(j["verdict"], "PASS")
        self.assertEqual(m["track"], "standard")
        self.assertAlmostEqual(m["roe_avg"], 0.2)

    def test_each_rule_fails(self):
        cases = {"R1": dict(eq=3000), "R2": dict(capex=-400), "R3": dict(intr=200), "R4": dict(gp=100, ocf=150),
                 "R5": dict(ocf=60, capex=-10), "R6": dict(ni=30, eq=150, ocf=40, capex=-5),
                 "R7": dict(shares=(130, 110, 100, 100))}
        for rule, over in cases.items():
            with self.subTest(rule=rule):
                _, j = self.screen(rule, statements(**over))
                self.assertEqual(j["verdict"], "FAIL")
                self.assertIn(rule, j["fails"])

    def test_india_veto_below_half_cash_conversion(self):
        _, j = self.screen("VETO", statements(ocf=60, capex=-10))
        self.assertTrue(j["india_veto"])
        self.assertIn("India veto", j["fails"])

    def test_exemption_a_young_high_margin_low_roe(self):
        m, j = self.screen("YOUNG", statements(eq=3000), px=prices(first="2021-01-01"))
        self.assertTrue(m["listed_lt_10y"])
        self.assertEqual(j["verdict"], "PASS")
        self.assertIn("A", j["exempt"])

    def test_exemption_b_thin_but_rising_margin(self):
        _, j = self.screen("RISE", statements(ni=[60, 40, 20, 20], eq=[200, 180, 160, 150]))
        self.assertIn("B", j["exempt"])
        self.assertNotIn("R6", j["fails"])

    def test_exemption_c_goes_to_review(self):
        # low gross margin but ROE > 20% and OCF/NI > 1: a business-model judgement, not a fail
        _, j = self.screen("TRADER", statements(gp=100, ocf=170, eq=600))
        self.assertEqual(j["verdict"], "REVIEW")
        self.assertIn("exemption C", j["review"])

    def test_lender_skips_cash_rules(self):
        m, j = self.screen("BANK", statements(industry="Banks—Regional", ocf=-500, capex=-10, gp=1000, intr=900))
        self.assertEqual(m["track"], "financial")
        self.assertEqual(j["verdict"], "PASS")
        self.assertFalse(j["india_veto"])

    def test_captive_lender_parent_goes_to_review(self):
        _, j = self.screen("M&M", statements(ocf=60, capex=-200))
        self.assertEqual(j["verdict"], "REVIEW")
        self.assertIn("standalone cash flow", j["review"])

    def test_bonus_between_balance_sheets_is_not_dilution(self):
        # 1:1 bonus in Jan 2025: Yahoo's share count doubles, the price store's adjustment explains it
        m, j = self.screen("BONUS", statements(shares=(200, 200, 100, 100)), px=prices(bonus_on="2025-01-15"))
        self.assertEqual(m["split_bonus_factor"], 0.5)
        self.assertAlmostEqual(m["share_growth"], 0.0)
        self.assertNotIn("R7", j["fails"])

    def test_not_fetched_and_too_few_years(self):
        self.assertEqual(S.judge(S.measure(None, symbol="X"))["verdict"], "NO DATA")
        d = statements()
        d["income"] = d["income"].iloc[:, :2]
        m, j = self.screen("SHORT", d)
        self.assertEqual((m["data"], j["verdict"]), ("only 2 fiscal years", "NO DATA"))

    def test_market_cap_from_price_and_shares(self):
        m, _ = self.screen("MC", statements(mcap=300 * 100e6), px=prices(close=300.0))
        self.assertAlmostEqual(m["mcap_cr"], 300 * 100e6 / CR)
        self.assertAlmostEqual(m["pe_last_fy"], 300 * 100e6 / (150 * CR))


if __name__ == "__main__":
    unittest.main()
