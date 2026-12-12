"""Paired experiments for changes to ONE skill. No publishing or automatic promotion."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from statistics import mean
import subprocess
import tempfile
import uuid

import numeric
import reliability as rel
import runner
from adapters import infer_model_family
from checks_l1 import run_l1_checks
from judge_l2 import (MAX_REPORT_CHARS, active_rubrics_for_profile, compute_score, load_profiles_config,
                      load_rubric_config, verify_quote)

POLICY = {"min_rounds": 2, "min_mean_gain": 2.0, "max_task_drop": 5.0}
EXIT = {"REVIEW": 0, "HOLD": 1, "BLOCK": 1, "INVALID": 2}


def add_commands(sub):
    exp = sub.add_parser("rsi", help="只改变一个技能，用相同协议交替运行基线和候选")
    gate = sub.add_parser("gate", help="从原始运行目录离线复核 RSI 结论")
    for cmd in (exp, gate):
        cmd.add_argument("--skill", required=True)
        cmd.add_argument("--output-json")
        cmd.add_argument("--calibration", required=cmd is gate, help="同一裁判完整校准记录")
    exp.add_argument("--base-ref", default="HEAD")
    exp.add_argument("--candidate-file", type=Path, help="默认使用工作树中同名技能")
    exp.add_argument("--plan", action="store_true", help="仅列题号、变更和调用预算，不调用模型")
    exp.add_argument("--rounds", type=int, default=2)
    for name in ("runner", "judge"):
        exp.add_argument(f"--{name}-backend", default="agy")
        exp.add_argument(f"--{name}-model")
        exp.add_argument(f"--{name}-effort", default="medium")
        exp.add_argument(f"--{name}-timeout", type=int, default=900 if name == "runner" else 240)
    exp.add_argument("--judge-panel")
    gate.add_argument("--baseline", nargs="+", required=True)
    gate.add_argument("--candidate", nargs="+", required=True)


def suite(skill):
    tasks = {t["id"]: t for t in runner.load_benchmark_tasks("pack") if t["skill"] == skill}
    if {t["split"] for t in tasks.values()} != {"dev", "validation"}:
        raise ValueError("该技能缺开发或验证题，暂不能给出 RSI 结论")
    return tasks


def require_models(backend, model, config):
    specs = config["models"]
    models = [[backend, model]] + specs
    if any(b == "mock" or not m or m.strip().lower() in ("", "default", "mock") for b, m in models):
        raise ValueError("RSI 需要显式指定真实待测模型和裁判型号")
    if not specs or len({m for b, m in specs}) != len(specs):
        raise ValueError("裁判面板为空或模型重复")
    family = infer_model_family(backend, model)
    if any(m == model or infer_model_family(b, m) == family for b, m in specs):
        raise ValueError("正式 RSI 需要独立家族裁判")


def _score(task, record, raw):
    """Recompute numeric checks, L1 and aggregation from saved answers and rubric votes."""
    ev = record["eval"]
    tid = task["id"]
    if record["exec_status"] != "OK" or ev["exec_status"] != "OK" or ev["verdict"] == "ERROR":
        raise ValueError(f"{tid} 未完赛：{record['exec_status']}")
    if rel.sha(raw) != record["answer_sha256"]:
        raise ValueError(f"{tid} 答案文件与记录不一致")
    body, numbers = numeric.verify(tid, raw)
    if record["numeric"] != numbers:
        raise ValueError(f"{tid} 数字附页与记录不一致")
    if not body.strip():
        raise ValueError(f"{tid} 缺少可比较的报告正文")
    if record["judge_clipped"] or len(body) > MAX_REPORT_CHARS:
        raise ValueError(f"{tid} 正文超出裁判完整阅读范围，不能用于正式比较")
    if type(ev["total_score"]) not in (int, float) or not 0 <= ev["total_score"] <= 100:
        raise ValueError(f"{tid} 无效总分")
    profile = task["profile"]
    cfg = load_rubric_config()
    active = active_rubrics_for_profile(cfg["rubrics"], profile, has_anchors=True)
    items = ev["items"]
    if set(items) != {r["id"] for r in active} or ev["profile"] != profile:
        raise ValueError(f"{tid} 评分项不完整")
    minimum = load_profiles_config()["profiles"][profile]["min_chars"]
    checks = run_l1_checks(body, profile, min_chars=minimum)["checks"]
    votes = {}
    for r in active:
        rid = r["id"]
        item = items[rid]
        if "l2" not in r["engine"]:
            continue
        if r["tier"] == "S":
            score = item["score"]
            if type(score) not in (int, float) or not 0 <= score <= cfg["scoring"]["s_max_per_item"]:
                raise ValueError(f"{tid}/{rid} 非法深度分")
            if score >= 4 and not verify_quote(item["quote"], body):
                raise ValueError(f"{tid}/{rid} 缺原文")
        elif item["status"] not in ("PASS", "FAIL") and not (rid == "R-Q02" and item["status"] == "N/A"):
            raise ValueError(f"{tid}/{rid} 非法状态")
        elif (item["status"] == "FAIL" and checks.get(rid, {}).get("status") != "FAIL"
              and not verify_quote(item["quote"], body)):
            raise ValueError(f"{tid}/{rid} 缺原文")
        votes[rid] = item
    actual = compute_score(active, cfg["scoring"], checks, votes)
    if any(actual[k] != ev[k] for k in ("total_score", "verdict", "p0_fail_count", "p1_fail_count")):
        raise ValueError(f"{tid} 复算评分不一致")
    actual["judge"] = ev["judge"]
    # The judge sees only the article. A different metrics footer is not a new article.
    actual["body_sha256"] = rel.sha(body)
    return actual, numbers


def _load_run(folder, tasks, protocol, config, expected_pair):
    summary = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
    if summary.get("rsi_pair") != expected_pair:
        raise ValueError(f"{folder.name} 实验计划、轮次或基线/候选身份不匹配")
    rows = {r["task_id"]: r for r in summary["tasks"]}
    if (summary["protocol_sha256"] != protocol or summary["judge_config"] != config
            or summary["track"] != "pack" or summary["is_mock"] or not summary["numbers"]):
        raise ValueError(f"{folder.name} 非当前协议或裁判不同")
    if (rows.keys() != tasks.keys() or len(rows) != len(summary["tasks"])
            or summary["task_count"] != len(tasks) or summary["completed_count"] != len(tasks)):
        raise ValueError(f"{folder.name} 缺题、重复、超时或执行失败")
    model = summary["runner"]
    require_models(model["backend"], model["model"], config)
    if len({r["skill_sha256"] for r in rows.values()}) != 1:
        raise ValueError("同一轮内技能发生变动")
    expected_panel = [f"{b}:{m}" for b, m in config["models"]]
    p0 = {r["id"] for r in load_rubric_config()["rubrics"] if r["tier"] == "P0"}
    result = {}
    for tid, task in tasks.items():
        row = rows[tid]
        if row["skill"] != task["skill"] or row["split"] != task["split"]:
            raise ValueError(f"{tid} 技能或分组不匹配")
        raw = (folder / "answers" / (tid + ".md")).read_text(encoding="utf-8")
        ev, numbers = _score(task, row, raw)
        judge = ev["judge"]
        if judge["panel"] != expected_panel:
            raise ValueError(f"{tid} 实际裁判与记录不一致")
        disputes = judge.get("panel_disagreements", [] if len(expected_panel) == 1 else None)
        if (not isinstance(disputes, list) or any(not isinstance(d, str) for d in disputes)
                or {d.split("(")[0] for d in disputes} & p0 != set(judge.get("p0_disputes", {}))):
            raise ValueError(f"{tid} 裁判分歧记录缺失或不一致")
        result[tid] = {
            "body_sha256": ev["body_sha256"],
            "depth": {k: vote["score"] for k, vote in ev["items"].items() if vote["tier"] == "S"},
            "score": ev["total_score"], "verdict": ev["verdict"],
            "p0": [r["id"] for r in ev["p0_fails"]], "p1": [r["id"] for r in ev["p1_fails"]],
            "disputes": disputes,
            "numeric_errors": [numbers["error"]] if "error" in numbers else
                              [r["field"] for r in numbers["items"] if not r["passed"]],
            "seconds": row["duration_s"],
        }
    settings = {k: summary[k] for k in ("runner", "runner_effort", "runner_timeout_s")}
    identity = {"skill_sha256": next(iter(rows.values()))["skill_sha256"],
                "prompts": {tid: row["prompt_sha256"] for tid, row in rows.items()}}
    return summary["run_id"], settings, identity, result


def _score_conflicts(baseline, candidate):
    """Compare all rounds of the same task, including repeats in a different order."""
    observations = {}
    for side, rows in (("baseline", baseline), ("candidate", candidate)):
        for i, row in enumerate(rows, 1):
            digest = row.get("body_sha256")
            if digest:
                observations.setdefault(digest, []).append({
                    "side": side, "round": i, "score": row["score"], "verdict": row["verdict"],
                })
    return {digest: rows for digest, rows in observations.items()
            if len({(r["score"], r["verdict"]) for r in rows}) > 1}


def decide(tasks, pairs):
    """Treat tasks as units. Repeated completions are not extra independent tasks."""
    if len(pairs) < POLICY["min_rounds"]:
        raise ValueError("至少需要两轮配对结果")
    block, hold, details = [], [], {}
    p0 = {r["id"] for r in load_rubric_config()["rubrics"] if r["tier"] == "P0"}
    for tid, task in tasks.items():
        a = [x[tid] for x, _ in pairs]
        b = [y[tid] for _, y in pairs]
        change = round(mean(y["score"] - x["score"] for x, y in zip(a, b)), 6)
        depth = {k: round(mean(y["depth"][k] - x["depth"][k] for x, y in zip(a, b)), 2)
                 for k in a[0].get("depth", {})}
        old = {key for r in a for key in r["p0"] + r.get("p1", [])}
        new = {key for r in b for key in r["p0"] + r.get("p1", [])}
        conflicts = _score_conflicts(a, b)
        details[tid] = {"split": task["split"], "baseline": a, "candidate": b, "delta": change,
                        "new_failures": sorted(new - old), "resolved": sorted(old - new),
                        "depth_delta": depth, "score_conflicts": conflicts}
        if conflicts:
            hold.append(f"{tid} 相同正文的评分或裁决不一致")
        if any(r["p0"] or r["verdict"] == "REJECT" for r in b):
            block.append(f"{tid} 候选出现硬伤或被拒")
        if any(r["numeric_errors"] for r in b):
            block.append(f"{tid} 候选核算未通过")
        if sum(r["verdict"] == "PASS" for r in b) < sum(r["verdict"] == "PASS" for r in a):
            block.append(f"{tid} 通过次数下降")
        if change < -POLICY["max_task_drop"]:
            block.append(f"{tid} 退步 {abs(change):g} 分")
        if any(d.split("(")[0] in p0 for r in a + b for d in r["disputes"]):
            hold.append(f"{tid} 裁判对硬伤有分歧")
        if any(r["verdict"] == "REVISE" for r in b):
            hold.append(f"{tid} 候选仍需修订")
    gains = {s: round(mean(d["delta"] for d in details.values() if d["split"] == s), 6)
             for s in ("dev", "validation")}
    delta = round(mean(d["delta"] for d in details.values()), 6)

    def round_deltas(ids):
        return [round(mean(y[t]["score"] - x[t]["score"] for t in ids), 6) for x, y in pairs]

    rounds = round_deltas(tasks)
    validation_rounds = round_deltas([t for t in tasks if tasks[t]["split"] == "validation"])
    # A single unusually large improvement must not mask losses on the remaining tasks.
    without_best = round(mean(sorted(d["delta"] for d in details.values())[:-1]), 6)
    if delta < POLICY["min_mean_gain"]:
        hold.append("平均增益不足")
    if gains["validation"] <= 0:
        hold.append("公开验证题无正增益")
    if sum(r > 0 for r in rounds) * 2 <= len(rounds):
        hold.append("正增益轮次未过半")
    if sum(r > 0 for r in validation_rounds) * 2 <= len(validation_rounds):
        hold.append("公开验证题正增益轮次未过半")
    if without_best < 0:
        hold.append("去掉增益最大的一题后平均分下降")
    return {"decision": "BLOCK" if block else ("HOLD" if hold else "REVIEW"),
            "reasons": block + hold, "policy": POLICY, "delta": delta, "split_delta": gains,
            "round_deltas": rounds, "validation_round_deltas": validation_rounds,
            "delta_without_best_task": without_best, "tasks": details}


def evaluate(skill, dirs, calibration):
    tasks = suite(skill)
    if len(dirs) < POLICY["min_rounds"]:
        raise ValueError("至少需要两轮基线与候选")
    protocol = rel.benchmark_hash()
    first = json.loads((dirs[0][0] / "summary.json").read_text(encoding="utf-8"))
    if "rsi_pair" not in first:
        raise ValueError("缺少配对记录，请使用本版 rsi 生成的完整实验")
    plan = first["rsi_pair"]["plan"]
    if (not plan["experiment_id"] or plan["skill"] != skill or plan["rounds"] != len(dirs)
            or plan["tasks"] != {tid: t["split"] for tid, t in tasks.items()}):
        raise ValueError("须按原实验计划提供完整轮次和题目")
    config = first["judge_config"]
    if config["sha256"] != rel.judge_hash():
        raise ValueError("裁判版本不匹配")
    status = rel.require_calibration(calibration, config)
    ids, pairs, identities = [], [], {}
    settings = None
    for i, row in enumerate(dirs, 1):
        scores = []
        for side, folder in zip(("baseline", "candidate"), row):
            expected = {"plan": plan, "round": i, "side": side}
            uid, setup, identity, results = _load_run(folder, tasks, protocol, config, expected)
            if identity["skill_sha256"] != plan[side + "_sha256"]:
                raise ValueError("实测技能与计划不匹配")
            if uid in ids or (settings is not None and settings != setup):
                raise ValueError("重复运行记录或模型、推理参数、超时不同")
            if identities.setdefault(side, identity) != identity:
                raise ValueError(f"{side} 不同轮次技能或输入不一致")
            settings = setup
            ids.append(uid)
            scores.append(results)
        pairs.append(tuple(scores))
    if identities["baseline"]["skill_sha256"] == identities["candidate"]["skill_sha256"]:
        raise ValueError("待测技能内容无变化，不能将采样噪声当作改进")
    return dict(decide(tasks, pairs), skill=skill, plan=plan, protocol_sha256=protocol, judge_config=config,
                calibration=status, settings=settings, identities=identities,
                baseline_runs=ids[0::2], candidate_runs=ids[1::2])


def _experiment(args, panel):
    tasks = suite(args.skill)
    if args.rounds < POLICY["min_rounds"] or min(args.judge_timeout, args.runner_timeout) <= 0:
        raise ValueError("轮数不足或超时非正数")
    path = Path("skills") / (args.skill + ".md")
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", args.base_ref + "^{commit}"],
        cwd=rel.ROOT, text=True).strip()
    base = subprocess.check_output(["git", "show", commit + ":" + path.as_posix()],
                                   cwd=rel.ROOT, text=True, encoding="utf-8")
    candidate = (args.candidate_file or rel.ROOT / path).read_text(encoding="utf-8")
    if not base.strip() or not candidate.strip():
        raise ValueError("技能文件为空")
    config = rel.judge_config(args.judge_backend, args.judge_model, panel, args.judge_effort, args.judge_timeout)
    n = len(tasks) * 2 * args.rounds
    plan = dict(skill=args.skill, rounds=args.rounds, base_commit=commit, baseline_sha256=rel.sha(base),
                candidate_sha256=rel.sha(candidate), changed=base != candidate,
                tasks={tid: t["split"] for tid, t in tasks.items()},
                generations=n, judge_calls_before_retries=n * 3 * len(config["models"]))
    if not args.plan:
        plan["experiment_id"] = uuid.uuid4().hex
    print(json.dumps(plan, ensure_ascii=False, indent=2), flush=True)
    if args.plan:
        return {"decision": "PLAN", "plan": plan}
    if base == candidate:
        raise ValueError("候选技能与基线相同，请检查 --base-ref 或 --candidate-file")
    require_models(args.runner_backend, args.runner_model, config)
    if not args.calibration:
        raise ValueError("需要 --calibration 指定完整的校准记录")
    rel.require_calibration(args.calibration, config)
    pairs = []
    # Freeze both versions before the first call. The evaluator and tools never come from the candidate.
    with tempfile.TemporaryDirectory(prefix="aib_pair_") as tmp:
        for side, content in (("A", base), ("B", candidate)):
            dest = Path(tmp) / side / path.name
            dest.parent.mkdir()
            dest.write_text(content, encoding="utf-8")
        for i in range(args.rounds):
            dirs = {}
            for side in ("AB" if i % 2 == 0 else "BA"):
                result = runner.run_benchmark(
                    label=f"rsi-{args.skill}-{i+1}-{side}", track="pack", task_ids=list(tasks),
                    rsi_pair={"plan": plan, "round": i+1, "side": "baseline" if side == "A" else "candidate"},
                    skill_override_dir=Path(tmp) / side, numbers=True, update_leaderboard=False,
                    runner_backend=args.runner_backend, runner_model=args.runner_model,
                    runner_effort=args.runner_effort, runner_timeout=args.runner_timeout,
                    judge_backend=args.judge_backend, judge_model=args.judge_model, judge_panel=panel,
                    judge_effort=args.judge_effort, judge_timeout=args.judge_timeout)
                if result["completed_count"] != len(tasks):
                    raise ValueError(f"{result['run_id']} 不完整，停止后续轮次")
                dirs[side] = runner.RUNS_DIR / result["run_id"]
            pairs.append((dirs["A"], dirs["B"]))
    result = evaluate(args.skill, pairs, args.calibration)
    if result["plan"] != plan:
        raise ValueError("实测计划与原始计划不匹配")
    return result


def _execute(args, action):
    try:
        result = action()
    except (OSError, KeyError, TypeError, ValueError, IndexError, subprocess.SubprocessError) as exc:
        result = {"decision": "INVALID", "reasons": [str(exc)]}
    if args.output_json or result["decision"] != "PLAN":
        path = Path(args.output_json) if args.output_json else runner.RUNS_DIR / (
            "decision-" + dt.datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".json")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"复核记录 {path}")
    if "delta" in result:
        for tid, info in result["tasks"].items():
            print(f"{tid} {info['split']}  Δ {info['delta']:+.2f}  新增 {info['new_failures']}  消除 {info['resolved']}")
        print(f"去掉增益最大的一题后平均 Δ {result['delta_without_best_task']:+.2f}")
        print(f"平均 Δ {result['delta']:+.2f}  分组 {result['split_delta']}  逐轮 {result['round_deltas']}")
        print(f"验证题逐轮平均 Δ {result['validation_round_deltas']}")
    print(result["decision"], " / ".join(result.get("reasons", [])))
    return 0 if result["decision"] == "PLAN" else EXIT[result["decision"]]


def experiment(args, panel):
    return _execute(args, lambda: _experiment(args, panel))


def replay(args, resolve):
    def check():
        if len(args.baseline) != len(args.candidate):
            raise ValueError("两侧轮数不一致")
        pairs = [(resolve(a), resolve(b)) for a, b in zip(args.baseline, args.candidate)]
        return evaluate(args.skill, pairs, args.calibration)
    return _execute(args, check)
