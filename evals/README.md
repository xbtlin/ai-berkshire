# AI Berkshire 自动化评测与基准系统（evals v3.1）

解决项目长期缺乏靠谱自动化评测的短板：用**三层 26 条 Rubrics（去劣硬伤封顶 + 基础合格 45 分 + 0–5 锚定深度分 55 分）** + **10 题去剧透双轨 Benchmark** + **防作弊沙箱与独立跨模型自动裁判**，让你在单篇发稿质检、改版 Skill 或更换「模型 + Harness」时，都能自动化跑出高区分度、可横向复现的综合评分。

> 完整方法论、v3.0 缺陷复盘（为何强模型曾因超时与天花板压缩拿低分）及全量多模型实测数据，见 **[自动化评测体系深度报告（2026-12-06）](EVAL_REPORT-20261206.md)**。

## 一、三层 Rubrics 与计分体系（v3.1）

完整定义见 [`rubrics/core.json`](rubrics/core.json)，4 套文体开关见 [`rubrics/profiles.json`](rubrics/profiles.json)（`deep-research` / `earnings` / `checklist` / `wechat`）。

- **第一层：P0 致命硬伤闸门（10 条，去劣核心）**
  - 数据与计算：`R-D01` 内部数字致命矛盾/数量级错乱、`R-D02` 编造或拿过期旧报告充一手证据、`R-D03` 核心口径错配（如受限现金/少数股东权益遗漏）、`R-D04` 基准一手事实锚点偏差
  - 逻辑与推断：`R-L01` 把或然写成必然、`R-L02` 结论与正文打架/单因归因、`R-L03` 单边预设立场无实质反方
  - 安全与工程：`R-S01` 隐私与本机路径泄漏、`R-S02` 死链空链或抽检未过、`R-S03` 输出残缺或截断（外部 Runner 超时单列为 `TIMEOUT`，不再混计入研报 P0 硬伤）
  - **封顶规则**：命中 1 条 P0 → 强制 `REJECT` 且总分封顶 ≤ 45；命中 ≥ 2 条 P0 → 强制 `REJECT` 且总分封顶 ≤ 30。
- **第二层：P1 基础合格项（10 条，基础分 0–45 分）**
  - L1 确定性检查（10 分）：`R-W04` 中文加粗与表格渲染、`R-W05` 基准日期与信源
  - L2 语义底线（35 分）：`R-Q01` 可证伪检验点、`R-Q02` 估值锚、`R-Q03` 事实推测分离与局部小算术、`R-Q04` 重大硬条款完整、`R-Q05` 信息密度、`R-W01` 去 AI 味、`R-W02` 去不必要中英夹杂、`R-W03` 公众号公开稿禁区（仅 `wechat` 生效，避免与内部 `earnings-review.md` 大师框架冲突）
- **第三层：S 级深度拉分项（6 条 × 0–5 锚定档，进阶分 0–55 分）**
  - `S-01` 核心胜负手抓准度、`S-02` 一手证据与对抗证伪、`S-03` 量化建模与情景桥接、`S-04` 隐含预期与安全边际、`S-05` 非共识增量洞察、`S-06` 决策可执行性与信噪比。
  - 档位锚定：`2 分` = 常规合格（普通 AI 即可做到）、`3 分` = 扎实有据、`4 分` = 机构级附注穿透/可复算底层建模、`5 分` = 极罕见买方顶尖水准。配合仅对裁判可见的隐藏高阶考核点 `deep_checkpoints`，彻底消除中端模型与旗舰模型挤在 90–96 分的天花板压缩。

裁判防幻觉与独立性机制：L2 拆成「事实与口径」「逻辑与深度」「文风与规范」3 组并行调用；所有 `FAIL` 与 `S 级 ≥ 4 分` 须附原文逐字 `quote` 并由 Python 反查原文验证；支持 `--judge-panel` 跨家族多裁判面板，同家族单裁判自动输出告警标记。

