"""Offline CLI coverage for the anonymous ten-year forecast workflow."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import forecast
import run_eval


class ForecastWorkflowTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.answers = forecast.DATA / "pilot_answers.json"
        self.ballots = forecast.DATA / "pilot_ballots.json"

    def cli(self, name, *args, code=0):
        output = self.root / name
        log = StringIO()
        with redirect_stdout(log), redirect_stderr(log):
            status = run_eval.main(["forecast", *map(str, args), "--output-json", str(output)])
        self.assertIn(status, code if isinstance(code, tuple) else (code,), log.getvalue())
        self.assertEqual(output.exists(), status != 2)
        return output

    def assert_anonymous(self, text):
        self.assertNotRegex(text, r"https?://|(?<![\d.])20\d\d(?!\d)")
        for row in forecast.cases().values():
            self.assertNotIn(row["company"], text)
            self.assertNotIn(row["ticker"], text)

    def test_export_with_inputs_only(self):
        (self.root / "inputs.json").write_bytes((forecast.DATA / "inputs.json").read_bytes())
        with patch.object(forecast, "DATA", self.root):
            path = self.cli("export.json", "export", "--split", "all")
        self.assert_anonymous(path.read_text(encoding="utf-8"))
        packets = forecast.read(path)["packets"]
        self.assertEqual(set(packets), set(forecast.cases()))
        for packet in packets.values():
            self.assertEqual(set(packet), {"sector", "evidence", "t_minus_1_profit",
                                           "t_minus_1_revenue", "t_profit", "t_revenue"})
            self.assertEqual(packet["t_revenue"], 100)

    def test_baselines_import_and_replay(self):
        for name in ("flat", "growth5"):
            base = self.cli(name, "run", "--split", "all", "--baseline", name)
            record = forecast.replay(forecast.read(base))
            self.assertEqual(len(record["scores"]), 12)
            self.assertIsNone(record["groups"]["all"]["total"])
        pilot = self.cli("pilot", "run", "--split", "all", "--answers", self.answers,
                         "--ballots", self.ballots)
        result = forecast.replay(forecast.read(pilot))
        self.assertEqual([result["groups"][k]["n"] for k in ("all", "dev", "validation")], [12, 6, 6])
        self.assertTrue(all(row["total"] is not None for row in result["scores"].values()))
        comparison = self.cli("paired", "compare", "--base", base, "--candidate", pilot, code=(0, 1))
        self.assertEqual(set(forecast.read(comparison)["paired"]), set(result["scores"]))
        result["scores"]["H01"]["forecast45"] += 1
        pilot.write_text(forecast.canonical(result), encoding="utf-8")
        self.cli("tampered", "compare", "--base", base, "--candidate", pilot, code=2)
        del result["answers"]["H01"]
        pilot.write_text(forecast.canonical(result["answers"]), encoding="utf-8")
        self.cli("missing", "run", "--split", "all", "--answers", pilot, code=2)

    def test_model_boundary_and_judging_order(self):
        method = self.root / "method.txt"
        method.write_text("独立估算", encoding="utf-8")
        args = ("run", "--method-file", method, "--runner-backend", "codex", "--runner-model", "gpt-5")
        answers, ballots = map(forecast.read, (self.answers, self.ballots))
        packets = {k: forecast.packet(v) for k, v in forecast.cases("dev").items()}
        calls = []
        original_open = Path.open

        def guarded_open(path, *args, **kwargs):
            self.assertFalse(path.name.startswith("pilot_"), path)
            if path.name == "outcomes.json":
                self.assertCountEqual(calls, [(b, k) for b in ("codex", "claude") for k in packets])
            return original_open(path, *args, **kwargs)

        def respond(**kw):
            self.assertIs(kw["allow_tools"], False)
            self.assertFalse(list(kw["cwd"].iterdir()))
            self.assert_anonymous(kw["system_prompt"] + kw["prompt"])
            for answer in answers.values():
                self.assertNotIn(answer["thesis"], kw["system_prompt"])
            data = forecast.loads(kw["prompt"])
            key = next(k for k, p in packets.items() if p == data["packet"])
            calls.append((kw["backend"], key))
            if kw["backend"] == "codex":
                self.assertEqual(data, {"packet": packets[key], "method": "独立估算"})
                return {"text": forecast.canonical(answers[key])}
            self.assertEqual(data, {"packet": packets[key], "answer": answers[key]})
            return {"text": forecast.canonical(ballots[key])}

        with patch.object(forecast.adapters, "call_llm", side_effect=respond) as model:
            self.cli("invalid", *args, "--judge-backend", "codex", "--judge-model", "gpt-4.1", code=2)
            model.assert_not_called()
            with patch.object(Path, "open", guarded_open):
                self.cli("judged", *args, "--judge-backend", "claude", "--judge-model", "claude-sonnet-4")
            self.assertEqual(model.call_count, 2 * len(packets))


if __name__ == "__main__":
    unittest.main()
