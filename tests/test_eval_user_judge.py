"""从投研用户视角检验校准、引文核查和多裁判分歧，全程离线。"""
from __future__ import annotations

from contextlib import redirect_stdout, redirect_stderr
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "evals") not in sys.path:
    sys.path.insert(0, str(ROOT / "evals"))

import adapters
import judge_l2
import reliability as rel
import rsi
import run_eval
import runner


class TestCalibrationIntegrity(unittest.TestCase):
    """用合成裁决隔离校准门槛，实际标签取自现有校准集。"""

    def setUp(self):
        self.manifest = json.loads(rel.MANIFEST.read_text(encoding="utf-8"))
        self.details = []
        self.good, self.bad = [], []
        cfg = judge_l2.load_rubric_config()
        self.scoring = cfg["scoring"]
        self.tiers = {r["id"]: r["tier"] for r in cfg["rubrics"]}
        for case in self.manifest["cases"]:
            expected = case.get("expected_rubrics", [])
            fatal = [r for r in expected if self.tiers[r] == "P0"]
            bad = case["label"] == "bad"
            data = {
                "id": case["id"], "label": case["label"],
                "verdict": ("REJECT" if fatal or len(expected) >= 3 else "REVISE") if bad else "PASS",
                "total_score": (30 if fatal else 60) if bad else 90,
                "p0_fails": fatal,
                "p1_fails": [r for r in expected if r not in fatal],
                "expected_rubrics": expected,
            }
            self.details.append(data)
            (self.bad if bad else self.good).append(data)
        self.summary = {"judge": {"l1_only": False},
                        "judge_config": {"models": [["agy", "gemini-test"]]},
                        "details": self.details}

    def accepted(self):
        return rel.calibration_status(self.manifest, self.summary)["passed"]

    def test_correct_labels_and_reasons_pass(self):
        self.assertTrue(self.accepted())

    def test_rejecting_every_bad_case_for_unrelated_reasons_does_not_pass(self):
        for row in self.bad:
            row.update(verdict="REJECT", total_score=30, p0_fails=["R-L01"], p1_fails=[])
        self.assertFalse(self.accepted())

    def test_returning_every_good_report_for_revision_does_not_pass(self):
        for row in self.good:
            row.update(verdict="REVISE", total_score=63, p1_fails=["R-Q03"])
        self.assertFalse(self.accepted())

    def test_firing_every_applicable_rule_is_not_precision(self):
        cases = {c["id"]: c for c in self.manifest["cases"]}
        for row in self.bad:
            case = cases[row["id"]]
            rules = judge_l2.active_rubrics_for_profile(
                judge_l2.load_rubric_config()["rubrics"], case["profile"], bool(case.get("fact_anchors")))
            row.update(verdict="REJECT", total_score=0,
                       p0_fails=[r["id"] for r in rules if r["tier"] == "P0"],
                       p1_fails=[r["id"] for r in rules if r["tier"] == "P1"])
        self.assertFalse(self.accepted())

    def test_one_hit_per_article_does_not_cover_its_other_defects(self):
        for row in self.bad:
            rid = row["expected_rubrics"][0]
            fatal = self.tiers[rid] == "P0"
            row.update(verdict="REJECT" if fatal else "REVISE", total_score=30 if fatal else 60,
                       p0_fails=[rid] if fatal else [], p1_fails=[] if fatal else [rid])
        self.assertFalse(self.accepted())

    def test_revised_report_cannot_have_a_fatal_ruling(self):
        row = next(row for row in self.bad if row["p0_fails"])
        row["verdict"] = "REVISE"
        self.assertFalse(self.accepted())

    def test_invented_reject_or_revision_cannot_improve_recall(self):
        row = next(row for row in self.bad if not row["p0_fails"] and len(row["p1_fails"]) <= 2)
        for verdict in ("REJECT", "REVISE"):
            row.update(total_score=75, verdict=verdict)
            self.assertFalse(self.accepted())

    def test_table_exception_must_have_the_matching_rule(self):
        self.good[0].update(table_broken=True, verdict="REVISE")
        self.assertFalse(self.accepted())
        self.good[0].update(p1_fails=["R-W04"])
        self.assertTrue(self.accepted())

    def test_pass_below_minimum_score_invalidates_calibration(self):
        self.good[0]["total_score"] = self.scoring["pass_min_score"] - 0.1
        self.assertFalse(self.accepted())

    def test_pass_with_three_p1_rulings_is_impossible(self):
        self.good[0].update(total_score=70, p1_fails=["R-Q01", "R-Q02", "R-Q04"])
        self.assertFalse(self.accepted())

    def test_three_p1_rulings_require_rejection(self):
        row = next(row for row in self.bad if not row["p0_fails"] and len(row["p1_fails"]) == 3)
        row["verdict"] = "REVISE"
        self.assertFalse(self.accepted())

    def test_one_p0_cannot_score_above_cap(self):
        row = next(row for row in self.bad if len(row["p0_fails"]) == 1)
        row["total_score"] = self.scoring["p0_one_cap"] + 0.1
        self.assertFalse(self.accepted())

    def test_multiple_p0_cannot_use_single_defect_cap(self):
        row = next(row for row in self.bad if len(row["p0_fails"]) > 1)
        row["total_score"] = self.scoring["p0_multi_cap"] + 0.1
        self.assertFalse(self.accepted())

    def test_duplicate_rulings_do_not_count_twice(self):
        row = next(row for row in self.bad if row["p0_fails"])
        row["p0_fails"].append(row["p0_fails"][0])
        self.assertFalse(self.accepted())

    def test_omitting_a_bad_sample_does_not_pass(self):
        self.details.remove(self.bad[-1])
        self.assertFalse(self.accepted())

    def test_duplicate_sample_id_does_not_increase_coverage(self):
        self.details[-1] = self.details[0]
        self.assertFalse(self.accepted())

    def test_relabeling_the_answer_does_not_change_the_reference(self):
        self.good[0]["label"] = "bad"
        self.assertFalse(self.accepted())


