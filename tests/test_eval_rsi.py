"""Offline contract tests. The simulated runners below never call a model or change a leaderboard."""
from __future__ import annotations

from contextlib import redirect_stdout, redirect_stderr
import io
from fractions import Fraction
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
    "PACK-13": [8.93, -22.5, -5.6],
    "PACK-14": [21.41, 1.27, 88.92],
    "PACK-15": [66.67, 15, 0.5],
    "PACK-16": [286, 484, 33.33],
}


def calibrated_case(case):
    tiers = {r["id"]: r["tier"] for r in judge_l2.load_rubric_config()["rubrics"]}
    hits = case.get("expected_rubrics", [])
    p0 = [k for k in hits if tiers[k] == "P0"]
    p1 = [k for k in hits if tiers[k] == "P1"]
    return {"id": case["id"], "label": case["label"], "p0_fails": p0, "p1_fails": p1,
            "verdict": "REJECT" if p0 or len(p1) >= 3 else ("REVISE" if p1 else "PASS"),
            "total_score": 30 if p0 else (60 if p1 else 90)}


def appendix(values):
    return "\n```metrics\n" + json.dumps(values) + "\n```\n"


class TestNumbers(unittest.TestCase):
    def test_all_48_results_and_one_field_mutations(self):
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

    def test_threshold_changes_the_conclusion_but_not_the_numeric_score(self):
        task = rsi.suite("investment-checklist")["PACK-15"]
        text = (runner.EVALS_DIR / "benchmark" / task["packet_file"]).read_text(encoding="utf-8")
        yes, no = map(int, re.search(r"赞成票 (\d+) 万、反对票 (\d+) 万", text).groups())
        share = Fraction(yes, yes + no)
        self.assertIn("达到有效表决票数的三分之二即通过", text)
        self.assertTrue(share >= Fraction(2, 3))
        self.assertFalse(share > Fraction(2, 3))
        for claim in ("议案通过", "议案未通过"):
            # The same appendix cannot distinguish >= from >. Keep the rubric on the article.
            self.assertTrue(numeric.verify("PACK-15", claim + appendix(ANSWERS["PACK-15"]))[1]["passed"])
        self.assertIn("议案通过", task["fact_anchors"]["key_facts"][0])

    def test_changing_a_volume_reverses_the_fixed_mix_comparison(self):
        task = rsi.suite("wechat-article")["PACK-16"]
        text = (runner.EVALS_DIR / "benchmark" / task["packet_file"]).read_text(encoding="utf-8")
        for original, source in ((True, text), (False, text.replace("| 30 | 1.65 |", "| 44 | 1.65 |"))):
            rows = [list(map(Fraction, row.split("|")[2:6])) for row in source.splitlines()
                    if row.startswith(("| 度假店 |", "| 商务店 |"))]
            base = sum(r[1] for r in rows) * 10000 / sum(r[0] for r in rows)
            avg = sum(r[3] for r in rows) * 10000 / sum(r[2] for r in rows)
            fixed = sum(r[0] * r[3] / r[2] for r in rows) * 10000 / sum(r[0] for r in rows)
            self.assertEqual(fixed > base, original)
            self.assertEqual((base, fixed), (440, 484 if original else 344))
            values = [round(float(avg), 2), int(fixed), 33.33]
            _, result = numeric.verify("PACK-16", appendix(values))
            self.assertEqual([v["passed"] for v in result["items"]], [original, original, True])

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
        self.assertEqual(sum(t["split"] == "validation" for t in tasks), 8)
        skills = {"investment-research", "earnings-review", "investment-checklist", "wechat-article"}
        self.assertEqual({t["skill"] for t in tasks}, skills)
        for skill in skills:
            splits = [t["split"] for t in tasks if t["skill"] == skill]
            self.assertIn("dev", splits)
            self.assertGreaterEqual(splits.count("validation"), 2)
        packets = set()
        for task in tasks:
            article = (runner.EVALS_DIR / "benchmark" / task["packet_file"]).read_text(encoding="utf-8")
            self.assertNotIn(article, packets)
            packets.add(article)
            self.assertIn(task["cutoff"], article)
            self.assertTrue(task["deep_checkpoints"] and task["fact_anchors"]["key_facts"])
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

    def test_signs_units_and_markdown_boundaries(self):
        for text, excerpt in (("**数据。收入改善**。", "收入改善**"),
                              ("- 2025年收入 23 亿元。", "2025年收入23亿元"),
                              ("> 120 亿元为最少承诺值。", "120亿元为最少承诺值"),
                              ("净利率 100% 或净利率 10%", "净利率10%")):
            self.assertTrue(judge_l2.verify_quote(excerpt, text))
        for text, excerpt in (("两项合计 2 ** 3 亿元", "两项合计23亿元"),
                              ("余额 -$15.5 million，调整后。", "$15.5 million，调整后"),
                              ("余额 -$15.5 million，调整后。", "15.5 million，调整后"),
                              ("净利率＞60%", "净利率…60%"),
                              ("EBITDA增长率 200bp", "EBITDA增长率200")):
            self.assertFalse(judge_l2.verify_quote(excerpt, text))

    def test_no_silent_loss_of_middle_evidence(self):
        text = "甲" * 43000 + "须核查的证据" + "乙" * 23000
        self.assertEqual(judge_l2.full_report(text), text)
        with patch.object(judge_l2, "call_llm") as api, self.assertRaises(adapters.AdapterError):
            judge_l2.evaluate_report("过长的报告" * 17000)
        api.assert_not_called()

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
            return {"text": json.dumps({"winner": winner, "reason": "证据更完整",
                                        "margin": "无" if winner == "平局" else "微弱"})}
        with patch.object(judge_l2, "call_llm", side_effect=ballot):
            self.assertEqual(judge_l2.compare_reports_pairwise("A", "B")["winner"], "SPLIT")

    def test_rejection_for_the_wrong_reason_is_not_a_targeted_hit(self):
        manifest = json.loads(rel.MANIFEST.read_text(encoding="utf-8"))
        rows = [calibrated_case(case) for case in manifest["cases"]]
        summary = {"details": rows, "judge": {"l1_only": False}, "judge_config": {"models": [["agy", "test"]]}}
        bad_rows = [r for r in rows if r["label"] == "bad"]
        bad_rows[0].update(p0_fails=["R-L01"], p1_fails=[], verdict="REJECT", total_score=30)
        status = rel.calibration_status(manifest, summary)
        self.assertEqual(status["missed_cases"], ["BAD-01"])
        self.assertEqual(status["targeted_hits"], 9)
        self.assertTrue(status["passed"])
        bad_rows[1].update(p0_fails=["R-L01"], p1_fails=[], verdict="REJECT", total_score=30)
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
            self.assertEqual(plan["generations"], 24)
            self.assertEqual(self.call(*args), 2)
            self.assertEqual(self.call(*args, "--candidate-file", ROOT / "skills/investment-research-lite.md",
                                       "--runner-model", "gpt-test", "--judge-model", "gemini-test"), 2)
            model.assert_not_called()

    def test_insufficient_calibration(self):
        self.assertEqual(self.call("calibrate", "--l1-only", "--strict", "--limit", "1",
                                   "--output-json", self.cal), 1, self.log)
        data = json.loads(self.cal.read_text(encoding="utf-8"))
        self.assertFalse(data["acceptance"]["passed"])

    def simulate_experiment(self, rounds=2, dispute=False):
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
            elif dispute and kwargs["model"] == "gemini-test":
                data = json.loads(records["text"])
                if "R-D01" in data["items"]:
                    data["items"]["R-D01"].update(status="FAIL", reason="口径矛盾", quote=report[:20])
                    records["text"] = json.dumps(data)
            return records

        order = []

        def wrapped(**kwargs):
            order.append(kwargs["skill_override_dir"].name)
            return generate_for_call(**kwargs)

        def simulated_calibration(report_text, profile, **kwargs):
            self.assertIsNone(kwargs["task_context"])
            self.assertNotIn("note", kwargs)
            row = calibrated_case(expected[report_text])
            for key in ("p0_fails", "p1_fails"):
                row[key] = [{"id": rid} for rid in row[key]]
            return dict(row, depth_score=25, rubric_version="3.3")

        manifest = json.loads(rel.MANIFEST.read_text(encoding="utf-8"))
        expected = {c["id"]: c for c in manifest["cases"]}
        generate_for_call = runner.run_benchmark
        candidate = self.work / "candidate.md"
        candidate.write_text("实验版本标记", encoding="utf-8")
        flags = ["--judge-backend", "agy", "--judge-model", "gemini-test"]
        if dispute:
            flags = ["--judge-panel", "agy:gemini-test,anthropic:claude-test"]
        with patch.object(run_eval, "evaluate_report", side_effect=simulated_calibration):
            self.assertEqual(self.call("calibrate", *flags, "--strict", "--output-json", self.cal), 0, self.log)
        with patch.object(runner, "call_llm", side_effect=generate), patch.object(
                judge_l2, "call_llm", side_effect=judge), patch.object(runner, "run_benchmark", side_effect=wrapped):
            rc = self.call("rsi", "--skill", "wechat-article", "--candidate-file", candidate,
                           "--rounds", rounds,
                           "--runner-backend", "openai", "--runner-model", "gpt-test",
                           "--calibration", self.cal, "--output-json", self.out, *flags)
        self.assertEqual(rc, 1 if dispute else 0, self.log)
        self.assertEqual(order, list("ABBA" * (rounds // 2) + "AB" * (rounds % 2)))
        result = json.loads(self.out.read_text(encoding="utf-8"))
        self.assertEqual(result["decision"], "HOLD" if dispute else "REVIEW")
        self.assertEqual(result["delta"], 11)
        self.assertEqual(result["delta_without_best_task"], 11)
        self.assertEqual(result["tasks"]["PACK-04"]["depth_delta"]["S-01"], 1)
        return result

    def test_gate_binds_all_rounds_order_and_sides_to_one_experiment(self):
        with patch.object(rel, "calibration_text", side_effect=lambda c: c["id"]):
            first = self.simulate_experiment(rounds=3)
            second = self.simulate_experiment(rounds=3)
            a, b = first["baseline_runs"], first["candidate_runs"]
            other = second["candidate_runs"]
            command = ["gate", "--skill", "wechat-article", "--calibration", self.cal,
                       "--output-json", self.out, "--baseline"]
            self.assertEqual(self.call(*command, *a, "--candidate", *b), 0, self.log)
            self.assertEqual(json.loads(self.out.read_text(encoding="utf-8")), first)
            for left, right in ((a, b[::-1]), (a[::-1], b[::-1]), (b, a), (a[:2], b[:2]),
                                (a, other), (a, [b[0], other[1], b[2]])):
                with self.subTest(baseline=left, candidate=right):
                    self.assertEqual(self.call(*command, *left, "--candidate", *right), 2, self.log)
                    self.assertEqual(json.loads(self.out.read_text(encoding="utf-8"))["decision"], "INVALID")
            path = self.work / a[0] / "summary.json"
            summary = json.loads(path.read_text(encoding="utf-8"))
            del summary["rsi_pair"]
            path.write_text(json.dumps(summary), encoding="utf-8")
            self.assertEqual(self.call(*command, *a, "--candidate", *b), 2, self.log)
            self.assertIn("缺少配对记录", self.log)

    def test_gate_rejects_missing_or_inconsistent_panel_disagreements(self):
        with patch.object(rel, "calibration_text", side_effect=lambda c: c["id"]):
            result = self.simulate_experiment(dispute=True)
            trial = result["candidate_runs"]
            command = ["gate", "--skill", "wechat-article", "--calibration", self.cal,
                       "--output-json", self.out, "--baseline", *result["baseline_runs"], "--candidate", *trial]
            self.assertEqual(self.call(*command), 1, self.log)
            path = self.work / trial[0] / "summary.json"
            summary = json.loads(path.read_text(encoding="utf-8"))
            judge = summary["tasks"][0]["eval"]["judge"]
            self.assertIn("R-D01", judge["p0_disputes"])
            del judge["panel_disagreements"]
            path.write_text(json.dumps(summary), encoding="utf-8")
            self.assertEqual(self.call(*command), 2, self.log)
            judge["panel_disagreements"] = []
            path.write_text(json.dumps(summary), encoding="utf-8")
            self.assertEqual(self.call(*command), 2, self.log)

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
