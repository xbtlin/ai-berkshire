"""Offline contract tests. The simulated runners below never call a model or change a leaderboard."""
from __future__ import annotations

from contextlib import redirect_stdout, redirect_stderr
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))

import adapters
import checks_l1
import judge_l2
import numeric
import reliability as rel
import rsi
import run_eval
import runner


# Independent rounded answers transcribed from the simulated financial statements.
ANSWERS = {
    "PACK-01": [6.10, -11.30, 133.33],
    "PACK-02": [360, 25, 26],
    "PACK-03": [80, -14.25, 11.02],
    "PACK-04": [76.03, 285, 1041],
    "PACK-05": [-1.7, 30, 4.2],
    "PACK-06": [39.90, 59.47, 2.70],
    "PACK-07": [38, -43, 20],
    "PACK-08": [518.4, 78, 14.30],
    "PACK-09": [-10, 90, 900],
    "PACK-10": [5, 6, 24],
    "PACK-11": [60, 8.75, 1.80],
    "PACK-12": [5.25, -0.8, 4400],
}


def appendix(values):
    return "\n```metrics\n" + json.dumps(values) + "\n```\n"


class TestNumbers(unittest.TestCase):
    def test_all_36_results_and_one_field_mutations(self):
        self.assertEqual(set(numeric.CHECKS), set(ANSWERS))
        self.assertEqual(set(ANSWERS), {t["id"] for t in runner.load_benchmark_tasks("pack")})
        for tid, values in ANSWERS.items():
            with self.subTest(tid=tid):
                body, result = numeric.verify(tid, "正文" + appendix(values))
                self.assertEqual(body, "正文")
                self.assertTrue(result["passed"], result)
                for i in range(3):
                    wrong = values.copy()
                    wrong[i] *= 10
                    self.assertFalse(numeric.verify(tid, "正文" + appendix(wrong))[1]["passed"])
                    wrong[i] = -values[i]
                    self.assertFalse(numeric.verify(tid, "正文" + appendix(wrong))[1]["passed"])

    def test_invalid_shape_and_nonfinite(self):
        valid = appendix(ANSWERS["PACK-02"])
        for text in ("", valid * 2, valid + "多余内容", appendix([360, 25]), appendix([360, 25, 26, 1]),
                     appendix([True, 25, 26]), appendix([360, "25", 26]), appendix([360, float("nan"), 26]),
                     appendix([360, float("inf"), 26]), valid.replace("360", "1e90000")):
            self.assertFalse(numeric.verify("PACK-02", text)[1]["passed"])

    def test_unit_sensitive_per_share(self):
        for text in ("50 亿美元 / 2 亿股 = 250 美元/股", "50亿 ÷ 20000万股 = 250美元"):
            self.assertEqual(checks_l1.check_r_d01_explicit_math(text)["status"], "FAIL")
        for text in ("50 亿美元 / 2 亿股 = 25 美元/股", "50亿美元/2亿股≈195港元",
                     "前项 + 50亿 / 2亿股 = 250美元", "50亿 / 2亿股 = 250美元 / 10"):
            self.assertEqual(checks_l1.check_r_d01_explicit_math(text)["status"], "PASS")

    def test_unknown_or_repeated_task_cannot_shrink_a_run(self):
        for ids in ([], ["PACK-01", "MISSING"], ["PACK-02"] * 2, ["LIVE-01"]):
            with self.assertRaises(ValueError):
                runner.load_benchmark_tasks("pack", ids)

    def test_all_skills_have_both_splits(self):
        tasks = runner.load_benchmark_tasks("pack")
        self.assertEqual(sum(t["split"] == "validation" for t in tasks), 6)
        for task in tasks:
            self.assertIn(task["id"], rsi.suite(task["skill"]))
            self.assertNotIn("deep_checkpoints", numeric.instructions(task["id"]))

    def test_missing_audit_is_not_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "missing.json"
            for data in (None, "{}", '{"verdict":"UNKNOWN"}'):
                if data:
                    file.write_text(data, encoding="utf-8")
                result = checks_l1.check_r_s02_links_and_audit("", audit_json_path=file)
                self.assertEqual(result["status"], "FAIL")


