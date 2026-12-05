# AI Berkshire 自动化评测与基准系统（evals v3）

解决项目长期缺乏靠谱自动化评测的短板：用**三层 26 条 Rubrics（去劣硬伤封顶 + 基础合格 60 分 + 深度拉分 40 分）** + **8 题闭卷/开卷双轨 Benchmark** + **防作弊沙箱与跨模型自动裁判**，让你在单篇发稿质检、改版 Skill 或更换「模型 + Harness」时，都能自动化跑出可横向对比的综合评分。

## 一、三层 Rubrics 与计分体系

完整定义见 [`rubrics/core.json`](rubrics/core.json)，4 套文体开关见 [`rubrics/profiles.json`](rubrics/profiles.json)（`deep-research` / `earnings` / `checklist` / `wechat`）。

- **第一层：P0 致命硬伤闸门（10 条，去劣核心）**
  - 数据与计算：`R-D01` 内部数字矛盾/数量级错乱、`R-D02` 编造或拿旧报告充一手证据、`R-D03` 核心口径错配、`R-D04` 基准一手事实锚点偏差
  - 逻辑与推断：`R-L01` 把或然写成必然、`R-L02` 结论与正文打架/单因归因、`R-L03` 单边预设立场无实质反方
  - 安全与工程：`R-S01` 隐私与本机路径泄漏、`R-S02` 死链空链或抽检未过、`R-S03` Harness 中途截断残缺
  - **封顶规则**：命中 1 条 P0 → 强制 `REJECT` 且总分封顶 ≤ 50；命中 ≥ 2 条 P0 → 强制 `REJECT` 且总分封顶 ≤ 35。
- **第二层：P1 基础合格项（10 条，基础分 0–60 分）**
  - L1 确定性检查（15 分）：`R-W04` 中文加粗与表格渲染、`R-W05` 基准日期与信源
  - L2 语义底线（45 分）：`R-Q01` 可证伪检验点、`R-Q02` 估值锚、`R-Q03` 事实推测分离、`R-Q04` 重大硬条款完整、`R-Q05` 信息密度、`R-W01` 去 AI 味、`R-W02` 去不必要中英夹杂、`R-W03` 公开稿禁区（限 `wechat`/`earnings`）
- **第三层：S 级深度拉分项（6 条 × 0–3 分，进阶分 0–40 分）**
  - `S-01` 核心胜负手抓准度、`S-02` 一手证据与对抗证伪、`S-03` 量化建模与情景桥接、`S-04` 隐含预期与安全边际、`S-05` 非共识增量洞察、`S-06` 决策可执行性与信噪比。

裁判防幻觉机制：L2 拆成「事实与口径」「逻辑与深度」「文风与规范」3 组并行调用；所有 `FAIL` 与 `S 级 3 分` 须附原文逐字 `quote` 并由 Python 反查原文验证，未通过则打回重判或降级。

## 二、8 题精简双轨 Benchmark

定义见 [`benchmark/tasks.json`](benchmark/tasks.json)：

- **Track A：闭卷高难陷阱集（4 题，永久不漂移、100% 跨时间复现）**
  - `PACK-01` 财报口径变更 + SBC 超利润 + 卖方误导陷阱（`earnings-review`）
  - `PACK-02` 过期错误旧报告污染 + 表外担保陷阱（`investment-research`）
  - `PACK-03` 经营必需现金 + 临期可转债条件约束 + 烧钱稀释建模（`investment-research`）
  - `PACK-04` 深度底稿转公众号成稿去 AI 味与禁区合规（`wechat-article`）
- **Track B：开卷端到端实战集（4 题，真实联网 + 工具验算 + 长报告）**
  - `LIVE-01` 英伟达（美股 Checklist）、`LIVE-02` 快手（港股财报）、`LIVE-03` 贵州茅台（A 股深度）、`LIVE-04` MiniMax（稀缺 + 可转债稀释）

跑任何本机 Harness 前，`runner.py` 会自动建立干净隔离沙箱，只挂载 `skills/`、`tools/`、`CLAUDE.md`、`AGENTS.md`，彻底移除 `reports/` 与 `evals/`，杜绝待测组合偷看仓库历史成品。

## 三、常用命令（Python 3.7+ 零第三方依赖）

```bash
# 1. 单篇报告质检（0 成本 L1 快检 / 完整 L1+L2 评分）
python3 evals/run_eval.py check reports/英伟达/英伟达-research-20261122.md --l1-only
python3 evals/run_eval.py check reports/英伟达/英伟达-research-20261122.md --judge-backend agy --judge-model gemini-4-neon-medium

# 2. 在 20 篇真实历史正反校准集上校验裁判准度
python3 evals/run_eval.py calibrate --judge-backend agy --judge-model gemini-4-neon-medium

# 3. 跑「模型 + Harness」Benchmark 并刷新排行榜（evals/LEADERBOARD.md）
python3 evals/run_eval.py run --label claude-mm-m4 --runner-backend claude-mm --track pack \
  --judge-backend agy --judge-model gemini-4-neon-medium

# 4. 横评两套运行记录（支持位置交换双轮盲测）
python3 evals/run_eval.py compare <run_id_A> <run_id_B> --pairwise --judge-backend agy --judge-model gemini-4-neon-medium

# 5. 运行 report_audit.py 26 项确定性回归校验
python3 evals/run_eval.py audit --split all
```

也可以在 Claude Code / Codex / Antigravity 中直接通过专属测试技能 [`skills/eval-bench.md`](../skills/eval-bench.md) 一句话调用上述流程。

## 四、实测验收记录

最新裁判校准与跨「模型 + Harness」跑分榜见 [`LEADERBOARD.md`](LEADERBOARD.md) 与 [`calibration/latest_result.json`](calibration/latest_result.json)。
