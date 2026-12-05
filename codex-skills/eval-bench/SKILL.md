---
name: eval-bench
description: "AI Berkshire skill: 投研自动化评测与模型基准：/eval-bench. Source: skills/eval-bench.md."
---

## Codex adapter note

This skill is generated from `skills/eval-bench.md` so Claude Code and Codex users share one canonical workflow.

- Treat `$ARGUMENTS` as the user's request in the current Codex thread.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# 投研自动化评测与模型基准：/eval-bench

用于对 AI Berkshire 产出的研究报告执行**去劣质检**，以及在更换 **模型 + Harness（如不同模型、精简版 Skill、Claude Code / Codex / Antigravity）** 后跑完 Benchmark 出 0–100 综合分与横向盲测对比。

参数：`$ARGUMENTS`

---

## 核心原则

1. **先去劣、再选优**：任何命中 P0 致命硬伤（数字自相矛盾/数量级错 10 倍、编造或抄旧报告、把或然写成必然、无实质反方论证、隐私/死链等）的报告直接判 `REJECT` 且总分封顶 ≤50 分。
2. **禁止自评同源偏见**：跑模型评测时，裁判模型（`--judge-model`）须与待测模型（`--runner-model`）保持独立；换模型横评时全场锁定同一个裁判版本。
3. **强制原句取证**：大模型裁判所有 `FAIL` 判定与深度项 `3 分` 均须附带逐字原文 `quote`，并由程序反查原文防止裁判幻觉。
4. **沙箱防泄露**：跑 Benchmark 时，`evals/runner.py` 会自动建立干净沙箱，仅挂载 `skills/`、`tools/`、`CLAUDE.md`、`AGENTS.md`，彻底移除 `reports/` 与 `evals/`，杜绝待测 Harness 偷看历史成品。

---

## 四种标准用法（按用户输入直接执行，无需多余确认）

### 1. 单篇报告体检（`/eval-bench check <报告路径> [选项]`）

发布报告或修改文稿前执行，输出 `PASS / REVISE / REJECT`、0–100 综合分及带原句的修订清单：

```bash
python3 evals/run_eval.py check <报告路径> \
  [--profile deep-research|earnings|checklist|wechat] \
  [--judge-backend agy|claude|claude-mm|codex|openai|anthropic] \
  [--judge-model <裁判模型>] \
  [--l1-only] [--strict]
```

- 仅做 0 成本格式/隐私/死链/中文加粗/表内算术快检时加 `--l1-only`。
- 若输出 `REJECT` 或 `REVISE`，直接按 P0/P1 清单定位原文并协助用户逐项修复。

### 2. 给新「模型 + Harness」跑 Benchmark 出综合分（`/eval-bench run ...`）

当用户说“测一下这套模型+harness”“给某某模型跑个分”“对比改完 skill 后的分数”时执行：

```bash
python3 evals/run_eval.py run \
  --label "<组合名称，如 opus55-research-v2>" \
  --runner-backend <agy|claude|claude-mm|codex|openai|anthropic> \
  --runner-model "<待测模型名>" \
  --track <pack|live|all> \
  --judge-backend <独立裁判后端> \
  --judge-model "<固定裁判模型>" \
  [--tasks PACK-01,PACK-02] \
  [--skills-dir <可选：自定义待测 skills 目录>]
```

- `--track pack`（默认）：跑 4 道永久不漂移的闭卷高难陷阱题（约 3–8 分钟），最适合快速迭代 Skill 指令与模型推理对比。
- `--track live`：跑 4 道真实联网端到端实战题（美股/港股/A股/次新稀缺标的），测整套 Harness 的检索、验算与长文产出能力。
- `--track all`：跑齐全部 8 题，结果自动写入 `evals/runs/<run_id>/summary.json` 并刷新 `evals/LEADERBOARD.md`。

### 3. 两套「模型 + Harness」横评与成对盲测（`/eval-bench compare <runA> <runB>`）

```bash
python3 evals/run_eval.py compare <run_id_A> <run_id_B> \
  --pairwise \
  --judge-backend <独立裁判后端> \
  --judge-model "<固定裁判模型>"
```

- 输出逐题分数差、去劣通过率、P0 翻车数、深度均分与耗时对比。
- 加 `--pairwise` 时，对双方均未 `REJECT` 的同题自动执行**位置交换双轮盲测（甲乙互换）**，消除大模型位置偏见。

### 4. 裁判自身校准（`/eval-bench calibrate`）

每次修改 `evals/rubrics/core.json` 或切换默认裁判模型前，必须先跑真实历史正反校准集：

```bash
python3 evals/run_eval.py calibrate \
  --judge-backend <裁判后端> \
  --judge-model "<裁判模型>" \
  --output-json /tmp/calibration_result.json
```

上岗验收线：**劣质拦截率 ≥ 85%（目标 ≥ 90%）、好报告误杀率 ≤ 15%（目标 ≤ 10%）、好坏报告均分差 ≥ 20 分**。

---

## 汇报规范

执行完成后，用简明纯中文汇报：
1. 综合裁决与关键数字（综合均分、去劣通过率、P0 翻车数、深度分、耗时）；
2. 若命中 P0/P1 缺陷，逐条列出 Rubric 编号、原文片段与修改方向；
3. 附对应产物路径（如 `evals/LEADERBOARD.md`、`evals/runs/<run_id>/summary.json`）。
