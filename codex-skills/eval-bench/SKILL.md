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
4. **保护验证集**。调试时只看开发题。冻结候选后跑完整配对，保留失败轮次和原始答案。临时工作区排除报告和评分代码，后端的网络和文件权限仍需单独控制。

---

## 迭代评测体系（`/eval-bench team`）

当用户要提高题库质量或评测精度时，读取项目中的 `evals/TEAM.md` 与 `evals/verification/README.md`。由协调者冻结基线、指标和预算，并行安排两名提出者、两名独立专家和两名用户测试者。若平台席位有限则分批执行，出题与验收仍要独立。至少完成两轮，先用开发题反驳假设，再用未参与调优的新样本验收。严禁将盲题或评分答案传给开发者。缺少隔离条件时明确标成公开回归。

```bash
python3 -S evals/meta_eval.py --split dev
# 冻结候选后核对全量回归与历史测试
python3 -S evals/offline.py
```

分别报告新旧误报、漏检、分组最差项、耗时与实际模型调用次数。若修复验证题暴露的问题，保留初次验证结果，重新出独立题。新误判、未解分歧或只有模拟评测时不能批准上线。

## 十年利润预测（`/eval-bench forecast`）

评估长期盈利能力时，按 `evals/long_horizon/panel/README.md` 选择两档。调整提示词、单位、字段或局部推演后，用 `python3 -S evals/run_eval.py forecast daily --round 1 --plan` 查看日常快测预算。开发题固定 2 家、轮换 4 家，6 轮覆盖 25 家。实测时每轮选 1 道轮换题做完整论证与独立盲评，其余 5 家仅做数值预测。单版本通常 7 次调用。快测只用于排错，A/B 必须同一轮。

换模型、改评分规则、研究框架发生变化、快测结论冲突、合并发布或宣称提升前，使用 `python3 -S evals/run_eval.py forecast full --plan`。全面测试覆盖 50 家，单版本通常 50 次生成和 50 次盲评。去掉 `--plan` 默认只复算冻结的数值答卷。检验新方法时按指南显式指定 `--live`、预测模型、异家族裁判、方法和输出文件，记录实际调用数及可用的 token 统计。未经授权不调用外部服务。真实推理、重试和工具开销可能不同。原 12 家试跑用 `forecast pilot` 复算。完整答卷及盲评锁定后才打开结局。公开历史回放可能受预训练记忆与存续样本偏差影响。

按开发组、验证组和全组报告相对两种基线的预测增益、标准化 WIS、区间命中、盈亏方向、利润倍数和最差案例。单列基期亏损组和基期非亏损组，指出结论是否受少数公司主导。区分程序验证 75 分、主观评审 25 分、其中与实际结果直接相关的 45 分。机械基线和无裁判运行不计算总分。只把 `REVIEW` 用作人工复核信号。

## 验证技能改动与 RSI

收到技能迭代验证请求时，先写清本轮假设和预期减少的缺陷。仅改变一个技能，保持评测代码、题库、裁判与预算固定。执行顺序见仓库根目录下的 `evals/README.md`。

```bash
python3 -S evals/offline.py
python3 evals/run_eval.py rsi --skill investment-research --base-ref HEAD --plan
```

计划默认读取 Git 基线和工作树同名技能。对已提交候选指定正确的 `--base-ref`，对另一文件用 `--candidate-file`。先核对题目、内容是否有改变和调用预算。仅要求离线检查或预算时，到此停止。实际跑分时使用用户指定或已配置的可用模型，避免将私有内容发送给未授权的服务。

```bash
python3 evals/run_eval.py calibrate --strict --judge-backend anthropic --judge-model "$JUDGE_MODEL" \
  --output-json evals/runs/calibration.json
python3 evals/run_eval.py rsi --skill investment-research --base-ref HEAD --rounds 2 \
  --runner-backend openai --runner-model "$RUNNER_MODEL" \
  --judge-backend anthropic --judge-model "$JUDGE_MODEL" \
  --calibration evals/runs/calibration.json --output-json evals/runs/decision.json
```