class TestJudgeContract(unittest.TestCase):
    def test_fabricated_or_reordered_fragments(self):
        text = "季度营收保持增长，净利润下降百分之十。"
        for q in ("季度营收保持增长…净利润持续大幅上升", "净利润下降百分之十…季度营收保持增长", "季度营收保持增长…99%"):
            self.assertFalse(judge_l2.verify_quote(q, text))

    def test_missing_duplicate_or_invalid_votes(self):
        with self.assertRaises(adapters.AdapterError):
            adapters.extract_json_object('{"items":{"R-D01":{},"R-D01":{}}}')
        for invalid in (None, {}, {"R-D01": {"status": "PASS"}},
                        {"R-D01": {"status": "N/A", "reason": "?"}},
                        {"R-D01": {"status": "unknown", "reason": "?"}},
                        {"R-D01": {"status": "FAIL", "reason": "?", "quote": "不存在的原文"}}):
            with self.assertRaises(adapters.AdapterError):
                judge_l2._validate_group(invalid, [{"id": "R-D01", "tier": "P0"}], "原文", 5, 4)
        for score in (True, -1, 2.1, "3", 4, 5, 6, float("nan")):
            with self.assertRaises(adapters.AdapterError):
                judge_l2._validate_group({"S-02": {"score": score, "reason": "test"}},
                                         [{"id": "S-02", "tier": "S"}], "原文", 5, 4)

    def test_second_bad_ballot_is_judge_failure(self):
        rubric = judge_l2.load_rubric_config()["rubrics"][:1]
        args = ("fact", rubric, "报告正文", "earnings", {}, "test", "judge", "medium", 5)
        with patch.object(judge_l2, "call_llm", return_value={"text": '{"items":{}}'}) as call:
            with self.assertRaises(adapters.AdapterError):
                judge_l2._judge_one_group(*args)
            self.assertEqual(call.call_count, 2)
        good = {"text": '{"items":{"R-D01":{"status":"PASS","reason":"验算一致"}}}'}
        with patch.object(judge_l2, "call_llm", side_effect=[{"text": "bad"}, good]):
            result = judge_l2._judge_one_group(*args)
            self.assertEqual(result["items"]["R-D01"]["status"], "PASS")

    def test_pairwise_tie_and_win_is_split(self):
        def ballot(prompt, **kwargs):
            winner = "甲" if "报告甲\nA" in prompt else "平局"
            return {"text": json.dumps({"winner": winner})}
        with patch.object(judge_l2, "call_llm", side_effect=ballot):
            self.assertEqual(judge_l2.compare_reports_pairwise("A", "B")["winner"], "SPLIT")

    def test_rejection_for_the_wrong_reason_is_not_a_targeted_hit(self):
        manifest = json.loads(rel.MANIFEST.read_text(encoding="utf-8"))
        rows = []
        for case in manifest["cases"]:
            bad = case["label"] == "bad"
            rows.append({"id": case["id"], "label": case["label"], "p1_fails": [],
                         "p0_fails": case.get("expected_rubrics", []),
                         "verdict": "REJECT" if bad else "PASS", "total_score": 30 if bad else 90})
        summary = {"details": rows, "judge": {"l1_only": False}, "judge_config": {"models": [["agy", "test"]]}}
        bad_rows = [r for r in rows if r["label"] == "bad"]
        bad_rows[0]["p0_fails"] = ["R-L01"]
        status = rel.calibration_status(manifest, summary)
        self.assertEqual(status["missed_cases"], ["BAD-01"])
        self.assertEqual(status["targeted_hits"], 9)
        self.assertTrue(status["passed"])
        bad_rows[1]["p0_fails"] = ["R-L01"]
        self.assertFalse(rel.calibration_status(manifest, summary)["passed"])


