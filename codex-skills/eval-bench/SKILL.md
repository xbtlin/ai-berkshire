---
name: eval-bench
description: "AI Berkshire skill: 投研自动化评测与模型基准：/eval-bench. Source: skills/eval-bench.md."
---

## Codex adapter note

This skill is generated from `skills/eval-bench.md` so Claude Code and Codex users share one canonical workflow.

- Treat `$ARGUMENTS` as the user's request in the current Codex thread.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- If the source uses Claude Code team orchestration (TeamCreate, TaskCreate, TaskUpdate, SendMessage, TeamDelete) and this client has no equivalent, run each role as an independent parallel subagent (or sequentially if subagents are unavailable), collect each role's full report directly, and skip team creation, messaging, shutdown and cleanup steps. Keep every role's research requirements unchanged.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# 投研自动化评测与模型基准：/eval-bench

用于对 AI Berkshire 产出的研究报告执行**去劣质检**，以及在更换 **模型 + Harness（如不同模型、精简版 Skill、Claude Code / Codex / Antigravity）** 后跑完 Benchmark 出 0–100 综合分与横向盲测对比。

参数：`$ARGUMENTS`

---

## 核心原则

1. **先去劣、再拉分**：10 条 P0 致命硬伤（数字自相矛盾/10 倍数量级错、编造或沿用过期旧报告、口径错配、或然写必然、无实质反方论证、隐私/死链等）直接判 `REJECT` 且封顶 ≤45 分（≥2 条封顶 ≤30 分）；零 P0 后按「基础合格 45 分 + 0–5 锚定深度 55 分」拉开中端与旗舰模型差距。
2. **超时与研报质量严格分离**：Runner 超时记为 `TIMEOUT`（不混计入研报 P0 硬伤），重型思考模型默认给予 `--runner-timeout 900` 秒预算，杜绝因限时过紧误伤强模型。
3. **跨家族独立裁判与防幻觉取证**：裁判模型须与待测模型保持独立（支持 `--judge-panel` 跨家族多裁判聚合，同家族单裁判自动输出告警）；所有 `FAIL` 判定与 `S 级 ≥ 4 分` 均须附逐字原文 `quote` 并由程序反查原文。
4. **防泄露隔离沙箱**：跑 Benchmark 时，`evals/runner.py` 自动构建干净沙箱，仅挂载 `skills/`、`tools/`、`CLAUDE.md`、`AGENTS.md`，彻底移除 `reports/` 与 `evals/`；裁判专用高阶考核点 `deep_checkpoints` 严禁透给待测模型。

---

## 四种标准用法（按用户输入直接执行，无需多余确认）

### 1. 单篇报告体检（`/eval-bench check <报告路径> [选项]`）

发布报告或修改文稿前执行，输出 `PASS / REVISE / REJECT`、0–100 综合分及带原句的修订清单：

```bash
python3 evals/run_eval.py check <报告路径> \
  [--profile deep-research|earnings|checklist|wechat] \
  [--judge-backend agy|claude|claude-mm|codex|openai|anthropic] \
  [--judge-model <裁判模型>] \
  [--judge-panel agy:gemini-4-neon-medium,claude-mm:default] \
  [--l1-only] [--strict]
```

- 仅做 0 成本格式/隐私/死链/中文加粗/表内算术快检时加 `--l1-only`。
- 若输出 `REJECT` 或 `REVISE`，直接按 P0/P1 清单定位原文并协助用户逐项修复。

### 2. 给新「模型 + Harness」跑 Benchmark 出综合分（`/eval-bench run ...`）

当用户说“测一下这套模型+harness”“给某某模型跑个分”“对比改完 skill 后的分数”时执行：

```bash
python3 evals/run_eval.py run \
  --label "<组合名称，如 agy-gemini4-carbon-skills>" \
  --runner-backend <agy|claude|claude-mm|codex|openai|anthropic> \
  --runner-model "<待测模型名>" \
  --track <pack|live|all> \
  --runner-timeout 900 \
  --judge-backend <独立裁判后端> \
  --judge-model "<固定裁判模型>" \
  [--judge-panel <可选：跨家族多裁判面板>] \
  [--tasks PACK-01,PACK-02] \
  [--skills-dir <可选：自定义待测 skills 目录>]
```

- `--track pack`（默认）：跑 6 道去剧透、永久不漂移的闭卷高难陷阱题（含财报口径、旧报告污染、可转债烧钱、公众号改写、8x PE 价值陷阱、四源渠道压货侦查）。
- `--track live`：跑 4 道真实联网端到端实战题（美股/港股/A股/次新稀缺标的），测整套 Harness 的检索、验算与长文产出能力。
- `--track all`：跑齐全部 10 题，结果自动写入 `evals/runs/<run_id>/summary.json` 并刷新 `evals/LEADERBOARD.md`。

### 3. 两套「模型 + Harness」横评与成对盲测（`/eval-bench compare <runA> <runB>`）

```bash
python3 evals/run_eval.py compare <run_id_A> <run_id_B> \
  --pairwise \
  --judge-backend <独立裁判后端> \
  --judge-model "<固定裁判模型>"
```

- 输出逐题分数差、完成度、去劣通过率、P0 研报硬伤数、深度均分（/55）与耗时对比。
- 加 `--pairwise` 时，对双方均未 `REJECT`/`ERROR` 的同题自动执行**位置交换双轮盲测（甲乙互换）**，消除大模型位置偏见。

### 4. 裁判自身盲测校准（`/eval-bench calibrate`）

每次修改 `evals/rubrics/core.json` 或切换默认裁判模型前，必须先跑 20 篇零泄露盲测校准集（程序强制不传 `note`）：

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
1. 综合裁决与关键数字（完成度与超时数、完赛均分、去劣通过率、P0 研报硬伤数、深度均分 `/55`、耗时）；
2. 若命中 P0/P1 缺陷，逐条列出 Rubric 编号、原文片段与修改方向；
3. 附对应产物路径（如 `evals/LEADERBOARD.md`、`evals/EVAL_REPORT-20261206.md`、`evals/runs/<run_id>/summary.json`）。
