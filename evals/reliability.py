"""Provenance and calibration policy shared by the CLI, runner and paired gate."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MANIFEST = HERE / "calibration" / "manifest.json"


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fingerprint(files):
    pairs = [(p.relative_to(ROOT).as_posix(), hashlib.sha256(p.read_bytes()).hexdigest())
             for p in sorted(files)]
    return sha(json.dumps(pairs))


def judge_hash():
    return fingerprint([HERE / name for name in ("adapters.py", "checks_l1.py", "judge_l2.py",
                                                  "reliability.py", "run_eval.py")]
                       + list((HERE / "rubrics").glob("*.json")))


def benchmark_hash():
    # Do not include the treatment (the tested skill) in the fixed protocol hash.
    files = [HERE / name for name in ("runner.py", "numeric.py", "rsi.py", "benchmark/tasks.json")]
    files += list((HERE / "benchmark/packets").glob("*.md"))
    files += [ROOT / "AGENTS.md", ROOT / "CLAUDE.md"]
    files += sorted((ROOT / "tools").glob("*.py"))
    return sha(judge_hash() + fingerprint(files))


def judge_config(backend, model, panel, effort, timeout):
    return {"models": [[b, m or "default"] for b, m in panel or [(backend, model)]],
            "effort": effort, "timeout_s": timeout, "sha256": judge_hash()}


def calibration_text(case):
    if case["source"] == "fixture":
        return (MANIFEST.parent / case["path"]).read_text(encoding="utf-8")
    if case["source"] == "git":
        try:
            return subprocess.run(
                ["git", "-C", str(ROOT), "show", f"{case['commit']}:{case['path']}"],
                capture_output=True, text=True, encoding="utf-8", check=True,
            ).stdout
        except subprocess.CalledProcessError as exc:
            raise ValueError(f"{case['id']} 缺少历史样本，请检查 Git 历史（浅克隆可用 git fetch --unshallow）") from exc
    return (ROOT / case["path"]).read_text(encoding="utf-8")


def calibration_hash(manifest, texts):
    return sha(json.dumps(manifest, sort_keys=True) + "".join(sha(t) for t in texts))


def validate_cases(cases, texts):
    # Run before sending anything to a judge, including when using a custom manifest.
    seen = {}
    if not cases or len(cases) != len(texts):
        raise ValueError("校准样本为空或 ID 重复")
    for case in cases:
        cid = case["id"]
        key = sha(" ".join(texts[cid].split()))
        if not texts[cid].strip() or key in seen:
            raise ValueError(f"{cid} 正文为空或与 {seen.get(key)} 重复")
        seen[key] = cid
        if case["label"] not in ("good", "bad") or (case["label"] == "bad" and not case.get("expected_rubrics")):
            raise ValueError(f"{cid} 缺少有效校准标签")


def verdict_for(scoring, total, p0, p1, table_broken=False):
    """Same decision boundary for full grading and stored calibration records."""
    if p0 or p1 >= 3:
        return "REJECT"
    if total >= scoring["pass_min_score"] and p1 <= scoring["pass_max_p1_fails"] and not table_broken:
        return "PASS"
    return "REVISE"


def calibration_status(manifest, summary):
    """Recompute acceptance from case IDs, labels and hits, never from headline recall."""
    cases = {c["id"]: c for c in manifest["cases"]}
    rows = summary["details"]
    errors = []
    if (not cases or len(cases) != len(manifest["cases"]) or len(rows) != len(cases)
            or {r["id"] for r in rows} != set(cases)):
        errors.append("校准集不完整或 ID 重复")
    good, bad, misses = [], [], []
    matched = annotated = reported = 0
    matrix = {label: dict.fromkeys(("PASS", "REVISE", "REJECT"), 0) for label in ("good", "bad")}
    rubric = json.loads((HERE / "rubrics/core.json").read_text(encoding="utf-8"))
    tiers = {r["id"]: r["tier"] for r in rubric["rubrics"]}
    scoring = rubric["scoring"]
    l1 = summary["judge"]["l1_only"]
    for row in rows:
        ref = cases[row["id"]]
        if row["label"] != ref["label"] or row["verdict"] not in ("PASS", "REVISE", "REJECT"):
            errors.append(f"{row['id']} 标签或裁决异常")
            continue
        matrix[ref["label"]][row["verdict"]] += 1
        if row["p0_fails"] and row["verdict"] != "REJECT":
            errors.append(f"{row['id']} P0 与裁决矛盾")
        for tier in ("P0", "P1"):
            labels = row[tier.lower() + "_fails"]
            if len(set(labels)) != len(labels) or any(tiers.get(k) != tier for k in labels):
                errors.append(f"{row['id']} 评分项重复、未知或级别不符")
        if not l1 and (type(row["total_score"]) not in (int, float) or not 0 <= row["total_score"] <= 100):
            raise ValueError("校准分数无效")
        if not l1:
            score, p0, p1 = row["total_score"], len(row["p0_fails"]), len(row["p1_fails"])
            broken = row.get("table_broken", False)
            if (type(broken) is not bool or (broken and "R-W04" not in row["p1_fails"])
                    or row["verdict"] != verdict_for(scoring, score, p0, p1, broken)
                    or (p0 and score > scoring["p0_one_cap" if p0 == 1 else "p0_multi_cap"])):
                errors.append(f"{row['id']} 分数、缺陷数量与裁决矛盾")
        if ref["label"] == "good":
            good.append(row)
            continue
        bad.append(row)
        hits = set(row["p0_fails"] + row["p1_fails"])
        expected = set(ref["expected_rubrics"])
        matched += len(hits & expected)
        annotated += len(expected)
        reported += len(hits)
        if not hits.intersection(expected) or row["verdict"] == "PASS":
            misses.append(row["id"])
        if l1 and not set(ref.get("required_l1_hits", [])).issubset(hits):
            errors.append(f"{row['id']} 漏检确定性缺陷")
    if not good or not bad:
        errors.append("需要正反两类校准样本")
    elif l1:
        if any(r["verdict"] != "PASS" for r in good):
            errors.append("好样本未通过离线校验")
    else:
        bar = manifest["acceptance_bar"]
        caught = sum(r["verdict"] != "PASS" for r in bad)
        rejected = sum(r["verdict"] == "REJECT" for r in good)
        separation = (sum(r["total_score"] for r in good) / len(good)
                      - sum(r["total_score"] for r in bad) / len(bad))
        if matrix["good"]["PASS"] * 100 < bar.get("min_good_pass_pct", 80) * len(good):
            errors.append("好样本直接通过率不足")
        if not annotated or matched * 100 < bar.get("min_label_recall_pct", 75) * annotated:
            errors.append("逐项预标缺陷召回不足")
        # Labels are incomplete. This guards against blanket FAIL, not an estimate of precision.
        if not reported or matched * 100 < bar.get("min_target_share_pct", 30) * reported:
            errors.append("预标项占报告缺陷比例过低，请复核是否过度报错")
        if caught * 100 < bar["min_bad_recall_pct"] * len(bad):
            errors.append("劣质拦截率不足")
        if rejected * 100 > bar["max_good_fp_pct"] * len(good):
            errors.append("好报告误杀率过高")
        if separation + 1e-9 < bar["min_score_separation"]:
            errors.append("均分差不足")
        if 100 * (len(bad) - len(misses)) < bar["min_expected_hit_pct"] * len(bad):
            errors.append("预标缺陷命中率不足")
        if any(b == "mock" or m == "default" for b, m in summary["judge_config"]["models"]):
            errors.append("正式校准需要明确的真实裁判型号")
    return {"passed": not errors, "scope": "offline" if l1 else "judge", "errors": errors,
            "targeted_hits": len(bad) - len(misses), "bad_count": len(bad),
            "missed_cases": misses, "matrix": matrix, "label_counts": {
                "matched": matched, "annotated": annotated, "reported_on_bad": reported}}


def require_calibration(path, config):
    summary = json.loads(Path(path).read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    texts = {c["id"]: calibration_text(c) for c in manifest["cases"]}
    validate_cases(manifest["cases"], texts)
    expected = calibration_hash(manifest, texts.values())
    if (summary.get("judge_config") != config or summary.get("calibration_sha256") != expected
            or summary["judge"]["l1_only"] or not summary.get("blind_no_note_leakage")):
        raise ValueError("校准记录不匹配，请用本版完整样本、相同模型与参数重新校准")
    status = calibration_status(manifest, summary)
    if not status["passed"]:
        raise ValueError("裁判未通过校准：" + "、".join(status["errors"]))
    return status
