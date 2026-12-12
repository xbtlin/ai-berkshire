#!/usr/bin/env python3
"""One local/CI entry point. No credentials or model endpoints needed."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

import numeric
import runner
import run_eval
from reliability import ROOT, benchmark_hash


def main():
    os.chdir(ROOT)
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    results = unittest.TextTestRunner(verbosity=1).run(suite)
    if not results.wasSuccessful() or not results.testsRun:
        return 1
    if run_eval.main(["audit", "--split", "all"]):
        return 1
    out = runner.RUNS_DIR / "offline"
    out.mkdir(parents=True, exist_ok=True)
    record = out / "calibration.json"
    if run_eval.main(["calibrate", "--l1-only", "--strict", "--output-json", str(record)]):
        return 1
    cal = json.loads(record.read_text(encoding="utf-8"))
    # Intentionally incomplete articles must be rejected by every profile.
    smoke = runner.run_benchmark("offline-smoke", runner_backend="mock", judge_backend="mock",
                                 track="pack", update_leaderboard=False)
    if (not smoke["tasks"] or smoke["completed_count"] != len(numeric.CHECKS)
            or any("R-S03" not in {e["id"] for e in t["eval"]["p0_fails"]}
                   or t["eval"]["verdict"] != "REJECT" for t in smoke["tasks"])):
        print("模拟残缺报告未被正确拦截", file=sys.stderr)
        return 1
    audit = sum(len(json.loads((runner.EVALS_DIR / f"audit-{split}.json").read_text(encoding="utf-8")))
                for split in ("dev", "validation"))
    counts = {
        "unit_tests": results.testsRun, "audit_cases": audit,
        "numeric_fields": sum(map(len, numeric.CHECKS.values())),
        "mock_rejected": smoke["reject_count"], "pack_count": smoke["task_count"],
        "good_passed": cal["good_passed"], "good_total": cal["good_total"],
        "bad_flagged": cal["bad_flagged_reject_or_revise"], "bad_total": cal["bad_total"],
    }
    data = dict(counts, mode="offline", protocol_sha256=benchmark_hash(),
                commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip())
    (out / "summary.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    report = """## 离线投研回归

| 检查 | 结果 |
|---|---:|
| 单元测试 | {unit_tests} 项通过 |
| 数据审计 | {audit_cases} 例通过 |
| 模拟残缺输出被拒 | {mock_rejected}/{pack_count} |
| 独立数值参考 | {numeric_fields} 项 |
| 历史好样本通过 L1 | {good_passed}/{good_total} |
| 历史坏样本被 L1 标记 | {bad_flagged}/{bad_total} |

本次只验证确定性规则和评测流程。未运行真实模型，不能据此批准技能版本。
""".format(**counts)
    (out / "summary.md").write_text(report, encoding="utf-8")
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
