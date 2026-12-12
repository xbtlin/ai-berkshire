"""Run both budgets end to end with a local adapter double and guarded outcome files."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from io import StringIO
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import forecast as f
import forecast_judge as judge
import forecast_panel as panel
import forecast_sampling as sampling
import forecast_tiers as tiers
import run_eval


LIVE = ("--live", "--runner-backend", "codex", "--runner-model", "gpt-5",
        "--judge-backend", "claude", "--judge-model", "claude-sonnet-4")
THESIS = ("依照题内的经营证据[D1]，假设需求增速保持稳定，订单增加提升产能利用率，"
          "但新增投入会增加折旧。根据第二条证据[D2]，若竞争加剧迫使公司降价，"
          "新增产量可能无法覆盖成本。若连续两年利润率下降超过三个点，应下调利润率假设并重新评估。")


class TestForecastTiers(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "out.json"
        self.rows = panel.inputs()
        self.daily = sampling.select(self.rows, 4)

    def cli(self, *args, code=0):
        self.path.unlink(missing_ok=True)
        log = StringIO()
        with redirect_stderr(log), redirect_stdout(log):
            status = run_eval.main(["forecast", *args, "--output-json", str(self.path)])
        self.assertEqual(status, code, log.getvalue())
        self.assertEqual(self.path.exists(), code != 2)
        return f.read(self.path) if self.path.exists() else None

    def compare(self, base, candidate, *, code):
        a, b = (self.path.with_name(name) for name in ("base.json", "candidate.json"))
        a.write_text(f.canonical(base), encoding="utf-8")
        b.write_text(f.canonical(candidate), encoding="utf-8")
        return self.cli("compare", "--base", str(a), "--candidate", str(b), code=code)

    def test_plans_and_offline_never_call_models(self):
        with patch.object(f.adapters, "call_llm", side_effect=AssertionError):
            for tier, args, expected, maximum in (("daily", ("--round", "4"), 7, 8), ("full", (), 100, 150)):
                with patch.object(panel, "outcomes", side_effect=AssertionError):
                    plan = self.cli(tier, *args, "--plan")
                self.assertNotIn("comparison", plan)
                self.assertEqual(plan["live_budget"]["expected"], expected)
                self.assertEqual(plan["live_budget"]["max_with_retries"], maximum)
                offline = self.cli(tier, *args)
                self.assertEqual(plan["questions"], offline["questions"])
                self.assertEqual([r["usage"]["calls"] for r in (plan, offline)], [0, 0])
                self.assertIsNone(offline["comparison"]["total"])
                self.assertFalse(offline["automatic_promotion"])
                self.cli(tier, *args, *LIVE, "--max-calls", str(expected - 1), code=2)
            self.cli("daily", "--round", "0", code=2)
            self.cli("daily", "--plan", "--max-calls", "5", code=2)
            self.cli("daily", "--runner-model", "gpt-5", code=2)

    def test_24_plans_rotate_review_without_touching_anchors_or_labels(self):
        reviews = set()
        with patch.object(panel, "inputs", return_value=self.rows), \
                patch.object(panel, "outcomes", side_effect=AssertionError), \
                patch.object(f.adapters, "call_llm", side_effect=AssertionError):
            for i in range(1, 25):
                plan = self.cli("daily", "--round", str(i), "--plan")
                qid, = plan["review_questions"]
                self.assertIn(qid, plan["questions"][2:])
                reviews.add(qid)
        self.assertEqual(len(reviews), 23)

    def live(self, tier, *args, bad_votes=0, code=0):
        daily = tier == "daily"
        rows = self.daily if daily else self.rows
        rich = [] if daily else list(rows)
        packet_ids = {f.canonical(f.packet(row)): k for k, row in rows.items()}
        sent, voted, labels = {}, [], []
        original = Path.open

        def guard(path, *a, **kw):
            self.assertNotEqual(path.name, "trial.json")
            if "outcomes" in path.name:
                self.assertEqual(code, 0, "opened labels on a failed vote")
                self.assertEqual(set(sent), set(rows))
                self.assertCountEqual(voted, rich)
                labels.append(path.name)
            return original(path, *a, **kw)

        def respond(**kw):
            nonlocal bad_votes
            self.assertIs(kw["allow_tools"], False)
            self.assertFalse(list(kw["cwd"].iterdir()))
            data = f.loads(kw["prompt"])
            key = packet_ids[f.canonical(data["packet"])]
            self.assertNotIn(key, kw["prompt"])
            if kw["backend"] == "codex":
                self.assertEqual(set(data), {"packet", "method"})
                self.assertFalse(voted)
                self.assertNotIn(key, sent)
                answer = f.naive(data["packet"], "flat")
                answer["thesis"] = THESIS
                if kw["system_prompt"] == tiers.SHORT:
                    self.assertTrue(daily)
                    answer = panel.predictions({"answers": {key: answer}})[key]
                elif daily:
                    rich.append(key)
                sent[key] = answer
                return {"text": f.canonical(answer), "usage": {} if daily else {"total_tokens": 9}}
            self.assertEqual(kw["backend"], "claude")
            self.assertEqual(set(sent), set(rows), "judging started before all answers")
            self.assertEqual(data, {"packet": f.packet(rows[key]), "answer": sent[key]})
            if bad_votes:
                bad_votes -= 1
                return {"text": '{"items":{}}'}
            voted.append(key)
            ballot = {"items": {item: dict(score=2, reason="有假设但证据不足", quote=THESIS[-25:])
                                for item in judge.RUBRIC}}
            return {"text": f.canonical(ballot), "usage": {"input_tokens": 5, "output_tokens": 2,
                                                          "cache_read_input_tokens": 3}}

        opts = ("--round", "4") if daily else ()
        with patch.object(f.adapters, "call_llm", side_effect=respond) as model, \
                patch.object(tiers.shutil, "which", return_value="/stub"), patch.object(Path, "open", guard):
            result = self.cli(tier, *opts, *LIVE, *args, code=code)
        if code != 2:
            self.assertTrue(labels)
            self.assertEqual(result["usage"]["calls"], model.call_count)
            self.assertEqual(result["questions"], list(rows))
            self.assertEqual(len(rich), 1 if daily else 50)
            self.assertCountEqual(result["review_questions"], rich)
        return result, model.call_count

    def test_daily_one_review_and_unreported_tokens(self):
        result, calls = self.live("daily")
        self.assertEqual((result["round"], calls), (4, 7))
        self.assertEqual(result["usage"]["calls_with_usage"], 1)
        self.assertIsNone(result["usage"]["reported_tokens"])
        comparison = result["comparison"]
        self.assertIsNone(comparison["total"])
        self.assertEqual(list(comparison["reviewed"]), result["review_questions"])
        self.assertEqual(set(comparison["answers"]), set(self.daily))
        self.assertEqual(comparison["decision"], "HOLD")

    def test_full_live_record_replays_and_rejects_tampering(self):
        result, calls = self.live("full")
        self.assertEqual(calls, 100)
        self.assertEqual(result["usage"]["reported_tokens"], 950)
        self.assertEqual(len(f.replay(result["record"])["scores"]), 50)
        result["record"]["answers"][result["questions"][0]]["p50"]["profit"] += 1
        with self.assertRaises(ValueError):
            f.replay(result["record"])

    def test_daily_compare_requires_paired_inputs(self):
        a, _ = self.live("daily")
        b, _ = self.live("daily")
        compared = tiers.compare_daily(a, b)
        self.assertEqual(compared["decision"], "HOLD")
        self.assertEqual(compared["groups"]["dev"]["delta"]["scaled_abs_error"], 0)
        b["round"] += 1
        with self.assertRaises(ValueError):
            tiers.compare_daily(a, b)
        b["round"] -= 1
        b["comparison"]["answers"][b["questions"][0]]["p90"] += 1
        with self.assertRaises(ValueError):
            tiers.compare_daily(a, b)

    def test_daily_compare_checks_complete_submission_and_recomputed_score(self):
        a, _ = self.live("daily")
        key, = a["review_questions"]
        self.assertEqual(self.compare(a, a, code=1)["decision"], "HOLD")
        b = deepcopy(a)
        ballot = b["comparison"]["ballots"][key]
        for item in ballot["items"].values():
            item["score"] = 5
        ballot.update(depth=15, logic=10)
        self.compare(a, b, code=2)
        # Even if the enclosing digest is refreshed, the stored score must replay.
        del b["run_sha256"]
        b["run_sha256"] = f.digest(b)
        self.compare(a, b, code=2)
        b = deepcopy(a)
        b["comparison"]["answers"][key]["facts"]["prior_margin_pct"] += 2
        self.compare(a, b, code=2)
        b = deepcopy(a)
        b["comparison"]["method"]["method_sha256"] = f.digest("different method")
        self.compare(a, b, code=2)

    def test_full_compare_checks_tier_budget_and_protocol(self):
        a, _ = self.live("full")
        self.assertEqual(self.compare(a, a, code=1)["decision"], "HOLD")
        for option, value in (("--max-calls", "100"), ("--jobs", "1"), ("--timeout", "60")):
            with self.subTest(option=option):
                b, _ = self.live("full", option, value)
                self.compare(a, b, code=2)
        b = deepcopy(a)
        b["record"]["sha256"] = f.digest("different protocol")
        del b["run_sha256"]
        b["run_sha256"] = f.digest(b)
        self.compare(a, b, code=2)
        self.compare(a, a["record"], code=2)
        self.compare(a, self.cli("full"), code=2)
        self.assertEqual(self.compare(a["record"], a["record"], code=1)["decision"], "HOLD")

    def test_compare_rejects_non_object_json_as_invalid(self):
        self.compare([], {}, code=2)
        self.compare({}, None, code=2)

    def test_unusable_backend_or_output_fails_before_generation(self):
        with patch.object(f.adapters, "call_llm", side_effect=AssertionError), \
                patch.dict(tiers.os.environ, {}, clear=True), redirect_stderr(StringIO()):
            with patch.object(tiers.shutil, "which", return_value=None):
                self.cli("full", *LIVE, code=2)
            with patch.object(tiers.shutil, "which", return_value="/stub"):
                self.cli("full", *LIVE, "--judge-backend", "anthropic", code=2)
                self.cli("full", *LIVE, "--runner-backend", "openai", code=2)
                self.assertEqual(run_eval.main(["forecast", "full", *LIVE, "--output-json",
                                                str(self.path.parent)]), 2)
                self.path.write_text('{"mode":"live"}')
                for option in (["--plan"], [], LIVE):
                    self.assertEqual(run_eval.main(["forecast", "full", *option,
                                                    "--output-json", str(self.path)]), 2)
                    self.assertEqual(self.path.read_text(), '{"mode":"live"}')

    def test_failed_judge_preserves_unscored_predictions(self):
        self.live("daily", bad_votes=2, code=2)
        partial, = self.path.parent.glob("*.partial.json")
        saved = f.read(partial)
        self.assertEqual(saved["decision"], "INVALID")
        self.assertEqual(set(saved["answers"]), set(self.daily))
        self.assertNotIn("comparison", saved)
        self.compare(saved, saved, code=2)

    def test_vote_retry_charges_budget_and_fails_closed(self):
        self.assertEqual(self.live("daily", bad_votes=1)[1], 8)
        self.assertEqual(self.live("daily", "--max-calls", "7", bad_votes=1, code=2)[1], 7)
        self.assertEqual(self.live("daily", bad_votes=2, code=2)[1], 8)