## 二、10 题去剧透双轨 Benchmark

定义见 [`benchmark/tasks.json`](benchmark/tasks.json)：

- **Track A：去剧透闭卷高难陷阱集（6 题，永久不漂移、100% 跨时间复现）**
  - `PACK-01` 财报口径变更 + SBC 超利润 + 卖方误导（`earnings-review`）
  - `PACK-02` 跨期过期旧底稿污染 + 应收/表外担保/监管问询闭环（`investment-research`）
  - `PACK-03` 受限算力保证金 + 持续烧钱与临期可转债双路径压力测试（`investment-research`）
  - `PACK-04` 深度底稿转公众号成稿去 AI 味与禁区合规（`wechat-article`）
  - `PACK-05` 表面 8.3x 低 PE 价值陷阱拆解：研发资本化还原 + 少数股东损益 + 所有者盈余与调整后 EV（`investment-research`）
  - `PACK-06` 四源隐蔽冲突侦查：返利重分类伪装毛利提升 + 单营收指标期权驱动渠道压货 + 大股东质押（`investment-checklist`）
- **Track B：开卷端到端实战集（4 题，真实联网 + 工具验算 + 长报告）**
  - `LIVE-01` 英伟达（美股 Checklist）、`LIVE-02` 快手（港股财报）、`LIVE-03` 贵州茅台（A 股深度）、`LIVE-04` MiniMax（稀缺 + 可转债稀释）

跑任何本机 Harness 前，`runner.py` 会自动建立干净隔离沙箱，只挂载 `skills/`、`tools/`、`CLAUDE.md`、`AGENTS.md`，彻底移除 `reports/` 与 `evals/`；闭卷提示词不再剧透陷阱，默认超时预算提升至 `900s` 以充分容纳重型推理模型。

## 三、常用命令（Python 3.7+ 零第三方依赖）

```bash
# 1. 单篇报告质检（0 成本 L1 快检 / 完整 L1+L2 评分 / 跨家族双裁判面板）
python3 evals/run_eval.py check reports/英伟达/英伟达-research-20261122.md --l1-only
python3 evals/run_eval.py check reports/英伟达/英伟达-research-20261122.md --judge-backend agy --judge-model gemini-4-neon-medium
python3 evals/run_eval.py check reports/英伟达/英伟达-research-20261122.md --judge-panel agy:gemini-4-neon-medium,claude-mm:default

# 2. 在 20 篇零泄露盲测历史校准集上校验裁判准度（绝不向裁判传 note）
python3 evals/run_eval.py calibrate --judge-backend agy --judge-model gemini-4-neon-medium

# 3. 跑「模型 + Harness」Benchmark 并刷新排行榜（evals/LEADERBOARD.md）
python3 evals/run_eval.py run --label agy-gemini4-carbon-skills \
  --runner-backend agy --runner-model gemini-4-carbon-medium --track pack \
  --runner-timeout 900 --judge-backend agy --judge-model gemini-4-neon-medium

# 4. 横评两套运行记录（支持位置交换双轮盲测）
python3 evals/run_eval.py compare <run_id_A> <run_id_B> --pairwise --judge-backend agy --judge-model gemini-4-neon-medium

# 5. 运行 report_audit.py 26 项确定性回归校验
python3 evals/run_eval.py audit --split all
```

也可以在 Claude Code / Codex / Antigravity 中直接通过专属测试技能 [`skills/eval-bench.md`](../skills/eval-bench.md) 一句话调用上述流程。

## 四、实测验收与深度报告

- 完整体系设计与实测复盘报告：[`EVAL_REPORT-20261206.md`](EVAL_REPORT-20261206.md)
- 跨「模型 + Harness」实测排行榜：[`LEADERBOARD.md`](LEADERBOARD.md)
- 20 篇零泄露盲测裁判校准记录：[`calibration/latest_result.json`](calibration/latest_result.json)