原样报告 `INVALID`、`BLOCK`、`HOLD` 或 `REVIEW`，列出逐轮及验证组分差、去掉最好一题后的变化、最差题原文与数值差错。用 `gate` 离线核对已有证据。只有 `REVIEW` 可提交人工复核，不自动上线。模拟运行、L1 通过或单次均分领先均不足以证明改善。

## 其他用法

### 1. 单篇报告体检（`/eval-bench check <报告路径> [选项]`）

发布报告或修改文稿前执行。需要节省调用时加 `--fast`，L1 有 P0 即停止，仅返回规则证据。`--strict` 在拒稿或面板有 P0 分歧时返回 1。完整模式输出 `PASS / REVISE / REJECT`、0–100 综合分及带原句的修订清单：

```bash
python3 evals/run_eval.py check <报告路径> \
  [--profile deep-research|earnings|checklist|wechat] \
  [--judge-backend agy|claude|claude-mm|codex|openai|anthropic] \
  [--judge-model <裁判模型>] \
  [--judge-panel agy:gemini-4-neon-medium,claude-mm:<固定型号>] \
  [--l1-only] [--fast] [--strict]
```

- 仅做 0 成本格式/隐私/死链/中文加粗/表内算术快检时加 `--l1-only`。
- 若输出 `REJECT` 或 `REVISE`，直接按 P0/P1 清单定位原文并协助用户逐项修复。

### 2. 给新「模型 + Harness」跑 Benchmark 出综合分（`/eval-bench run ...`）

当用户说“测一下这套模型+harness”“给某某模型跑个分”时执行：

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

- `--track pack`（默认）：跑 16 道冻结材料题。开发题为 PACK-01 至 06 及 13、14，公开验证题为 07 至 12 及 15、16。加 `--numbers` 另验 48 项独立核算，核算模式不进普通榜单。
- `--track live`：跑 4 道真实联网端到端实战题（美股/港股/A股/次新稀缺标的），测整套 Harness 的检索、验算与长文产出能力。
- `--track all`：跑齐全部 20 题，结果自动写入 `evals/runs/<run_id>/summary.json` 并刷新 `evals/LEADERBOARD.md`。

### 3. 两套「模型 + Harness」横评与成对盲测（`/eval-bench compare <runA> <runB>`）

```bash
python3 evals/run_eval.py compare <run_id_A> <run_id_B> \
  --pairwise \
  --judge-backend <独立裁判后端> \
  --judge-model "<固定裁判模型>"
```

- 输出逐题分数差、完成度、去劣通过率、P0 研报硬伤数、深度均分（/55）与耗时对比。
- 加 `--pairwise` 时，对双方均未 `REJECT`/`ERROR` 的同题自动执行**位置交换双轮盲测（甲乙互换）**，检查位置偏见。

### 4. 裁判自身盲测校准（`/eval-bench calibrate`）

评分规则、裁判模型或样本变更后，正式实验前要重新跑 20 篇校准样本。裁判不接收 `note` 和好坏标签。

```bash
python3 evals/run_eval.py calibrate \
  --judge-backend <裁判后端> \
  --judge-model "<裁判模型>" --strict \
  --output-json /tmp/calibration_result.json
```

正式校准要求坏样本拦截率 ≥ 85%、好样本误杀率 ≤ 15%、好样本直接通过率 ≥ 80%、好坏均分差 ≥ 20 分、坏样本预标原因命中率 ≥ 90%、逐条预标召回率 ≥ 75%，且坏样本报警中预标缺陷占比 ≥ 30%。

---

## 汇报规范

执行完成后，用简明英文汇报 (concise English summary; Chinese only when explicitly requested)：
1. 综合裁决与关键数字（完成度与超时数、完赛均分、去劣通过率、P0 研报硬伤数、深度均分 `/55`、耗时）；
2. 若命中 P0/P1 缺陷，逐条列出 Rubric 编号、原文片段与修改方向；
3. 附对应产物路径（如 `evals/LEADERBOARD.md`、`evals/EVAL_REPORT-20261206.md`、`evals/runs/<run_id>/summary.json`）。
