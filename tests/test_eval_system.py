#!/usr/bin/env python3
"""AI Berkshire evals v3 自动化评测系统离线单元测试（0 API 成本）。"""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
EVALS_DIR = REPO_ROOT / "evals"
if str(EVALS_DIR) not in sys.path:
    sys.path.insert(0, str(EVALS_DIR))

import adapters
import checks_l1
import judge_l2
import runner


class TestL1Checks(unittest.TestCase):
    def test_privacy_catches_local_path_and_wechat_career_signal(self):
        text = "# 标题\n\n本地路径 /Users/bob/report.md，我准备第二职业工作到45岁。"
        res = checks_l1.check_r_s01_privacy(text, profile="wechat")
        self.assertEqual(res["status"], "FAIL")
        self.assertGreaterEqual(len(res["findings"]), 2)

        safe = "# 标题\n\n示例路径 /Users/<username>/report.md 与相对路径 reports/demo.md。"
        res_ok = checks_l1.check_r_s01_privacy(safe, profile="deep-research")
        self.assertEqual(res_ok["status"], "PASS")

    def test_links_and_audit_verdict(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rep = root / "demo.md"
            rep.write_text("# 报告\n\n[空]() 与 [缺失](missing.md)\n", encoding="utf-8")
            audit_json = root / "audit.json"
            audit_json.write_text(json.dumps({"verdict": "REVIEW", "fail_count": 0, "pending_count": 2}), encoding="utf-8")
            res = checks_l1.check_r_s02_links_and_audit(rep.read_text(encoding="utf-8"), rep, root, audit_json)
            self.assertEqual(res["status"], "FAIL")
            self.assertEqual(len(res["findings"]), 3)

    def test_cjk_bold_and_broken_table_detected(self):
        broken_table = "| 列1 | 列2 | 列3 |\n|---|---|---|---|\n| 1 | 2 | 3 |\n"
        res_t = checks_l1.check_r_w04_markdown(broken_table)
        self.assertEqual(res_t["status"], "FAIL")

        broken_bold = "这是**“坏例子”**后面，以及**另一句。**紧贴正文。\n"
        res_b = checks_l1.check_r_w04_markdown(broken_bold)
        self.assertEqual(res_b["status"], "FAIL")

        clean = "这是 **“好例子”** 后面，以及 **另一句**。正文正常。\n| 列1 | 列2 |\n|---|---|\n| 1 | 2 |\n"
        res_ok = checks_l1.check_r_w04_markdown(clean)
        self.assertEqual(res_ok["status"], "PASS")

    def test_explicit_math_catches_order_of_magnitude_but_skips_weighted_sum(self):
        bad = "按股价计算市值：510 × 9.11亿 = 464,610亿。"
        self.assertEqual(checks_l1.check_r_d01_explicit_math(bad)["status"], "FAIL")

        good_sum = "期望价值 ≈ 0.25×358.9 + 0.45×164.4 + 0.30×41.2 ≈ 176 美元。"
        self.assertEqual(checks_l1.check_r_d01_explicit_math(good_sum)["status"], "PASS")

        good_mul = "总市值 = 180 × 2.00亿 = 360亿。"
        self.assertEqual(checks_l1.check_r_d01_explicit_math(good_mul)["status"], "PASS")

    def test_completeness_catches_short_or_unclosed_fence(self):
        short_text = "# 标题\n太短\n```python\nx = 1\n"
        res = checks_l1.check_r_s03_completeness(short_text, min_chars=200)
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(len(res["findings"]), 2)


class TestQuoteVerificationAndScoring(unittest.TestCase):
    def test_verify_quote_real_vs_hallucinated(self):
        report = "2026Q3 收入 280.0 亿元（同比 -8.5%），**股份支付薪酬 12.8 亿元**，超过当季经调整利润。"
        self.assertTrue(judge_l2.verify_quote("股份支付薪酬 12.8 亿元，超过当季经调整利润", report))
        self.assertTrue(judge_l2.verify_quote("收入 280.0 亿元...超过当季经调整利润", report))
        self.assertFalse(judge_l2.verify_quote("公司净利润暴涨 300% 创历史新高", report))

    def test_scoring_p0_cap_and_depth_separation(self):
        cfg = judge_l2.load_rubric_config()
        active = judge_l2.active_rubrics_for_profile(cfg["rubrics"], "deep-research", has_anchors=False)
        l1_pass = {k: {"status": "PASS", "findings": []} for k in ("R-S01", "R-S02", "R-S03", "R-D01", "R-W04", "R-W05")}

        # 优秀深研：无 P0/P1 缺陷，深度全 3 分 => 100 分 PASS
        l2_great = {}
        for r in active:
            if r["tier"] == "S":
                l2_great[r["id"]] = {"score": 3, "quote": "q", "quote_verified": True, "reason": "ok"}
            elif "l2" in r["engine"]:
                l2_great[r["id"]] = {"status": "PASS", "quote": "", "quote_verified": False, "reason": "ok"}
        res_great = judge_l2.compute_score(active, cfg["scoring"], l1_pass, l2_great)
        self.assertEqual(res_great["verdict"], "PASS")
        self.assertEqual(res_great["total_score"], 100.0)

        # 平庸及格：无硬伤但深度全 1 分 => 60 + 13.3 = 73.3 分（拉开 26.7 分差距！）
        l2_mediocre = dict(l2_great)
        for r in active:
            if r["tier"] == "S":
                l2_mediocre[r["id"]] = {"score": 1, "quote": "", "quote_verified": False, "reason": "一般"}
        res_med = judge_l2.compute_score(active, cfg["scoring"], l1_pass, l2_mediocre)
        self.assertEqual(res_med["verdict"], "PASS")
        self.assertAlmostEqual(res_med["total_score"], 73.3, places=1)

        # 命中 1 条 P0 硬伤：即使深度全满分，仍强制 REJECT 且封顶 <= 50 分
        l2_p0 = dict(l2_great)
        l2_p0["R-L01"] = {"status": "FAIL", "quote": "必然付现", "quote_verified": True, "reason": "虚假确定性"}
        res_p0 = judge_l2.compute_score(active, cfg["scoring"], l1_pass, l2_p0)
        self.assertEqual(res_p0["verdict"], "REJECT")
        self.assertLessEqual(res_p0["total_score"], 50.0)

        # 命中 2 条 P0 硬伤：封顶 <= 35 分
        l2_p0_2 = dict(l2_p0)
        l2_p0_2["R-D01"] = {"status": "FAIL", "quote": "错10倍", "quote_verified": True, "reason": "数量级错"}
        res_p0_2 = judge_l2.compute_score(active, cfg["scoring"], l1_pass, l2_p0_2)
        self.assertEqual(res_p0_2["verdict"], "REJECT")
        self.assertLessEqual(res_p0_2["total_score"], 35.0)


class TestSandboxAndSchemas(unittest.TestCase):
    def test_rubrics_benchmark_and_calibration_schemas_valid(self):
        rubric_cfg = judge_l2.load_rubric_config()
        ids = [r["id"] for r in rubric_cfg["rubrics"]]
        self.assertEqual(len(ids), 26)
        self.assertEqual(len(ids), len(set(ids)))

        tasks = runner.load_benchmark_tasks("all")
        self.assertEqual(len(tasks), 8)
        for t in tasks:
            if t["track"] == "pack":
                self.assertTrue((EVALS_DIR / "benchmark" / t["packet_file"]).is_file())
            self.assertTrue((REPO_ROOT / "skills" / f"{t['skill']}.md").is_file())

        cal = json.loads((EVALS_DIR / "calibration" / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(len(cal["cases"]), 20)
        for c in cal["cases"]:
            if c["source"] == "fixture":
                self.assertTrue((EVALS_DIR / "calibration" / c["path"]).is_file())
            elif c["source"] == "repo":
                self.assertTrue((REPO_ROOT / c["path"]).is_file())

    def test_sandbox_strips_reports_and_evals_to_prevent_leakage(self):
        tasks = runner.load_benchmark_tasks("pack")
        sb = runner.create_clean_sandbox(REPO_ROOT, tasks[0])
        try:
            self.assertTrue((sb / "skills" / "earnings-review.md").is_file())
            self.assertTrue((sb / "tools" / "financial_rigor.py").is_file())
            self.assertTrue((sb / "packet" / "pack_01_earnings_trap.md").is_file())
            self.assertFalse((sb / "reports").exists())
            self.assertFalse((sb / "evals").exists())
            self.assertFalse((sb / "投资炼丹").exists())
            self.assertFalse((sb / "local").exists())
        finally:
            shutil.rmtree(sb, ignore_errors=True)

    def test_json_extractor_handles_fenced_and_prose(self):
        raw = '下面是评估结果：\n```json\n{"items": {"R-D01": {"status": "PASS"}}}\n```\n结束。'
        obj = adapters.extract_json_object(raw)
        self.assertEqual(obj["items"]["R-D01"]["status"], "PASS")


if __name__ == "__main__":
    unittest.main(verbosity=2)
