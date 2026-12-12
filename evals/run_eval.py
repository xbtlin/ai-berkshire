#!/usr/bin/env python3
"""AI Berkshire 自动化评测统一 CLI（v3.3）。

子命令：
  check <report.md>        单篇报告质检（L1 确定性检查 + L2 三组并行大模型裁判，支持跨家族面板）
  calibrate                在真实 Git 历史正反校准集上盲测校验裁判拦截率、误杀率与区分度（严格零 note 泄露）
  run                      在防作弊隔离沙箱中对「模型 + Harness」跑 Benchmark 并刷新排行榜
  compare <runA> <runB>    两套「模型 + Harness」跑分对比 + 位置交换成对盲测
  forecast                 十年归母利润预测与事前盲评
  rsi / gate               同技能配对实验及离线复核
  audit                    运行 report_audit.py 的 26 项确定性防误放回归校验
"""

from __future__ import annotations

import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from itertools import islice
import json
from pathlib import Path
import subprocess
import sys
from typing import Any, Dict, List, Optional, Tuple

EVALS_DIR = Path(__file__).resolve().parent
REPO_ROOT = EVALS_DIR.parent
if str(EVALS_DIR) not in sys.path:
    sys.path.insert(0, str(EVALS_DIR))

import forecast
import numeric
import reliability
import rsi
from adapters import AdapterError
from checks_l1 import load_privacy_terms
from judge_l2 import compare_reports_pairwise, evaluate_report, full_report
from runner import RUNS_DIR, run_benchmark


def _resolve_judge_model(backend: str, model: Optional[str]) -> Optional[str]:
    if model is not None:
        return None if model.strip() in ("", "default") else model.strip()
    if backend == "agy":
        return "gemini-4-neon-medium"
    return None


def _parse_judge_panel(panel_str: Optional[str]) -> Optional[List[Tuple[str, Optional[str]]]]:
    if not panel_str:
        return None
    specs: List[Tuple[str, Optional[str]]] = []
    for raw in panel_str.split(","):
        token = raw.strip()
        if not token:
            continue
        if ":" in token:
            b, m = token.split(":", 1)
            m_clean = None if m.strip() in ("", "default") else m.strip()
            specs.append((b.strip(), m_clean))
        else:
            specs.append((token, None))
    if not specs or len(specs) != len(set(specs)) or any(not b for b, _ in specs):
        raise ValueError("裁判面板不得为空或含重复成员")
    return specs


def _print_check_report(res: Dict[str, Any]) -> None:
    print("=" * 72)
    print(f"评测裁决：{res['verdict']}   文体：{res.get('profile')}   模式：{res.get('mode')}")
    if res.get("total_score") is not None:
        base_max = int(res.get("base_max", 45))
        depth_max = int(res.get("depth_max", 55))
        print(
            f"综合评分：{res['total_score']}/100"
            f"（基础分 {res['base_score']}/{base_max} [L1={res['l1_score']} + P1={res['p1_score']}]"
            f" + 深度分 {res['depth_score']}/{depth_max} [{res['depth_raw']}]"
            + (f"，封顶前 {res['raw_total_before_cap']}" if res["raw_total_before_cap"] != res["total_score"] else "")
            + "）"
        )
    print(f"硬伤统计：P0 命中 {res['p0_fail_count']} 条，P1 缺陷 {res['p1_fail_count']} 条")
    print("=" * 72)
    judge = res.get("judge", {})
    if judge.get("skipped"):
        print(judge["skipped"])
    for rid, votes in judge.get("p0_disputes", {}).items():
        print(f"[P0 分歧，需人工复核] {rid}")
        for vote in votes:
            print(f"  {vote['judge']} {vote['reason']} 原句「{vote['quote'][:160]}」")
    if res["p0_fails"]:
        print("\n[P0 致命硬伤 — 一票否决]")
        for item in res["p0_fails"]:
            print(f"  ✗ {item['id']} {item['title']}: {item['reason']}")
            if item.get("quote"):
                print(f"    原句：{item['quote'][:120]}")
    if res["p1_fails"]:
        print("\n[P1 去劣底线缺陷]")
        for item in res["p1_fails"]:
            print(f"  ! {item['id']} {item['title']}: {item['reason']}")
            if item.get("quote"):
                print(f"    原句：{item['quote'][:120]}")
    s_items = [v for v in res.get("items", {}).values() if v.get("tier") == "S"]
    if s_items:
        s_max_each = s_items[0].get("max_score", 5)
        print(f"\n[S 深度拉分明细（0-{s_max_each}分）]")
        for item in s_items:
            mark = "✓" if item.get("quote_verified") else "·"
            print(f"  {mark} {item['id']} {item['title']}: {item['score']}/{item.get('max_score', s_max_each)} — {item.get('reason', '')[:100]}")