class TestCalibrationCalls(unittest.TestCase):
    def calibrate(self, *args, failure=None):
        def judge(prompt, **kwargs):
            return adapters._call_mock(prompt, expect_json=True)

        with patch.object(rel, "calibration_text", side_effect=lambda c: c["id"]), \
                patch.object(judge_l2, "call_llm", side_effect=failure or judge) as api, \
                redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            code = run_eval.main(["calibrate", *args])
        return code, api.call_count

    def test_impossible_strict_calibration_never_calls_a_real_judge(self):
        for args in (("--judge-backend", "anthropic"),
                     ("--judge-panel", "agy:gemini-test,anthropic:default"),
                     ("--judge-panel", "agy:gemini-test,mock:two"),
                     ("--limit", "19")):
            with self.subTest(args=args):
                self.assertEqual(self.calibrate("--strict", *args), (2, 0))

    def test_partial_diagnostics_remain_available(self):
        self.assertEqual(self.calibrate("--limit", "1", "--judge-backend", "anthropic"), (0, 3))
        self.assertEqual(self.calibrate("--limit", "1", "--strict", "--judge-backend", "mock"), (1, 3))
        self.assertEqual(self.calibrate("--limit", "1", "--strict", "--l1-only"), (1, 0))

    def test_failed_first_case_stops_serial_calibration_after_group_retries(self):
        self.assertEqual(self.calibrate("--strict", "--concurrency", "1",
                                        failure=adapters.AdapterError("不可用")), (2, 6))


class TestFinancialQuotes(unittest.TestCase):
    def test_sign_supplied_by_judge_is_not_markdown(self):
        self.assertTrue(judge_l2.verify_quote("> 12.5亿元", "> 12.5亿元"))
        self.assertFalse(judge_l2.verify_quote("- 12.50%", "同比增长 12.50%"))
        self.assertFalse(judge_l2.verify_quote("> 12.5亿元", "归母净利润为 12.5亿元"))

    def test_multiplication_not_concatenation(self):
        self.assertFalse(judge_l2.verify_quote("现金流占销售额25%。", "现金流占销售额2*5%。"))

    def test_threshold_not_exact_value(self):
        self.assertFalse(judge_l2.verify_quote("当季毛利率60%", "当季毛利率>60%"))

    def test_adjacent_table_cells_not_one_number(self):
        self.assertFalse(judge_l2.verify_quote("估值120亿元", "|估值 1 | 20 亿元|"))

    def test_formatting_differences_do_not_invalidate_a_real_quote(self):
        text = "本期公告披露 **经营现金流** 约 2.9 亿元。\n管理层解释，系预付款减少。"
        self.assertTrue(judge_l2.verify_quote("本期公告披露经营现金流约2.9亿元…系预付款减少", text))

    def test_ellipsis_cannot_launder_fabricated_evidence(self):
        text = "开盘价 18 元，明年有赎回权，回售安排仍待公告。"
        self.assertFalse(judge_l2.verify_quote("开盘价18元…回售已完成", text))


