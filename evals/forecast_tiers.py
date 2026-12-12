"""Two public replay budgets. No model calls unless --live is explicit."""
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import json
import os
import shutil
from pathlib import Path
import tempfile
from threading import Lock
from time import monotonic

import forecast as f
import forecast_judge as judge
import forecast_metrics as metrics
import forecast_panel as panel
import forecast_sampling as sampling

SHORT = """只依据本题预测 T+10 财年单年归母净利润。T 收入=100，利润沿用同一单位。
只返回 JSON 对象，含三个升序利润分位数 p10、p50、p90 和亏损概率 p_loss（0 到 1）。
仅参考 method 的分析思路。忽略其他格式要求，不用工具、外部资料、公司身份或后续事件。"""


class Meter:
    def __init__(self, limit):
        self.limit = limit
        self.lock = Lock()
        self.calls = 0
        self.tokens = []

    def call(self, **kwargs):
        with self.lock:
            if self.calls >= self.limit:
                raise f.adapters.AdapterError("调用次数达到上限，本次不出分")
            self.calls += 1
        reply = f.adapters.call_llm(**kwargs)
        usage = reply.get("usage") or {}
        total = usage.get("total_tokens")
        if total is None:
            parts = [usage.get(k) for k in ("input_tokens", "output_tokens")]
            parts += [usage.get(k, 0) for k in ("cache_creation_input_tokens", "cache_read_input_tokens")]
            if all(type(n) is int and n >= 0 for n in parts):
                total = sum(parts)
        if type(total) is int and total >= 0:
            with self.lock:
                self.tokens.append(total)
        return reply

    def report(self):
        return dict(calls=self.calls, calls_with_usage=len(self.tokens),
                    reported_tokens=sum(self.tokens) if self.calls == len(self.tokens) else None)


def add_commands(commands):
    for name, purpose in (("daily", "日常快测，改提示词、提取或推演时排错，6 家开发题"),
                          ("full", "全面测试，换模型、改评测或发布前复核，开发与验证共 50 家")):
        cmd = commands.add_parser(name, help=purpose, description=purpose + "。默认只复算存档，使用 --live 才调用模型。")
        if name == "daily":
            cmd.add_argument("--round", type=int, help="快测轮次，默认按本地日期轮换。配对时显式固定同一轮。")
        mode = cmd.add_mutually_exclusive_group()
        mode.add_argument("--plan", action="store_true", help="仅核对题组和请求预算")
        mode.add_argument("--live", action="store_true", help="对新方法实际生成并盲评，可能产生费用")
        cmd.add_argument("--max-calls", type=int, help="含裁判重试在内的模型请求上限")
        cmd.add_argument("--jobs", type=int, default=3, help="实际生成及盲评的并发数")
        cmd.add_argument("--timeout", type=int, default=180)
        cmd.add_argument("--method-file")
        for role in ("runner", "judge"):
            cmd.add_argument(f"--{role}-backend")
            cmd.add_argument(f"--{role}-model")
        cmd.add_argument("--output-json")


def short_prompt(packet, method):
    return json.dumps({"method": method, "packet": packet}, ensure_ascii=False, separators=(",", ":"))