class TestDecisions(unittest.TestCase):
    tasks = {"A": {"split": "dev"}, "B": {"split": "validation"}}

    @staticmethod
    def one(dev, val):
        return {tid: {"score": s, "verdict": "PASS", "numeric_errors": [], "disputes": [], "p0": []}
                for tid, s in zip(("A", "B"), (dev, val))}

    def test_regressions_beat_higher_average(self):
        for key, value in (("p0", ["R-D01"]), ("numeric_errors", ["cash"]), ("verdict", "REVISE")):
            baseline, candidate = self.one(70, 70), self.one(90, 90)
            candidate["B"][key] = value
            self.assertEqual(rsi.decide(self.tasks, [(baseline, candidate)] * 2)["decision"], "BLOCK")
        pairs = [(self.one(70, 70), self.one(95, 63))] * 2
        self.assertEqual(rsi.decide(self.tasks, pairs)["decision"], "BLOCK")

    def test_noise_validation_and_disagreement_hold(self):
        baseline = self.one(70, 70)
        for a, b in (([71, 71], [71, 71]), ([88, 70], [88, 70]), ([80, 80], [69, 69])):
            result = rsi.decide(self.tasks, [(baseline, self.one(*a)), (baseline, self.one(*b))])
            self.assertEqual(result["decision"], "HOLD")
        candidate = self.one(80, 80)
        candidate["A"]["disputes"] = ["R-L01(1/2 FAIL)"]
        self.assertEqual(rsi.decide(self.tasks, [(baseline, candidate)] * 2)["decision"], "HOLD")

    def test_one_outlier_is_visible_in_diagnostics(self):
        baseline = self.one(70, 70)
        trial = self.one(69, 95)
        trial["A"]["p1"] = ["R-Q01"]
        result = rsi.decide(self.tasks, [(baseline, trial)] * 2)
        self.assertGreater(result["delta"], 0)
        self.assertEqual(result["delta_without_best_task"], -1)
        self.assertEqual(result["tasks"]["A"]["new_failures"], ["R-Q01"])

    def test_review_only_for_repeatable_improvement(self):
        pair = self.one(80, 80), self.one(82, 82)
        with self.assertRaises(ValueError):
            rsi.decide(self.tasks, [pair])
        self.assertEqual(rsi.decide(self.tasks, [pair, pair])["decision"], "REVIEW")

    def test_same_family_and_mock_not_evidence(self):
        for b, m in (("mock", "model"), ("agy", "gemini-test"), ("openai", "default")):
            with self.assertRaises(ValueError):
                rsi.require_models(b, m, {"models": [["agy", "gemini-judge"]]})