def cmd_check(args: argparse.Namespace) -> int:
    path = Path(args.report).expanduser().resolve()
    if not path.is_file():
        print(f"找不到报告文件：{path}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")
    anchors = None
    if args.anchors:
        anchors = json.loads(Path(args.anchors).read_text(encoding="utf-8"))
    terms = load_privacy_terms(Path(args.privacy_terms) if args.privacy_terms else None)
    audit_path = Path(args.audit_json) if args.audit_json else None
    panel = _parse_judge_panel(args.judge_panel)

    res = evaluate_report(
        report_text=text,
        profile=args.profile,
        report_path=path,
        repo_root=REPO_ROOT if str(path).startswith(str(REPO_ROOT)) else None,
        audit_json_path=audit_path,
        privacy_terms=terms,
        fact_anchors=anchors,
        l1_only=args.l1_only,
        fast=args.fast or not text.strip(),
        judge_backend=args.judge_backend,
        judge_model=_resolve_judge_model(args.judge_backend, args.judge_model),
        judge_effort=args.judge_effort,
        judge_panel=panel,
        timeout=args.timeout,
    )
    if args.output_json:
        Path(args.output_json).write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    _print_check_report(res)
    if args.strict and (res["verdict"] == "REJECT" or res["judge"].get("p0_disputes")):
        return 1
    return 0