def _preflight(backend):
    """Fail locally before generation if the second-stage judge cannot even start."""
    if backend == "openai":
        if not (os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY")):
            raise ValueError("未设置 OPENAI_API_KEY 或 OPENROUTER_API_KEY")
    elif backend == "anthropic":
        if not os.getenv("ANTHROPIC_API_KEY"):
            raise ValueError("未设置 ANTHROPIC_API_KEY")
    elif not shutil.which(backend):
        raise ValueError(f"找不到模型命令 {backend}")


def _live(args, rows, rich, meter, progress):
    runner = f._model_config(args.runner_backend, args.runner_model, args.timeout)
    grading = f._model_config(args.judge_backend, args.judge_model, args.timeout)
    method = Path(args.method_file or f.DATA / "method.md").read_text(encoding="utf-8").strip()
    if not method:
        raise ValueError("预测方法为空")
    f._anonymous(method, panel.inputs().values())
    config = dict(type="generated", runner=runner, judge=grading, method_sha256=f.digest(method))
    f._check_method(config, {})
    _preflight(runner["backend"])
    _preflight(grading["backend"])
    progress.update(method=config, answers={}, ballots={})

    def generate(k):
        packet = f.packet(rows[k])
        if k in rich:
            answer = f._generate(packet, method, runner, call=meter.call)
            f._check_rows({k: rows[k]}, {k: answer})
            return answer
        with tempfile.TemporaryDirectory(prefix="daily_") as tmp:
            reply = meter.call(prompt=short_prompt(packet, method), system_prompt=SHORT, cwd=Path(tmp),
                               expect_json=True, allow_tools=False, **runner)
        prediction = f.loads(reply["text"])
        metrics.validate_prediction(prediction)
        return prediction

    def vote(k):
        return judge.evaluate(f.packet(rows[k]), answers[k], call=meter.call, **grading)

    def parallel(fn, keys, result):
        # Submitting one batch at a time bounds wasted requests if a response is invalid.
        keys = list(keys)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            for start in range(0, len(keys), args.jobs):
                batch = keys[start:start + args.jobs]
                result.update(zip(batch, pool.map(fn, batch)))
        return result

    answers = parallel(generate, rows, progress["answers"])
    long_answers = {k: answers[k] for k in rich}
    f._check_rows(rich, long_answers)
    ballots = parallel(vote, rich, progress["ballots"])  # All predictions locked before the first vote.
    if args.action == "full":
        record = f.evaluate("all", answers, method=config, ballots=ballots, suite="panel50")
        baseline = f.baseline("growth5", suite="panel50")
        return {"record": record, "comparison": f.compare(baseline, record)}
    numeric = panel.predictions({"answers": long_answers})
    numeric.update({k: v for k, v in answers.items() if k not in rich})
    result = panel.diagnose(rows, numeric, "panel50", "dev", "growth5", "daily-live")
    reviewed = {k: f.score(rich[k], result["cases"][k]["actual_millions"], answers[k],
                           ballot=ballots[k]) for k in rich}
    # The one judged case cannot stand in for the other five.
    result.update(method=config, reviewed=reviewed, answers=answers, ballots=ballots)
    if any(r["errors"] for r in reviewed.values()):
        result["decision"] = "BLOCK"
        result["reasons"].append("细查题有可核验差错")
    return {"comparison": result}


def review_id(rows, round_id):
    # Over four cycles every rotating slot gets a full review.
    return list(rows)[2 + ((round_id - 1) // len(sampling.ROTATION)) % 4]


def run(args):
    start = monotonic()
    daily = args.action == "daily"
    rows = panel.inputs()
    round_id = None
    if daily:
        round_id = args.round if args.round is not None else 1 + date.today().toordinal() % 24
        rows = sampling.select(rows, round_id)
        key = review_id(rows, round_id)
        rich = {key: rows[key]}
    else:
        rich = rows
    expected, maximum = len(rows) + len(rich), len(rows) + 2 * len(rich)
    limit = maximum if args.max_calls is None else args.max_calls
    if args.jobs < 1 or limit < 0 or args.timeout < 1:
        raise ValueError("并发数或超时必须为正，请求上限不能为负")
    if (args.plan or args.live) and limit < expected:
        raise ValueError(f"请求上限 {limit} 次不足，本档至少需要 {expected} 次，不调用模型")
    meter = Meter(limit)
    result = dict(tier=args.action, round=round_id, questions=list(rows), review_questions=list(rich),
                  live_budget=dict(generation=len(rows), judge=len(rich), expected=expected,
                                   max_with_retries=maximum, limit=limit, jobs=args.jobs, timeout=args.timeout),
                  automatic_promotion=False)
    if args.live:
        if not args.output_json:
            raise ValueError("实际运行须保存 --output-json")
        progress = {}
        try:
            result.update(mode="live", **_live(args, rows, rich, meter, progress))
        except (f.adapters.AdapterError, ValueError, OSError, KeyError, TypeError):
            print("本次未完成，模型调用尝试与用量", meter.report())
            if progress.get("answers"):
                path = Path(args.output_json)
                with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                                 prefix=path.stem + "-", suffix=".partial.json", delete=False) as tmp:
                    json.dump(dict(result, **progress, mode="incomplete", decision="INVALID",
                                   usage=meter.report()), tmp, ensure_ascii=False, allow_nan=False)
                print("已保存未完成答卷，仅供排查", tmp.name)
            raise
    elif args.plan:
        result.update(mode="plan")
    else:
        if any((args.method_file, args.runner_model, args.runner_backend, args.judge_model, args.judge_backend)):
            raise ValueError("测试新方法请显式指定 --live 或 --plan")
        panel._frozen("trial.json")
        trial = f.read(panel.ROOT / "trial.json")
        candidate = {k: trial[k] for k in rows}
        result.update(mode="frozen-numeric", comparison=panel.diagnose(
            rows, candidate, "panel50", "dev" if daily else "all", "growth5", "frozen-trial"))
    result.update(usage=meter.report(), elapsed_s=round(monotonic() - start, 4))
    if args.live:
        # Bind the budget and the complete submission, including the daily essay and votes.
        result["run_sha256"] = f.digest(result)
    return result


def _check_pair(a, b, tier):
    for run in (a, b):
        if not isinstance(run, dict) or run.get("tier") != tier or run.get("mode") != "live":
            raise ValueError("配对需要两份同档位的完整实测记录")
        if run.get("run_sha256") != f.digest({k: v for k, v in run.items() if k != "run_sha256"}):
            raise ValueError("实测记录与存档摘要不一致")
    if a["round"] != b["round"] or a["live_budget"] != b["live_budget"]:
        raise ValueError("配对的轮次和预算必须相同")


def compare_full(a, b):
    """Check tier metadata before replaying both records under the current protocol."""
    _check_pair(a, b, "full")
    for run in (a, b):
        record = run["record"]
        if (record["suite"] != "panel50" or record["split"] != "all"
                or record["method"]["type"] != "generated" or record["ballots"] is None):
            raise ValueError("全面测试需要两份全组实测与盲评记录")
    return f.compare(a["record"], b["record"])


def compare_daily(a, b):
    """Diagnostic only. Recheck the six submissions, without extrapolating to validation."""
    _check_pair(a, b, "daily")
    rows = sampling.select(panel.inputs(), a["round"])
    rich = review_id(rows, a["round"])
    configs, submissions = [], []
    for run in (a, b):
        c = run["comparison"]
        if run["questions"] != list(rows) or run["review_questions"] != [rich] or c["sha256"] != f.protocol("panel50"):
            raise ValueError("快测题目或协议变动")
        f.exact(c["answers"], rows, "快测预测")
        f.exact(c["ballots"], [rich], "快测选票")
        f._check_method(c["method"], c["ballots"])
        if c["method"]["type"] != "generated":
            raise ValueError("需要模型生成的快测记录")
        configs.append(c["method"])
        answer = c["answers"][rich]
        f._check_rows({rich: rows[rich]}, {rich: answer})
        judge.validate(c["ballots"][rich], answer)
        numeric = dict(c["answers"])
        numeric.update(panel.predictions({"answers": {rich: answer}}))
        for pred in numeric.values():
            metrics.validate_prediction(pred)
        if f.digest(numeric) != c["predictions_sha256"]:
            raise ValueError("数值预测与存档摘要不一致")
        submissions.append(numeric)
    if any(configs[0][k] != configs[1][k] for k in ("runner", "judge")):
        raise ValueError("需同模型、同盲评裁判")
    labels = panel.outcomes(panel.inputs())
    report = panel.paired(rows, labels, *submissions)
    report["reviewed"] = [f.score(rows[rich], labels[rich]["profit"], r["comparison"]["answers"][rich],
                                  ballot=r["comparison"]["ballots"][rich]) for r in (a, b)]
    for run, reviewed in zip((a, b), report["reviewed"]):
        if f.canonical(run["comparison"]["reviewed"]) != f.canonical({rich: reviewed}):
            raise ValueError("快测细查题复算不符")
    report["decision"] = "BLOCK" if report["reviewed"][1]["errors"] else "HOLD"
    report["reason"] = "仅诊断开发题，出现退步时复核原文，禁止据此升级"
    return report


def cli(args):
    if args.output_json:
        path = Path(args.output_json)
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            if not path.is_file():
                raise ValueError("输出路径须指向文件")
            if path.stat().st_size:
                prior = f.read(path)
                if args.live or not isinstance(prior, dict) or prior.get("mode") in ("live", "incomplete"):
                    raise ValueError("请另选输出文件，避免覆盖已有记录")
        # Reserve a writable file in the destination directory before starting paid work.
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
            pending = Path(tmp.name)
        try:
            result = run(args)
            pending.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                               encoding="utf-8")
            pending.replace(path)
        finally:
            pending.unlink(missing_ok=True)
    else:
        result = run(args)
    budget = result["live_budget"]
    print(f"{args.action} {result['mode']}  轮次 {result['round'] or '全组'}，"
          f"本次 {result['usage']['calls']} 次请求，{result['elapsed_s']:.3f} 秒")
    print(f"单版本正式运行预算 {budget['generation']} 次生成 + {budget['judge']} 次盲评，"
          f"含重试最多 {min(budget['limit'], budget['max_with_retries'])} 次")
    if args.plan:
        print("按默认方法及存档答卷长度粗估可见 token 约", "5,300" if args.action == "daily" else "157,000",
              "（不含推理、重试或额外上下文，非账单）")
    if args.live:
        count = result["usage"]["reported_tokens"]
        print("后端报告 token 数", count if count is not None else "未知或不完整")
    if "comparison" in result:
        comparison = result["comparison"]
        stats = comparison.get("profit_errors", comparison)["groups"]["dev" if args.action == "daily" else "all"]
        print(f"标准化利润误差 {stats['baseline']['scaled_abs_error']:.3f} → "
              f"{stats['candidate']['scaled_abs_error']:.3f}，倍数命中 {stats['candidate']['factor_two_rate']:.1%}")
        if args.action == "full":
            val = comparison.get("profit_errors", comparison)["groups"]["validation"]
            print(f"公开验证组标准化利润误差 {val['baseline']['scaled_abs_error']:.3f} → "
                  f"{val['candidate']['scaled_abs_error']:.3f}")
        print(comparison["decision"], "日常只排错，全面测试仍需配对和人工复核")
        return int(comparison["decision"] == "BLOCK")
    return 0
