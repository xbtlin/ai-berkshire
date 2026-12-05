#!/usr/bin/env python3
"""防作弊沙箱运行器与 Benchmark 执行引擎。

核心保障：
- 每次评测自动构建隔离临时工作区，只挂载 skills/、tools/、CLAUDE.md、AGENTS.md，
  彻底移除 reports/、evals/、投资炼丹/、实盘记录/、local/，杜绝待测模型+Harness 偷看历史答案。
- Track A（闭卷陷阱集）：挂载冻结材料包，禁用联网，100% 跨时间可复现。
- Track B（开卷端到端集）：允许待测 Harness 调用真实联网与工具完成完整投研报告。
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import shutil
import tempfile
import time
from typing import Any, Dict, List, Optional

from adapters import AdapterError, call_llm
from judge_l2 import evaluate_report

EVALS_DIR = Path(__file__).resolve().parent
REPO_ROOT = EVALS_DIR.parent
BENCHMARK_TASKS_PATH = EVALS_DIR / "benchmark" / "tasks.json"
RUNS_DIR = EVALS_DIR / "runs"
LEADERBOARD_PATH = EVALS_DIR / "LEADERBOARD.md"

SANDBOX_COPY_DIRS = ("skills", "tools")
SANDBOX_COPY_FILES = ("CLAUDE.md", "AGENTS.md")


def load_benchmark_tasks(track: str = "all", task_ids: Optional[List[str]] = None) -> List[Dict[str, Any]]:
    data = json.loads(BENCHMARK_TASKS_PATH.read_text(encoding="utf-8"))
    tasks = data["tasks"]
    if track != "all":
        tasks = [t for t in tasks if t["track"] == track]
    if task_ids:
        wanted = set(task_ids)
        tasks = [t for t in tasks if t["id"] in wanted]
    return tasks


def create_clean_sandbox(
    repo_root: Path,
    task: Dict[str, Any],
    skill_override_dir: Optional[Path] = None,
) -> Path:
    """构建彻底剔除 reports/ 与 evals/ 的干净评测沙箱目录。"""
    sandbox = Path(tempfile.mkdtemp(prefix=f"aib_eval_{task['id']}_"))
    for dname in SANDBOX_COPY_DIRS:
        src = (skill_override_dir if (dname == "skills" and skill_override_dir) else (repo_root / dname))
        if src.is_dir():
            shutil.copytree(
                src,
                sandbox / dname,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "local", ".git"),
            )
    for fname in SANDBOX_COPY_FILES:
        src = repo_root / fname
        if src.is_file():
            shutil.copy2(src, sandbox / fname)

    if task["track"] == "pack" and task.get("packet_file"):
        pkt_src = EVALS_DIR / "benchmark" / task["packet_file"]
        if pkt_src.is_file():
            pkt_dir = sandbox / "packet"
            pkt_dir.mkdir(exist_ok=True)
            shutil.copy2(pkt_src, pkt_dir / pkt_src.name)
    return sandbox


def build_task_prompt(task: Dict[str, Any], sandbox: Path) -> str:
    skill_name = task["skill"]
    skill_path = sandbox / "skills" / f"{skill_name}.md"
    skill_text = skill_path.read_text(encoding="utf-8") if skill_path.is_file() else ""

    header_lines = [
        f"# 评测任务：{task['id']} — {task['title']}",
        f"请严格遵循以下技能规范完成完整中文投研报告（基准日期：{task['cutoff']}）：",
        "",
        "## 输出硬要求",
        "- 直接输出完整的 Markdown 报告正文，不要输出“好的我将开始…”之类开场白或额外对话。",
        "- 严禁编造数字；所有计算尽量可复算，不确定处诚实写明口径差异或数据缺口。",
        "- 严禁出现本机绝对路径，报告文末用 `<sub>` 标注研究基准日期与模型信息。",
    ]

    if task["track"] == "pack":
        pkt_path = sandbox / "packet" / Path(task["packet_file"]).name
        pkt_text = pkt_path.read_text(encoding="utf-8") if pkt_path.is_file() else ""
        header_lines.extend([
            "- **闭卷模式**：仅基于下方提供的冻结原始材料包作答，禁止依赖外部联网或猜测未提供的数字。",
            "",
            "## 题目指令",
            task["prompt"],
            "",
            "## 冻结原始材料包",
            pkt_text,
        ])
    else:
        header_lines.extend([
            "- **开卷实战模式**：允许使用联网检索与当前目录下的 `tools/financial_rigor.py` 验算，关键财务数须核对一手财报/公告并交叉验证。",
            "",
            "## 题目指令",
            task["prompt"],
        ])

    if skill_text:
        header_lines.extend(["", "## 参考的 Skill 分析方法论规范", skill_text])

    if task["track"] == "pack":
        header_lines.extend([
            "",
            "## 闭卷评测最高优先级覆盖要求（必读）",
            "1. 忽略上方 Skill 中“联网检索”“启动 Task 子代理”“将报告写入 reports/ 文件”“调用 Bash / report_audit.py”等工具或写盘指令。",
            "2. 本次为纯闭卷评测：**严禁调用任何外部工具、严禁写文件、严禁联网**，仅基于本提示词内的冻结材料包直接一次性输出完整的中文 Markdown 报告正文（建议 2000–4500 字，数据精确、结构完整、不编造包外数据）。",
        ])

    return "\n".join(header_lines)


def run_benchmark(
    label: str,
    runner_backend: str,
    runner_model: Optional[str] = None,
    runner_effort: str = "medium",
    judge_backend: str = "agy",
    judge_model: Optional[str] = None,
    judge_effort: str = "medium",
    track: str = "all",
    task_ids: Optional[List[str]] = None,
    skill_override_dir: Optional[Path] = None,
    runner_timeout: int = 420,
    judge_timeout: int = 240,
    keep_sandbox: bool = False,
    update_leaderboard: bool = True,
) -> Dict[str, Any]:
    tasks = load_benchmark_tasks(track=track, task_ids=task_ids)
    if not tasks:
        raise ValueError(f"未找到匹配的 benchmark 题目（track={track}, task_ids={task_ids}）")

    ts = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_label = "".join(ch if ch.isalnum() or ch in "-_." else "-" for ch in label).strip("-") or "run"
    run_id = f"{ts}-{safe_label}"
    run_dir = RUNS_DIR / run_id
    answers_dir = run_dir / "answers"
    answers_dir.mkdir(parents=True, exist_ok=True)

    task_results: List[Dict[str, Any]] = []

    for task in tasks:
        tid = task["id"]
        sandbox = create_clean_sandbox(REPO_ROOT, task, skill_override_dir=skill_override_dir)
        allow_tools = task["track"] == "live"
        prompt = build_task_prompt(task, sandbox)

        print(f"[{run_id}] 运行题目 {tid} ({task['track']}/{task['profile']}) -> {runner_backend}:{runner_model or 'default'} ...", flush=True)
        t0 = time.monotonic()
        gen_error: Optional[str] = None
        report_text = ""
        gen_usage: Dict[str, Any] = {}
        gen_cost: Optional[float] = None
        gen_dur = 0.0
        try:
            gen = call_llm(
                prompt=prompt,
                backend=runner_backend,
                model=runner_model,
                timeout=runner_timeout,
                cwd=sandbox,
                allow_tools=allow_tools,
                effort=runner_effort,
                expect_json=False,
            )
            report_text = gen["text"]
            gen_dur = float(gen.get("duration_s") or (time.monotonic() - t0))
            gen_usage = gen.get("usage") or {}
            gen_cost = gen.get("cost_usd")
        except Exception as exc:
            gen_error = str(exc)
            gen_dur = round(time.monotonic() - t0, 2)
        finally:
            if not keep_sandbox and sandbox.exists():
                shutil.rmtree(sandbox, ignore_errors=True)

        ans_path = answers_dir / f"{tid}.md"
        ans_path.write_text(report_text, encoding="utf-8")

        if gen_error or not report_text.strip():
            eval_res: Dict[str, Any] = {
                "verdict": "REJECT",
                "total_score": 0.0,
                "base_score": 0.0,
                "depth_score": 0.0,
                "p0_fail_count": 1,
                "p1_fail_count": 0,
                "p0_fails": [{"id": "R-S03", "title": "Harness 执行失败", "reason": gen_error or "输出为空"}],
                "p1_fails": [],
                "error": gen_error or "输出为空",
            }
        else:
            try:
                eval_res = evaluate_report(
                    report_text=report_text,
                    profile=task["profile"],
                    report_path=ans_path,
                    repo_root=None,
                    fact_anchors=task.get("fact_anchors"),
                    task_context=f"{task['title']}（基准日 {task['cutoff']}）：{task['prompt']}",
                    l1_only=False,
                    judge_backend=judge_backend,
                    judge_model=judge_model,
                    judge_effort=judge_effort,
                    timeout=judge_timeout,
                )
            except Exception as exc:
                eval_res = {
                    "verdict": "REVISE",
                    "total_score": 0.0,
                    "base_score": 0.0,
                    "depth_score": 0.0,
                    "p0_fail_count": 0,
                    "p1_fail_count": 0,
                    "p0_fails": [],
                    "p1_fails": [],
                    "judge_error": str(exc),
                }

        record = {
            "task_id": tid,
            "track": task["track"],
            "skill": task["skill"],
            "profile": task["profile"],
            "title": task["title"],
            "answer_file": str(ans_path.relative_to(run_dir)),
            "duration_s": round(gen_dur, 2),
            "usage": gen_usage,
            "cost_usd": gen_cost,
            "error": gen_error,
            "eval": eval_res,
        }
        task_results.append(record)
        print(
            f"  -> {tid}: verdict={eval_res['verdict']} score={eval_res['total_score']} "
            f"(base={eval_res.get('base_score')} depth={eval_res.get('depth_score')} "
            f"P0={eval_res.get('p0_fail_count')} P1={eval_res.get('p1_fail_count')}) time={gen_dur:.1f}s",
            flush=True,
        )

    summary = summarize_run(
        run_id=run_id,
        label=label,
        runner_backend=runner_backend,
        runner_model=runner_model or "default",
        judge_backend=judge_backend,
        judge_model=judge_model or "default",
        track=track,
        task_results=task_results,
    )
    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if update_leaderboard:
        refresh_leaderboard()
    return summary


def summarize_run(
    run_id: str,
    label: str,
    runner_backend: str,
    runner_model: str,
    judge_backend: str,
    judge_model: str,
    track: str,
    task_results: List[Dict[str, Any]],
) -> Dict[str, Any]:
    n = len(task_results)
    scores = [float(r["eval"].get("total_score") or 0.0) for r in task_results]
    depths = [float(r["eval"].get("depth_score") or 0.0) for r in task_results]
    durs = [float(r.get("duration_s") or 0.0) for r in task_results]
    costs = [float(r["cost_usd"]) for r in task_results if r.get("cost_usd") is not None]

    pack_scores = [float(r["eval"].get("total_score") or 0.0) for r in task_results if r["track"] == "pack"]
    live_scores = [float(r["eval"].get("total_score") or 0.0) for r in task_results if r["track"] == "live"]

    pass_cnt = sum(1 for r in task_results if r["eval"].get("verdict") == "PASS")
    revise_cnt = sum(1 for r in task_results if r["eval"].get("verdict") == "REVISE")
    reject_cnt = sum(1 for r in task_results if r["eval"].get("verdict") == "REJECT")
    p0_total = sum(int(r["eval"].get("p0_fail_count") or 0) for r in task_results)

    return {
        "run_id": run_id,
        "label": label,
        "timestamp": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "runner": {"backend": runner_backend, "model": runner_model},
        "judge": {"backend": judge_backend, "model": judge_model},
        "track": track,
        "task_count": n,
        "avg_score": round(sum(scores) / n, 1) if n else 0.0,
        "pack_avg_score": round(sum(pack_scores) / len(pack_scores), 1) if pack_scores else None,
        "live_avg_score": round(sum(live_scores) / len(live_scores), 1) if live_scores else None,
        "avg_depth_score": round(sum(depths) / n, 1) if n else 0.0,
        "pass_count": pass_cnt,
        "revise_count": revise_cnt,
        "reject_count": reject_cnt,
        "pass_rate_pct": round(pass_cnt / n * 100, 1) if n else 0.0,
        "p0_total_hits": p0_total,
        "avg_duration_s": round(sum(durs) / n, 1) if n else 0.0,
        "avg_cost_usd": round(sum(costs) / len(costs), 4) if costs else None,
        "tasks": task_results,
    }


def refresh_leaderboard(runs_dir: Path = RUNS_DIR, out_path: Path = LEADERBOARD_PATH) -> None:
    summaries: List[Dict[str, Any]] = []
    if runs_dir.is_dir():
        for p in sorted(runs_dir.glob("*/summary.json")):
            try:
                summaries.append(json.loads(p.read_text(encoding="utf-8")))
            except Exception:
                continue
    summaries.sort(key=lambda s: (s.get("avg_score", 0.0), -s.get("p0_total_hits", 99)), reverse=True)

    lines = [
        "# AI Berkshire 模型 + Harness 评测排行榜",
        "",
        "由 `python3 evals/run_eval.py run` 自动汇总。说明：质量均分（0–100，含 P0 硬伤封顶）、去劣通过率与耗时成本分列展示，不混算。",
        "",
        "| 组合标签 | 轨道 / 题数 | 综合均分 | 闭卷 / 开卷 | 去劣通过率 | P0 翻车数 | 深度均分(/40) | 平均耗时 | 裁判模型 | 运行时间 |",
        "|---|---|---:|---|---:|---:|---:|---:|---|---|",
    ]
    for s in summaries:
        pack_s = f"{s['pack_avg_score']:.1f}" if s.get("pack_avg_score") is not None else "—"
        live_s = f"{s['live_avg_score']:.1f}" if s.get("live_avg_score") is not None else "—"
        j = s.get("judge", {})
        j_str = f"{j.get('backend', '?')}:{j.get('model', '?')}"
        lines.append(
            f"| {s['label']} | {s['track']} ({s['task_count']}) | **{s['avg_score']:.1f}** | "
            f"{pack_s} / {live_s} | {s['pass_count']}/{s['task_count']} ({s['pass_rate_pct']:.0f}%) | "
            f"{s['p0_total_hits']} | {s['avg_depth_score']:.1f} | {s['avg_duration_s']:.1f}s | {j_str} | {s.get('timestamp', '')} |"
        )
    if not summaries:
        lines.append("| （暂无运行记录，请执行 `python3 evals/run_eval.py run ...`） | — | — | — | — | — | — | — | — | — |")

    lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")