class TestJudgeUserWorkflow(unittest.TestCase):
    article = "2026-11-30 来源为公司年报。\n" + "财务报表列明管理层假设。" * 120

    def check_article(self, article, *args):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.md"
            output = path.with_suffix(".json")
            path.write_text(article, encoding="utf-8")
            with patch.object(judge_l2, "call_llm", wraps=judge_l2.call_llm) as api, \
                    redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                code = run_eval.main(["check", str(path), "--strict", "--judge-backend", "mock",
                                      "--output-json", str(output), *args])
            report = json.loads(output.read_text(encoding="utf-8")) if output.exists() else None
            return code, report, api.call_count

    def test_empty_article_needs_no_judge_calls(self):
        code, report, calls = self.check_article(" \n\t")
        self.assertEqual(code, 1)
        self.assertEqual(report["verdict"], "REJECT")
        self.assertEqual(calls, 0)

    def test_duplicate_panel_member_cannot_cast_two_votes(self):
        for panel in ("mock:one,mock:two,mock:one", "mock, mock:default"):
            with self.subTest(panel=panel):
                code, _, calls = self.check_article(self.article, "--judge-panel", panel)
                self.assertEqual(code, 2)
                self.assertEqual(calls, 0)

    def test_fast_check_rejects_fatal_arithmetic_before_judging(self):
        text = self.article + "\n按股价计算市值：510 × 9.11亿 = 464,610亿。"
        code, report, calls = self.check_article(text, "--fast")
        self.assertEqual(calls, 0)
        self.assertEqual(code, 1)
        self.assertEqual(report["verdict"], "REJECT")
        self.assertIn("R-D01", [r["id"] for r in report["p0_fails"]])
        self.assertIsNone(report["total_score"])

    def test_fast_check_keeps_semantic_review_for_valid_report(self):
        code, report, calls = self.check_article(self.article, "--fast")
        self.assertEqual(code, 0)
        self.assertEqual(report["mode"], "l1+l2")
        self.assertEqual(calls, 3)

    def check_bad_corpus(self, good, bad):
        bar = json.loads(rel.MANIFEST.read_text(encoding="utf-8"))["acceptance_bar"]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cases = []
            for label, text in (("good", good), ("bad", bad)):
                article = root / (label + ".md")
                article.write_text(text, encoding="utf-8")
                cases.append({"id": label, "source": "repo", "path": str(article), "label": label,
                              "profile": "earnings", "expected_rubrics": ["R-D01"] if label == "bad" else []})
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"cases": cases, "acceptance_bar": bar}), encoding="utf-8")
            with patch.object(judge_l2, "call_llm", wraps=judge_l2.call_llm) as api, \
                    redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                code = run_eval.main(["calibrate", "--manifest", str(manifest), "--strict",
                                      "--judge-backend", "mock"])
            self.assertNotEqual(code, 0)
            self.assertEqual(api.call_count, 0)

    def test_duplicate_text_with_opposite_labels_is_invalid_even_at_two_paths(self):
        article = "截至2026-06-30，公司年报披露本期毛利率为42%。" * 40
        self.check_bad_corpus(article, article)

    def test_empty_calibration_case_fails_before_a_model_is_called(self):
        self.check_bad_corpus("公司年报显示 2026 年净利增加。" * 60, " \n")


