#!/usr/bin/env python3
"""One local/CI entry point. No credentials or model endpoints needed."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

import forecast
import forecast_panel
import meta_eval
import numeric
import runner
import run_eval
from reliability import ROOT, benchmark_hash


def regressions(scores, known):
    """Keep each correct prediction. Do not let aggregate gains hide a new error."""
    return {bad for engine in scores.values() for split in engine.values()
            for kind in ("missed", "false_positives") for bad in split[kind]
            if bad not in known[kind]}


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
    metrics = meta_eval.evaluate()
    (out / "verification.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    reference = json.loads((meta_eval.DATA / "reference.json").read_text(encoding="utf-8"))
    failures = regressions(metrics, reference["known_errors"])
    historical = forecast.pilot()
    (out / "forecast.json").write_text(
        json.dumps(historical, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    panels = {name: forecast_panel.replay(name) for name in ("panel50", "multi")}
    for name, record in panels.items():
        (out / f"forecast-{name}.json").write_text(
            json.dumps(record, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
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
                new_errors=sorted(failures),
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
    report += "\n### 评测器回归（阳性为报错）\n\n| 引擎 | 集合 | TP | TN | FP | FN | 精确率 | 召回率 | F1 |\n"
    report += "|---|---|---:|---:|---:|---:|---:|---:|---:|\n"
    for name, engine in metrics.items():
        for split, row in engine.items():
            scores = ["—" if row[key] is None else f"{row[key]:.1%}" for key in ("precision", "recall", "f1")]
            fields = [name, split] + [str(row[key]) for key in ("tp", "tn", "fp", "fn")] + scores
            report += "| " + " | ".join(fields) + " |\n"
    all_errors = [eid for engine in metrics.values() for split in engine.values()
                  for kind in ("missed", "false_positives") for eid in split[kind]]
    report += "\n现存误判 ID " + (", ".join(sorted(all_errors)) or "无") + "。\n"
    if all_errors:
        report += "\n仍有已知漏检或误报，需人工复核。离线通过不能批准自动放行或否决。\n"
    report += "\n新误判 ID " + (", ".join(sorted(failures)) or "无") + "。分组及全部误判见 verification.json。\n"
    report += "\n### 十年归母利润试跑复算（固定答卷与选票）\n\n"
    report += "| 组别 | 预测 /45 | VR /75 | 总分 /100 | 80% 区间内 | 盈亏方向错 | 一半到两倍内 |\n"
    report += "|---|---:|---:|---:|---:|---:|---:|\n"
    for group, g in historical["groups"].items():
        report += (f"| {group} | {g['forecast45']:.2f} | {g['vr']:.2f} | {g['total']:.2f} | "
                   f"{g['hits']}/{g['n']} | {g['sign_errors']} | {g['within_factor_two']}/{g['n']} |\n")
    report += "\n只复算公开历史答卷。逐家公司原币误差及基线见 forecast.json。\n"
    report += "\n### 十年利润数值回放（公司等权，固定答卷对比年增 5% 基线）\n\n"
    report += "| 题组 | 公司 | 题数 | 基线标准化绝对误差 | 试跑误差 | 倍数命中 | 方向错误 | 80% 区间覆盖 | 转亏识别（题） |\n"
    report += "|---|---:|---:|---:|---:|---:|---:|---:|---:|\n"
    for name, panel in panels.items():
        for split, group in panel["groups"].items():
            b, c = group["baseline"], group["candidate"]
            flips = group["transitions"]["profit_to_loss"]
            report += (f"| {name} {split} | {group['firms']} | {group['n']} | {b['scaled_abs_error']:.3f} | "
                       f"{c['scaled_abs_error']:.3f} | {c['factor_two_rate']:.1%} | {c['sign_error_rate']:.1%} | "
                       f"{c['coverage']:.1%} | {flips['candidate']['predicted_losses']}/{flips['n']} |\n")
    report += "\n公开试跑只作诊断。多窗口包含重复公司，转亏识别按题计数。详细数据见 forecast-panel50.json 和 forecast-multi.json。\n"
    (out / "summary.md").write_text(report, encoding="utf-8")
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(report)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