class TestCli(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        for module in (runner, run_eval):
            override = patch.object(module, "RUNS_DIR", self.work)
            override.start()
            self.addCleanup(override.stop)
        self.out = self.work / "result.json"
        self.cal = self.work / "cal.json"

    def call(self, *args):
        log = io.StringIO()
        with redirect_stdout(log), redirect_stderr(log):
            code = run_eval.main(list(map(str, args)))
        self.log = log.getvalue()
        return code

    def test_timeout_and_judge_failure_do_not_exit_zero(self):
        cmd = ["run", "--runner-backend", "mock", "--judge-backend", "mock", "--tasks", "PACK-01"]
        with patch.object(runner, "call_llm", side_effect=adapters.TimeoutAdapterError("timeout")):
            self.assertEqual(self.call(*cmd, "--label", "timeout"), 2)
        with patch.object(judge_l2, "call_llm", return_value={"text": "{}"}):
            self.assertEqual(self.call(*cmd, "--label", "judge"), 2)
        runs = [json.loads(p.read_text(encoding="utf-8")) for p in self.work.glob("*/summary.json")]
        self.assertEqual({s["tasks"][0]["exec_status"] for s in runs}, {"TIMEOUT", "JUDGE_ERROR"})
        self.assertTrue(all(s["p0_total_hits"] == 0 for s in runs))

    def test_mock_excluded_and_partial_compare_refused(self):
        def run(tid):
            return self.call("run", "--runner-backend", "mock", "--judge-backend", "mock",
                             "--tasks", tid, "--strict", "--label", tid)
        with patch.object(runner, "refresh_leaderboard") as board:
            self.assertEqual(run("PACK-02"), 1)
            self.assertEqual(run("PACK-03"), 1)
            board.assert_not_called()
        dirs = sorted(self.work.glob("*/summary.json"))
        self.assertEqual(self.call("compare", *[p.parent for p in dirs]), 2)
        board_file = self.work / "board.md"
        runner.refresh_leaderboard(self.work, board_file)
        self.assertNotIn("PACK-02", board_file.read_text(encoding="utf-8"))

    def test_plan_no_calls_and_reject_unchanged_or_uncalibrated(self):
        args = ["rsi", "--skill", "investment-research", "--output-json", self.out]
        with patch.object(runner, "call_llm") as model:
            self.assertEqual(self.call(*args, "--plan"), 0, self.log)
            plan = json.loads(self.out.read_text(encoding="utf-8"))["plan"]
            self.assertEqual(plan["generations"], 20)
            self.assertEqual(self.call(*args), 2)
            self.assertEqual(self.call(*args, "--candidate-file", ROOT / "skills/investment-research-lite.md",
                                       "--runner-model", "gpt-test", "--judge-model", "gemini-test"), 2)
            model.assert_not_called()

    def test_insufficient_calibration(self):
        self.assertEqual(self.call("calibrate", "--l1-only", "--strict", "--limit", "1",
                                   "--output-json", self.cal), 1, self.log)
        data = json.loads(self.cal.read_text(encoding="utf-8"))
        self.assertFalse(data["acceptance"]["passed"])

    def simulate_experiment(self):
        # Exercise production CLI, AB/BA order, parsing, scoring, snapshots and disk replay.
        # Only the model boundaries and calibration documents are synthetic and local.
        def generate(prompt, **kwargs):
            tid = re.search(r"PACK-\d+", prompt).group()
            version = "候选" if "实验版本标记" in prompt else "基线"
            body = version + "基准日期 2026-01-01 数据来源为公司年报。" * 50
            return {"text": body + appendix(ANSWERS[tid]), "duration_s": 1}

        def judge(prompt, **kwargs):
            meta, report = prompt.split("## 待评测报告全文\n")
            self.assertNotIn("```metrics", report)
            self.assertNotIn("expected_rubrics", prompt)
            records = adapters._call_mock(meta, expect_json=True)
            if report.startswith("基线"):
                records["text"] = records["text"].replace('"score": 3', '"score": 2')
            return records

        order = []

        def wrapped(**kwargs):
            order.append(kwargs["skill_override_dir"].name)
            return generate_for_call(**kwargs)

        def simulated_calibration(report_text, profile, **kwargs):
            self.assertIsNone(kwargs["task_context"])
            self.assertNotIn("note", kwargs)
            bad = report_text.startswith("BAD")
            return {"verdict": "REJECT" if bad else "PASS", "total_score": 30 if bad else 90,
                    "depth_score": 25, "p0_fails": [{"id": expected[report_text]}] if bad else [],
                    "p1_fails": [], "rubric_version": "3.2"}

        manifest = json.loads(rel.MANIFEST.read_text(encoding="utf-8"))
        expected = {c["id"]: c["expected_rubrics"][0] for c in manifest["cases"] if c["label"] == "bad"}
        generate_for_call = runner.run_benchmark
        candidate = self.work / "candidate.md"
        candidate.write_text("实验版本标记", encoding="utf-8")
        flags = ["--judge-backend", "agy", "--judge-model", "gemini-test"]
        with patch.object(run_eval, "evaluate_report", side_effect=simulated_calibration):
            self.assertEqual(self.call("calibrate", *flags, "--strict", "--output-json", self.cal), 0, self.log)
        with patch.object(runner, "call_llm", side_effect=generate), patch.object(
                judge_l2, "call_llm", side_effect=judge), patch.object(runner, "run_benchmark", side_effect=wrapped):
            rc = self.call("rsi", "--skill", "wechat-article", "--candidate-file", candidate,
                           "--runner-backend", "openai", "--runner-model", "gpt-test",
                           "--calibration", self.cal, "--output-json", self.out, *flags)
        self.assertEqual(rc, 0, self.log)
        self.assertEqual(order, list("ABBA"))
        result = json.loads(self.out.read_text(encoding="utf-8"))
        self.assertEqual(result["decision"], "REVIEW")
        self.assertEqual(result["delta"], 11)
        self.assertEqual(result["delta_without_best_task"], 11)
        self.assertEqual(result["tasks"]["PACK-04"]["depth_delta"]["S-01"], 1)
        return result

    def test_paired_experiment_and_gate_reject_tampering(self):
        with patch.object(rel, "calibration_text", side_effect=lambda c: c["id"]):
            result = self.simulate_experiment()
            base, trial = result["baseline_runs"], result["candidate_runs"]
            command = ["gate", "--skill", "wechat-article", "--calibration", self.cal,
                       "--output-json", self.out, "--baseline", *base, "--candidate"]
            self.assertEqual(self.call(*command, *trial), 0, self.log)
            self.assertEqual(self.call(*command, trial[0], trial[0]), 2)
            self.assertEqual(self.call(*command, trial[0]), 2)
            folder = self.work / trial[0]
            path = folder / "summary.json"
            original = path.read_text(encoding="utf-8")
            for field in ("protocol_sha256", "runner_timeout_s", "runner_effort", "completed_count"):
                altered = json.loads(original)
                altered[field] = "changed"
                path.write_text(json.dumps(altered), encoding="utf-8")
                self.assertEqual(self.call(*command, *trial), 2, field)
            for field in ("total_score", "verdict", "items"):
                altered = json.loads(original)
                altered["tasks"][0]["eval"][field] = {} if field == "items" else 99
                path.write_text(json.dumps(altered), encoding="utf-8")
                self.assertEqual(self.call(*command, *trial), 2, field)
            path.write_text(original, encoding="utf-8")
            (folder / "answers/PACK-04.md").write_text("changed", encoding="utf-8")
            self.assertEqual(self.call(*command, *trial), 2)
            result = json.loads(self.out.read_text(encoding="utf-8"))
            self.assertEqual(result["decision"], "INVALID")
            self.assertIn("答案文件", result["reasons"][0])


if __name__ == "__main__":
    unittest.main()
