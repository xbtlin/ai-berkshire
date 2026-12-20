"""Stage-2 batches (tools/stage2.py): selection, folder names, status and agent prompts.
    python3 -m unittest discover -s tests -p "test_stage2.py"
Synthetic screens and results in temp folders only."""
from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import checklist_result  # noqa: E402
import stage2 as S  # noqa: E402


def screen(*rows):
    cols = ["symbol", "company", "verdict", "track", "yf_industry", "roe_avg", "ocf_to_ni", "eps_cagr", "pe_last_fy",
            "mcap_cr", "review", "fails"]
    return pd.DataFrame([dict(zip(cols, r)) for r in rows])


SCREEN = screen(("AAA", "Aaa Industries Ltd.", "PASS", "standard", "Specialty Chemicals", .2, 1.1, .15, 30, 5000, "", ""),
                ("BBB", "Bbb Bank Ltd.", "REVIEW", "financial", "Banks - Regional", .15, 1.5, .12, 15, 90000, "ROE n/a", ""),
                ("CCC", "Ccc Steel Co. Ltd.", "FAIL", "standard", "Steel", .05, .4, .01, 8, 2000, "", "R1 ROE 5%"),
                ("DDD", "Ddd & Sons Limited", "PASS", "standard", "Auto Parts", .25, 1.2, .2, 40, 800, "", ""))


def result(sym, folder, ymd):
    r = copy.deepcopy(checklist_result.EXAMPLE)
    r["symbol"], r["report"] = sym, f"reports/{folder}/{folder}-checklist-{ymd}.md"
    return r


class TestFolderName(unittest.TestCase):
    def test_names(self):
        for name, folder in [("Apollo Hospitals Enterprise Ltd.", "Apollo-Hospitals-Enterprise"),
                             ("Dr. Reddy's Laboratories Ltd.", "Dr-Reddys-Laboratories"),
                             ("HDFC Asset Management Company Ltd.", "HDFC-Asset-Management"),
                             ("National Aluminium Co. Ltd.", "National-Aluminium"),
                             ("Ddd & Sons Limited", "Ddd-and-Sons"),
                             ("Larsen & Toubro Ltd.", "Larsen-and-Toubro")]:
            self.assertEqual(S.folder_name(name), folder)


class TestSelect(unittest.TestCase):
    today = date(2026, 12, 20)

    def test_index_members_with_wanted_verdicts_largest_first(self):
        got = S.select(SCREEN, {"AAA", "BBB", "CCC"}, today=self.today)
        self.assertEqual([c["symbol"] for c in got], ["BBB", "AAA"])
        self.assertEqual(got[1]["folder"], "Aaa-Industries")
        self.assertEqual(got[0]["track"], "financial")

    def test_add_takes_names_outside_the_rule(self):
        got = S.select(SCREEN, {"AAA"}, add=["CCC"], today=self.today)
        self.assertEqual({c["symbol"] for c in got}, {"AAA", "CCC"})

    def test_fresh_result_excluded_stale_result_rerun_in_its_old_folder(self):
        res = {"AAA": result("AAA", "Aaa", "20261201"), "DDD": result("DDD", "Old-Ddd", "20260101")}
        got = {c["symbol"]: c for c in S.select(SCREEN, {"AAA", "DDD"}, results=res, today=self.today)}
        self.assertNotIn("AAA", got)
        self.assertEqual(got["DDD"]["folder"], "Old-Ddd")


class Repo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        self.results = self.repo / "local" / "stage2_results"
        self.results.mkdir(parents=True)
        comps = S.select(SCREEN, {"AAA", "BBB", "DDD"}, today=date(2026, 12, 20))
        self.batch = dict(name="t", date="2026-12-22", rule={}, companies=comps)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, sym, folder, ymd, **over):
        r = result(sym, folder, ymd) | over
        (self.repo / r["report"]).parent.mkdir(parents=True, exist_ok=True)
        (self.repo / r["report"]).write_text("# report\n")
        (self.results / f"{sym}.json").write_text(json.dumps(r))


class TestStatus(Repo):
    def test_done_invalid_older_and_missing(self):
        self.write("AAA", "Aaa-Industries", "20261222")
        self.write("BBB", "Bbb-Bank", "20261223", verdict="PASS", entry_price=None)
        self.write("DDD", "Ddd-and-Sons", "20261101")
        st = {r["symbol"]: r for r in S.status(self.batch, self.results, repo=self.repo)}
        self.assertEqual(st["AAA"]["state"], "done")
        self.assertEqual(st["BBB"]["state"], "invalid")
        self.assertTrue(any("entry_price" in p for p in st["BBB"]["problems"]))
        self.assertEqual(st["DDD"]["state"], "not started")
        self.assertIn("older result", st["DDD"]["problems"][0])

    def test_nothing_written_yet(self):
        self.assertTrue(all(r["state"] == "not started" for r in S.status(self.batch, self.results, repo=self.repo)))


class TestPrompt(Repo):
    def test_prompt_has_path_date_numbers_and_matching_traps(self):
        p = S.prompt(self.batch, "BBB", asof="18 Dec 2026")
        self.assertIn("reports/Bbb-Bank/Bbb-Bank-checklist-20261222.md", p)
        self.assertIn("Today is 22 Dec 2026; latest NSE close in the local store: 18 Dec 2026", p)
        self.assertIn("local/stage2_results/BBB.json", p)
        self.assertIn("review: ROE n/a", p)
        self.assertIn("Lender:", p)                       # matched on Yahoo industry
        self.assertIn("Promoter encumbrance", p)          # general trap
        self.assertNotIn("Cyclical", p)

    def test_symbol_trap_and_unknown_symbol(self):
        b = copy.deepcopy(self.batch)
        b["companies"][0]["symbol"] = "M&M"
        self.assertIn("STANDALONE cash flow", S.prompt(b, "M&M"))
        with self.assertRaises(KeyError):
            S.prompt(self.batch, "ZZZ")


if __name__ == "__main__":
    unittest.main()
