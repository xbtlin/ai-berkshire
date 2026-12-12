"""Adversarial paired-run checks, entirely offline."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))

import judge_l2
import numeric
import reliability as rel
import rsi
import runner


class TestStability(unittest.TestCase):
    tasks = {"A": {"split": "dev"}, "B": {"split": "validation"}}

    @staticmethod
    def pair(*deltas):
        def scores(changes):
            return {tid: {"score": 70 + change, "verdict": "PASS", "p0": [],
                          "numeric_errors": [], "disputes": []}
                    for tid, change in zip("ABC", changes)}

        return scores([0] * len(deltas)), scores(deltas)

    def test_validation_must_win_a_strict_majority_of_rounds(self):
        # Dev always wins. One favorable validation round masks the ties or losses.
        for changes in ((-1, -1, 3), (0, 4), (-1, 5)):
            with self.subTest(changes=changes):
                result = rsi.decide(self.tasks, [self.pair(4, v) for v in changes])
                self.assertEqual(result["decision"], "HOLD")
                self.assertGreaterEqual(result["delta"], 2)
                self.assertGreater(result["split_delta"]["validation"], 0)
                self.assertEqual(result["validation_round_deltas"], list(changes))
                self.assertTrue(all(v > 0 for v in result["round_deltas"]))

    def test_validation_vote_is_one_mean_per_round(self):
        tasks = dict(self.tasks, C={"split": "validation"})
        result = rsi.decide(tasks, [self.pair(3, -1, 5), self.pair(3, 5, -1)])
        self.assertEqual(result["validation_round_deltas"], [2, 2])
        self.assertEqual(result["decision"], "REVIEW")

    def test_single_outlier_cannot_mask_losses(self):
        for rest, decision in ((-1, "HOLD"), (0, "REVIEW"), (-6, "BLOCK")):
            result = rsi.decide(self.tasks, [self.pair(rest, 10)] * 2)
            self.assertEqual(result["delta_without_best_task"], rest)
            self.assertEqual(result["decision"], decision)

    def test_identical_text_in_different_rounds_exposes_judge_drift(self):
        pairs = [self.pair(4, 5), self.pair(3, 4)]
        digest = rel.sha("同一报告")
        pairs[0][0]["B"]["body_sha256"] = pairs[1][1]["B"]["body_sha256"] = digest
        report = rsi.decide(self.tasks, pairs)
        self.assertEqual(report["decision"], "HOLD")
        rows = report["tasks"]["B"]["score_conflicts"][digest]
        self.assertEqual([(r["side"], r["round"], r["score"]) for r in rows],
                         [("baseline", 1, 70), ("candidate", 2, 74)])
        pairs[1][1]["B"]["numeric_errors"] = ["cash"]
        self.assertEqual(rsi.decide(self.tasks, pairs)["decision"], "BLOCK")

    def test_identical_text_and_stable_scores_are_not_a_conflict(self):
        pairs = [self.pair(0, 5), self.pair(0, 5)]
        for a, b in pairs:
            a["A"]["body_sha256"] = b["A"]["body_sha256"] = rel.sha("未改正文")
        report = rsi.decide(self.tasks, pairs)
        self.assertEqual(report["decision"], "REVIEW")
        self.assertEqual(report["tasks"]["A"]["score_conflicts"], {})

    def test_replay_hashes_the_article_without_the_metrics_footer(self):
        task = runner.load_benchmark_tasks("pack", ["PACK-01"])[0]
        body = "基准日期 2026-01-01 数据来源为公司年报。" * 50
        ev = judge_l2.evaluate_report(body, profile=task["profile"], fact_anchors=task["fact_anchors"],
                                      judge_backend="mock")
        for footer in ("[6.1, -11.30, 133.33]", "[6.10,-11.3,133.330]"):
            raw = body + "\n```metrics\n" + footer + "\n```"
            record = {"eval": dict(ev, exec_status="OK"), "exec_status": "OK",
                      "answer_sha256": rel.sha(raw), "judge_clipped": False,
                      "numeric": numeric.verify(task["id"], raw)[1]}
            actual, numbers = rsi._score(task, record, raw)
            self.assertTrue(numbers["passed"])
            self.assertEqual(actual["body_sha256"], rel.sha(body))