class TestJudgePanel(unittest.TestCase):
    quote = "转股必然触发，无需再融资。"
    article = "2026-11-30 来源为公司年报。" + quote + "财务报表列明管理层假设。" * 120

    @classmethod
    def cast_vote(cls, prompt, model, **kwargs):
        response = adapters._call_mock(prompt, expect_json=True)
        items = json.loads(response["text"])["items"]
        if model == "one" and "R-L01" in items:
            items["R-L01"].update(status="FAIL", quote=cls.quote,
                                  reason="转股仍取决于股价和持有人选择。")
        response["text"] = json.dumps({"items": items})
        return response

    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.md"
            output = path.with_suffix(".json")
            path.write_text(cls.article, encoding="utf-8")
            with patch.object(judge_l2, "call_llm", side_effect=cls.cast_vote), redirect_stdout(io.StringIO()) as out:
                cls.exit_code = run_eval.main(["check", str(path), "--profile", "deep-research", "--strict",
                                               "--judge-panel", "mock:one,mock:two", "--output-json", str(output)])
            cls.report = json.loads(output.read_text(encoding="utf-8"))
            cls.stdout = out.getvalue()

    def test_disputed_fatal_evidence_is_visible_in_cli(self):
        self.assertIn("R-L01", self.stdout)
        self.assertIn(self.quote, self.stdout)

    def test_strict_mode_blocks_disputed_fatal_finding(self):
        self.assertEqual(self.exit_code, 1)

    def test_batch_reports_dispute_even_when_aggregate_is_pass(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(runner, "RUNS_DIR", Path(tmp)), \
                patch.object(runner, "call_llm", return_value={"text": self.article}), \
                patch.object(judge_l2, "call_llm", side_effect=self.cast_vote):
            for flags, expected in (([], 0), (["--strict"], 1)):
                with self.subTest(flags=flags), redirect_stdout(io.StringIO()) as out:
                    code = run_eval.main(["run", "--label", "panel", "--runner-backend", "mock",
                                          "--tasks", "PACK-03", "--judge-panel", "mock:one,mock:two",
                                          "--no-leaderboard", *flags])
                    self.assertEqual(code, expected)
                    self.assertIn("PASS=1/1", out.getvalue())
                    self.assertIn("PACK-03 R-L01", out.getvalue())

    def test_one_panelist_raising_fatal_contradiction_prevents_promotion(self):
        disputes = self.report["judge"]["panel_disagreements"]
        self.assertTrue(any(d.startswith("R-L01") for d in disputes))
        tasks = {"A": {"split": "dev"}, "B": {"split": "validation"}}

        def run(score, disagreements):
            return {tid: {"score": score, "verdict": "PASS", "numeric_errors": [],
                          "disputes": disagreements, "p0": [], "p1": []} for tid in tasks}

        pair = run(65, []), run(80, disputes)
        self.assertNotEqual(rsi.decide(tasks, [pair, pair])["decision"], "REVIEW")


class TestPairwiseReview(unittest.TestCase):
    def test_identical_reports_are_tied_without_judge_calls(self):
        article = "2026 年年报披露营收 100 亿元，经营现金净流入 18 亿元。"
        with patch.object(judge_l2, "call_llm", wraps=judge_l2.call_llm) as api:
            result = judge_l2.compare_reports_pairwise(article, article, judge_backend="mock")
        self.assertEqual(result["winner"], "TIE")
        self.assertEqual(api.call_count, 0)

    def test_empty_reports_cannot_create_a_tie(self):
        for a, b in ((" ", "完整研报"), ("完整研报", "\n\t"), ("", "")):
            with self.subTest(a=a, b=b), patch.object(judge_l2, "call_llm", wraps=judge_l2.call_llm) as api:
                with self.assertRaises((adapters.AdapterError, ValueError)):
                    judge_l2.compare_reports_pairwise(a, b, judge_backend="mock")
                self.assertEqual(api.call_count, 0)

    def test_missing_reason_or_contradictory_margin_invalidates_ballot(self):
        for vote in ({"winner": "甲", "margin": "微弱"},
                     {"winner": "平局", "margin": "明显", "reason": "差异不显著"}):
            with self.subTest(vote=vote), patch.object(judge_l2, "call_llm",
                                                       return_value={"text": json.dumps(vote)}):
                with self.assertRaises(adapters.AdapterError):
                    judge_l2.compare_reports_pairwise("公司年报披露 8 亿元。", "公司公告未披露。", judge_backend="mock")


if __name__ == "__main__":
    unittest.main()