def cmd_calibrate(args: argparse.Namespace) -> int:
    manifest_path = Path(args.manifest) if args.manifest else (EVALS_DIR / "calibration" / "manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    cases = manifest["cases"]
    if args.limit is not None:
        if args.limit < 1:
            raise ValueError("limit 须为正整数")
        cases = cases[:args.limit]
    panel = _parse_judge_panel(args.judge_panel)
    model = _resolve_judge_model(args.judge_backend, args.judge_model)
    config = reliability.judge_config(args.judge_backend, model, panel, args.judge_effort, args.timeout)
    models = config["models"]
    # Partial L1 and mock diagnostics must still produce their reports.
    if args.strict and not args.l1_only and any(b != "mock" for b, _ in models):
        if any(b == "mock" or m == "default" for b, m in models):
            raise ValueError("正式校准需要为每位裁判明确指定真实型号")
        if len(cases) != len(manifest["cases"]) or {c["label"] for c in cases} != {"good", "bad"}:
            raise ValueError("正式校准需要完整的正反样本，部分试跑请去掉 --strict")
    texts = {c["id"]: reliability.calibration_text(c) for c in cases}
    reliability.validate_cases(cases, texts)
    if not args.l1_only:
        for text in texts.values():
            full_report(text)
    digest = reliability.calibration_hash(manifest, texts.values())

    def _eval_case(case: Dict[str, Any]) -> Dict[str, Any]:
        text = texts[case["id"]]
        # 严格盲测：绝不把 manifest.note 传给裁判，彻底杜绝标签泄露！
        res = evaluate_report(
            report_text=text,
            profile=case["profile"],
            report_path=None,
            repo_root=None,
            fact_anchors=case.get("fact_anchors"),
            task_context=None,
            l1_only=args.l1_only,
            judge_backend=args.judge_backend,
            judge_model=model,
            judge_effort=args.judge_effort,
            judge_panel=panel,
            timeout=args.timeout,
        )
        return {"case": case, "result": res}

    rows: List[Dict[str, Any]] = []
    workers = 1 if args.l1_only else max(1, int(args.concurrency))
    remaining = iter(cases)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        # A failed case invalidates the whole calibration. Never queue the rest up front.
        pending = {pool.submit(_eval_case, c) for c in islice(remaining, workers)}
        while pending:
            done, pending = wait(pending, return_when=FIRST_COMPLETED)
            for fut in done:
                row = fut.result()
                rows.append(row)
                c = row["case"]
                r = row["result"]
                hit_ids = [x["id"] for x in r["p0_fails"]] + [x["id"] for x in r["p1_fails"]]
                print(
                    f"  [{c['id']}] label={c['label']:4s} verdict={r['verdict']:6s} "
                    f"score={str(r.get('total_score')):>5s} depth={str(r.get('depth_score')):>5s} hits={hit_ids}",
                    flush=True,
                )
            pending.update(pool.submit(_eval_case, c) for c in islice(remaining, len(done)))

    rows.sort(key=lambda x: x["case"]["id"])
    bad_rows = [r for r in rows if r["case"]["label"] == "bad"]
    good_rows = [r for r in rows if r["case"]["label"] == "good"]

    bad_caught_strict = sum(1 for r in bad_rows if r["result"]["verdict"] == "REJECT")
    bad_caught_any = sum(1 for r in bad_rows if r["result"]["verdict"] in ("REJECT", "REVISE"))
    good_fp_reject = sum(1 for r in good_rows if r["result"]["verdict"] == "REJECT")
    good_pass = sum(1 for r in good_rows if r["result"]["verdict"] == "PASS")

    good_scores = [float(r["result"]["total_score"]) for r in good_rows if r["result"].get("total_score") is not None]
    bad_scores = [float(r["result"]["total_score"]) for r in bad_rows if r["result"].get("total_score") is not None]
    good_depths = [float(r["result"]["depth_score"]) for r in good_rows if r["result"].get("depth_score") is not None]
    good_avg = round(sum(good_scores) / len(good_scores), 1) if good_scores else None
    bad_avg = round(sum(bad_scores) / len(bad_scores), 1) if bad_scores else None
    sep = round(good_avg - bad_avg, 1) if (good_avg is not None and bad_avg is not None) else None

    judge_info = (
        {"backend": "panel", "model": args.judge_panel, "l1_only": args.l1_only}
        if panel
        else {"backend": args.judge_backend, "model": model or "default", "l1_only": args.l1_only}
    )

    summary = {
        "rubric_version": rows[0]["result"].get("rubric_version", "3.1") if rows else "3.1",
        "blind_no_note_leakage": True,
        "judge_config": config,
        "calibration_sha256": digest,
        "judge": judge_info,
        "total_cases": len(rows),
        "bad_total": len(bad_rows),
        "bad_rejected": bad_caught_strict,
        "bad_flagged_reject_or_revise": bad_caught_any,
        "bad_recall_pct": round(bad_caught_any / len(bad_rows) * 100, 1) if bad_rows else 0.0,
        "bad_strict_reject_pct": round(bad_caught_strict / len(bad_rows) * 100, 1) if bad_rows else 0.0,
        "good_total": len(good_rows),
        "good_passed": good_pass,
        "good_false_reject": good_fp_reject,
        "good_fp_pct": round(good_fp_reject / len(good_rows) * 100, 1) if good_rows else 0.0,
        "good_avg_score": good_avg,
        "good_score_range": [min(good_scores), max(good_scores)] if good_scores else None,
        "good_depth_range": [min(good_depths), max(good_depths)] if good_depths else None,
        "bad_avg_score": bad_avg,
        "score_separation": sep,
        "details": [
            {
                "id": r["case"]["id"],
                "label": r["case"]["label"],
                "expected_rubrics": r["case"].get("expected_rubrics", []),
                "verdict": r["result"]["verdict"],
                "total_score": r["result"].get("total_score"),
                "depth_score": r["result"].get("depth_score"),
                "depth_raw": r["result"].get("depth_raw"),
                "table_broken": r["result"].get("table_broken", False),
                "p0_fails": [x["id"] for x in r["result"]["p0_fails"]],
                "p1_fails": [x["id"] for x in r["result"]["p1_fails"]],
            }
            for r in rows
        ],
    }

    print("\n" + "=" * 72)
    print(f"零泄露盲测校准集总结（{len(rows)} 篇：bad={len(bad_rows)}, good={len(good_rows)}）")
    print(f"- 劣质拦截率（REJECT/REVISE）：{bad_caught_any}/{len(bad_rows)} ({summary['bad_recall_pct']}%)，其中硬拦截 REJECT：{bad_caught_strict}/{len(bad_rows)}")
    print(f"- 好报告误杀率（REJECT）：{good_fp_reject}/{len(good_rows)} ({summary['good_fp_pct']}%)，直接 PASS：{good_pass}/{len(good_rows)}")
    if sep is not None:
        print(
            f"- 好坏均分区分度：好报告 {good_avg} 分（区间 {min(good_scores)}–{max(good_scores)}，深度 {min(good_depths)}–{max(good_depths)}/55）"
            f" vs 劣质报告 {bad_avg} 分（分差 +{sep} 分）"
        )
    print("=" * 72)

    status = reliability.calibration_status(manifest, summary)
    summary["acceptance"] = status
    counts = status["label_counts"]
    print(f"好坏样本裁决分布 {status['matrix']}")
    print(f"逐项命中 {counts['matched']}/{counts['annotated']}，坏样本共报 {counts['reported_on_bad']} 项")
    print(f"预标缺陷至少命中一项：{status['targeted_hits']}/{status['bad_count']}，漏检 {status['missed_cases']}")
    scope = "离线回归（仅 L1，不代表裁判合格）" if args.l1_only else "裁判校准"
    print(f"{scope}：" + ("通过" if status["passed"] else " / ".join(status["errors"])))
    if args.output_json:
        Path(args.output_json).parent.mkdir(exist_ok=True, parents=True)
        Path(args.output_json).write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return int(args.strict and not status["passed"])


def cmd_run(args: argparse.Namespace) -> int:
    task_ids = [t.strip() for t in args.tasks.split(",") if t.strip()] if args.tasks else None
    panel = _parse_judge_panel(args.judge_panel)
    summary = run_benchmark(
        label=args.label,
        runner_backend=args.runner_backend,
        runner_model=args.runner_model,
        runner_effort=args.runner_effort,
        judge_backend=args.judge_backend,
        judge_model=_resolve_judge_model(args.judge_backend, args.judge_model),
        judge_effort=args.judge_effort,
        judge_panel=panel,
        track=args.track,
        task_ids=task_ids,
        skill_override_dir=Path(args.skills_dir).resolve() if args.skills_dir else None,
        runner_timeout=args.runner_timeout,
        judge_timeout=args.judge_timeout,
        keep_sandbox=args.keep_sandbox,
        update_leaderboard=not args.no_leaderboard,
        numbers=args.numbers,
    )
    print("\n" + "=" * 72)
    print(
        f"基准跑分完成：{summary['label']}  完赛={summary['completed_count']}/{summary['task_count']}"
        f"（超时={summary['timeout_count']}, 异常={summary['error_count']}）  "
        f"完赛均分={summary['completed_avg_score']}  "
        f"PASS={summary['pass_count']}/{summary['completed_count']}  "
        f"P0研报硬伤={summary['p0_total_hits']}  深度均分={summary['avg_depth_score']}/55  "
        f"平均耗时={summary['avg_duration_s']}s"
    )
    print("=" * 72)
    print(f"运行记录 {summary['run_id']}" + ("（模拟运行，不能用于质量结论）" if summary["is_mock"] else ""))
    if args.numbers:
        print(f"核算全对 {summary['numeric_pass_count']}/{summary['task_count']}")
    has_disputes = False
    for task in summary["tasks"]:
        disputes = task["eval"].get("judge", {}).get("p0_disputes")
        if disputes:
            has_disputes = True
            print(f"[P0 分歧，需人工复核] {task['task_id']} {', '.join(sorted(disputes))}")
    if summary["completed_count"] != summary["task_count"]:
        return 2
    return int(args.strict and (has_disputes or summary["pass_count"] != summary["task_count"] or
                               (args.numbers and summary["numeric_pass_count"] != summary["task_count"])))


def _resolve_run_dir(arg: str) -> Path:
    p = Path(arg)
    if p.is_dir() and (p / "summary.json").is_file():
        return p
    cand = RUNS_DIR / arg
    if cand.is_dir() and (cand / "summary.json").is_file():
        return cand
    raise FileNotFoundError(f"找不到 run 目录：{arg}")


def cmd_compare(args: argparse.Namespace) -> int:
    dir_a = _resolve_run_dir(args.run_a)
    dir_b = _resolve_run_dir(args.run_b)
    sum_a = json.loads((dir_a / "summary.json").read_text(encoding="utf-8"))
    sum_b = json.loads((dir_b / "summary.json").read_text(encoding="utf-8"))

    by_id_a = {t["task_id"]: t for t in sum_a["tasks"]}
    by_id_b = {t["task_id"]: t for t in sum_b["tasks"]}
    if (not by_id_a or by_id_a.keys() != by_id_b.keys()
            or len(by_id_a) != len(sum_a["tasks"]) or len(by_id_b) != len(sum_b["tasks"])
            or len(by_id_a) != sum_a["task_count"] or len(by_id_b) != sum_b["task_count"]):
        raise ValueError("题目集合不一致或有重复，不能直接横评")
    common_ids = sorted(by_id_a)
    if (sum_a.get("protocol_sha256") != sum_b.get("protocol_sha256")
            or bool(sum_a.get("numbers")) != bool(sum_b.get("numbers"))):
        raise ValueError("评测协议不一致")
    if any(sum_a.get(k) != sum_b.get(k) for k in ("judge_config", "judge", "runner_timeout_s")):
        print("注意：裁判或预算不同，只能作描述性比较。")

    ca_sc = sum_a.get("completed_avg_score", sum_a.get("avg_score", 0.0))
    cb_sc = sum_b.get("completed_avg_score", sum_b.get("avg_score", 0.0))
    ca_n = sum_a.get("completed_count", sum_a["task_count"])
    cb_n = sum_b.get("completed_count", sum_b["task_count"])

    print("=" * 80)
    print(f"横向对比：A={sum_a['label']} (完赛均分 {ca_sc}, 完成 {ca_n}/{sum_a['task_count']}) vs B={sum_b['label']} (完赛均分 {cb_sc}, 完成 {cb_n}/{sum_b['task_count']})")
    print(f"  PASS率 ：A={sum_a['pass_count']}/{ca_n} vs B={sum_b['pass_count']}/{cb_n}")
    print(f"  P0硬伤 ：A={sum_a['p0_total_hits']} vs B={sum_b['p0_total_hits']}")
    print(f"  深度分 ：A={sum_a['avg_depth_score']}/55 vs B={sum_b['avg_depth_score']}/55")
    print(f"  耗时   ：A={sum_a['avg_duration_s']}s vs B={sum_b['avg_duration_s']}s")
    print("=" * 80)

    pairwise_rows: List[Dict[str, Any]] = []
    wins = {"A": 0, "B": 0, "TIE": 0, "SPLIT": 0}

    for tid in common_ids:
        ta, tb = by_id_a[tid], by_id_b[tid]
        sa, sb = ta["eval"].get("total_score"), tb["eval"].get("total_score")
        va, vb = ta["eval"]["verdict"], tb["eval"]["verdict"]
        sa_s = f"{sa:>5.1f}" if sa is not None else "  ERR"
        sb_s = f"{sb:>5.1f}" if sb is not None else "  ERR"
        delta_s = f"{sa - sb:+.1f}" if (sa is not None and sb is not None) else "  N/A"
        line = f"  {tid}: A={sa_s}({va:6s}) vs B={sb_s}({vb:6s})  Δ(A-B)={delta_s}"
        if args.pairwise and va not in ("REJECT", "ERROR") and vb not in ("REJECT", "ERROR"):
            text_a = (dir_a / ta["answer_file"]).read_text(encoding="utf-8")
            text_b = (dir_b / tb["answer_file"]).read_text(encoding="utf-8")
            if sum_a.get("numbers"):
                text_a = numeric.verify(tid, text_a)[0]
                text_b = numeric.verify(tid, text_b)[0]
            pw = compare_reports_pairwise(
                text_a=text_a,
                text_b=text_b,
                task_context=ta["title"],
                judge_backend=args.judge_backend,
                judge_model=args.judge_model,
                judge_effort=args.judge_effort,
                timeout=args.timeout,
            )
            wins[pw["winner"]] = wins.get(pw["winner"], 0) + 1
            line += f"  | 盲测胜者={pw['winner']}"
            pairwise_rows.append({"task_id": tid, **pw})
        print(line)

    if args.pairwise:
        print(f"\n盲测成对胜负统计：A胜 {wins['A']} / B胜 {wins['B']} / 平局 {wins['TIE']} / 位置分歧 {wins['SPLIT']}")

    if args.output_json:
        out = {
            "run_a": sum_a["label"],
            "run_b": sum_b["label"],
            "completed_avg_score_a": ca_sc,
            "completed_avg_score_b": cb_sc,
            "pairwise_wins": wins,
            "pairwise_details": pairwise_rows,
        }
        Path(args.output_json).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 2 if ca_n != len(common_ids) or cb_n != len(common_ids) else 0


def cmd_audit(args: argparse.Namespace) -> int:
    """运行 report_audit.py CLI 回归测试集。"""
    splits = ["dev", "validation"] if args.split == "all" else [args.split]
    cli_path = REPO_ROOT / "tools" / "report_audit.py"
    total = 0
    passed = 0
    for sp in splits:
        data_path = EVALS_DIR / f"audit-{sp}.json"
        raw = json.loads(data_path.read_text(encoding="utf-8"))
        cases = raw["cases"] if isinstance(raw, dict) else raw
        for c in cases:
            total += 1
            rows = c.get("rows", c.get("results", []))
            expected_verdict = c.get("expected", c.get("expected_verdict"))
            expected_exit = int(c.get("expected_exit", 0 if expected_verdict == "PASS" else 1))
            proc = subprocess.run(
                [sys.executable, "-B", str(cli_path), "verdict", "--results", json.dumps(rows, ensure_ascii=False), "--output-json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            ok = proc.returncode == expected_exit
            got_verdict = None
            if "\n{" in proc.stdout:
                try:
                    got_verdict = json.loads(proc.stdout[proc.stdout.index("\n{") + 1:]).get("verdict")
                except Exception:
                    got_verdict = None
            if expected_verdict is not None:
                ok = ok and (got_verdict == expected_verdict)
            if ok:
                passed += 1
            else:
                print(
                    f"  FAIL [{sp}/{c['id']}]: exit={proc.returncode}(exp {expected_exit}) verdict={got_verdict}(exp {expected_verdict})",
                    file=sys.stderr,
                )
    print(f"report_audit 回归校验：{passed}/{total} 通过")
    return 0 if total and passed == total else 1


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)

    p_chk = sub.add_parser("check", help="单篇报告 L1+L2 质检")
    p_chk.add_argument("report", help="Markdown 报告路径")
    p_chk.add_argument("--profile", choices=["deep-research", "earnings", "checklist", "wechat"], default=None)
    p_chk.add_argument("--l1-only", action="store_true", help="仅跑 0 成本 L1 确定性检查")
    p_chk.add_argument("--anchors", default=None, help="可选事实锚点 JSON 文件")
    p_chk.add_argument("--audit-json", default=None, help="可选 report_audit verdict 输出 JSON")
    p_chk.add_argument("--privacy-terms", default=None, help="可选本地隐私敏感词文件")
    p_chk.add_argument("--judge-backend", default="agy")
    p_chk.add_argument("--judge-model", default=None)
    p_chk.add_argument("--judge-effort", default="medium")
    p_chk.add_argument("--judge-panel", default=None, help="可选跨家族多裁判面板，如 agy:gemini-4-neon-medium,claude-mm:default")
    p_chk.add_argument("--timeout", type=int, default=240)
    p_chk.add_argument("--fast", action="store_true", help="L1 已发现 P0 时跳过模型评阅")
    p_chk.add_argument("--strict", action="store_true", help="裁决为 REJECT 或有 P0 分歧时返回非零退出码")
    p_chk.add_argument("--output-json", default=None)

    p_cal = sub.add_parser("calibrate", help="在真实历史正反校准集上盲测检验裁判准度")
    p_cal.add_argument("--manifest", default=None)
    p_cal.add_argument("--l1-only", action="store_true")
    p_cal.add_argument("--limit", type=int, default=None)
    p_cal.add_argument("--concurrency", type=int, default=2)
    p_cal.add_argument("--judge-backend", default="agy")
    p_cal.add_argument("--judge-model", default=None)
    p_cal.add_argument("--judge-effort", default="medium")
    p_cal.add_argument("--judge-panel", default=None, help="可选跨家族多裁判面板")
    p_cal.add_argument("--timeout", type=int, default=240)
    p_cal.add_argument("--output-json", default=None)
    p_cal.add_argument("--strict", action="store_true", help="校准未达标时返回 1，L1 只验离线样本")

    p_run = sub.add_parser("run", help="在隔离沙箱中跑模型+Harness Benchmark 并打分")
    p_run.add_argument("--label", required=True, help="本次组合标签，如 agy-gemini4-carbon-skills")
    p_run.add_argument("--runner-backend", required=True, help="待测后端：agy / claude / claude-mm / codex / openai / anthropic / mock")
    p_run.add_argument("--runner-model", default=None)
    p_run.add_argument("--runner-effort", default="medium")
    p_run.add_argument("--judge-backend", default="agy")
    p_run.add_argument("--judge-model", default=None)
    p_run.add_argument("--judge-effort", default="medium")
    p_run.add_argument("--judge-panel", default=None, help="可选跨家族多裁判面板")
    p_run.add_argument("--track", choices=["pack", "live", "all"], default="pack")
    p_run.add_argument("--tasks", default=None, help="逗号分隔题号，如 PACK-01,PACK-02")
    p_run.add_argument("--skills-dir", default=None, help="可选：覆盖待测 skills 目录用于测改版 skill")
    p_run.add_argument("--runner-timeout", type=int, default=900)
    p_run.add_argument("--judge-timeout", type=int, default=240)
    p_run.add_argument("--keep-sandbox", action="store_true")
    p_run.add_argument("--no-leaderboard", action="store_true")
    p_run.add_argument("--numbers", action="store_true", help="闭卷另交数字附页，不混入普通榜单")
    p_run.add_argument("--strict", action="store_true", help="任一报告或核算未通过，或有 P0 分歧时返回 1")

    p_cmp = sub.add_parser("compare", help="横向对比两套 run 结果，支持位置交换盲测")
    p_cmp.add_argument("run_a")
    p_cmp.add_argument("run_b")
    p_cmp.add_argument("--pairwise", action="store_true", help="对双方均未 REJECT/ERROR 的同题加跑双轮盲测")
    p_cmp.add_argument("--judge-backend", default="agy")
    p_cmp.add_argument("--judge-model", default=None)
    p_cmp.add_argument("--judge-effort", default="medium")
    p_cmp.add_argument("--timeout", type=int, default=240)
    p_cmp.add_argument("--output-json", default=None)

    p_aud = sub.add_parser("audit", help="运行 report_audit.py 确定性审计测试集")
    p_aud.add_argument("--split", choices=["dev", "validation", "all"], default="all")

    forecast.add_commands(sub)
    rsi.add_commands(sub)
    return p


def _dispatch(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "forecast":
        return forecast.cli(args)
    if args.command == "rsi":
        return rsi.experiment(args, _parse_judge_panel(args.judge_panel))
    if args.command == "gate":
        return rsi.replay(args, _resolve_run_dir)
    if args.command == "check":
        return cmd_check(args)
    if args.command == "calibrate":
        return cmd_calibrate(args)
    if args.command == "run":
        return cmd_run(args)
    if args.command == "compare":
        return cmd_compare(args)
    if args.command == "audit":
        return cmd_audit(args)
    return 1


def main(argv: Optional[List[str]] = None) -> int:
    try:
        return _dispatch(argv)
    except (AdapterError, ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"评测无效：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
