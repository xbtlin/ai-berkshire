# AI Berkshire 投研评测与 RSI 验证 · v3.3

评测解决两个问题。第一，修改有没有破坏已经成立的检查？第二，在同一模型、裁判、题目和预算下，这一个技能的改动有没有带来可重复的改善？

**离线回归自动执行。真实模型实验按需启动。最终由维护者决定是否合并。**

当前版本建议用于辅助复核。在最后一批独立构造的 40 条财务断言中，L1 抓到 10/20 条错误并误报 1 条。遇到自然语言推算、跨列表格、历史更正或跨单位换算时，请回到原文核验。

## 十年后，这家公司的利润是多少？

[两档评测指南](long_horizon/panel/README.md) · [逐公司预测与披露](long_horizon/panel/companies.md) · [原 12 家完整试跑](long_horizon/README.md)

| 场景 | 运行哪一档 | 正式实测的单版本开销 |
|---|---|---|
| 调整提示词、单位、字段或单个推演步骤后快速排错 | `forecast daily`，开发组 2 家固定、4 家轮换。每轮深入复核 1 份论证，6 轮覆盖 25 家 | 6 次生成 + 1 次盲评，约 5,300 个可见 token |
| 换模型、改评分或研究框架、快测结论不稳、合并发布或声称提升前 | `forecast full`，50 家，开发与公开验证各半。每份都核验数值并独立盲评 | 50 次生成 + 50 次盲评，约 157,000 个可见 token |

以下命令不调用模型。`--plan` 只看预算，不加参数则重算已保存的匿名数值答卷。只有用 `--live` 指定模型和独立裁判才能检验新方法。快测只用来发现问题，完整测试仍需查看基线、验证组和盈亏方向。估算按默认方法和历史答卷长度计算，未含重试和推理，A/B 两边都跑时预算约翻倍。

```bash
python3 -S evals/run_eval.py forecast daily --round 1 --plan
python3 -S evals/run_eval.py forecast daily --round 1
python3 -S evals/run_eval.py forecast full --output-json evals/runs/full-replay.json
```

固定答卷回放中，50 家有 27 家中位预测在实际利润的一半至两倍之间，7 家由盈转亏全部漏判。CI 额外复核三个历史起点共 96 题，按公司等权。详见 `evals/runs/offline/forecast-panel50.json` 和 `forecast-multi.json`。

## 从这里开始

在仓库根目录运行。离线流程只用 Python 标准库和 Git，CI 使用 Python 3.12。三篇校准材料来自旧提交，浅克隆需先运行 `git fetch --unshallow`。

```bash
# 与 GitHub Actions 运行相同的离线检查
python3 -S evals/offline.py

# 用现有完整研究版和精简版查看配对计划，不调用模型
python3 evals/run_eval.py rsi --skill investment-research \
  --candidate-file skills/investment-research-lite.md --plan
```

[离线工作流](../.github/workflows/research-evals.yml) 在 PR、推送主分支或手动触发时执行。检查包括单元测试、26 条数据审计用例、20 篇校准样本的确定性检查、228 条算式及引文样例，以及 16 篇故意残缺的模拟输出。运行摘要写入 `evals/runs/offline/` 和 Actions 摘要。CI 不需要模型密钥，模拟分数不进榜单。

| 想确认的事情 | 入口 | 如何读结果 |
|---|---|---|
| 数字、引文、判分、程序退出码是否正常 | `offline.py` | 测试实现与已知案例，不能推断模型质量 |
| 单篇报告哪里有问题 | `run_eval.py check` | 逐条看缺陷代码、原句和判定理由 |
| 裁判能否找到已知错误 | `run_eval.py calibrate --strict` | 看误杀、漏检和是否命中预标缺陷 |
| 某个技能是否值得保留 | `run_eval.py rsi` | 对照开发题、验证题、硬伤和重复轮次 |
| 现有证据能否重算出相同结论 | `run_eval.py gate` | 重读原始答案，复算确定性检查和分数，不再次调用模型 |
| 不同模型、工具或联网效果如何 | `run_eval.py run`、`compare` | 描述性比较，部分完赛和不同时限需单列 |

改动题目、评分规则或自动检查器时，先按[团队流程](TEAM.md)独立出题、复算与对抗测试。用 `python3 -S evals/meta_eval.py --split dev` 诊断开发集，冻结后再去掉 `--split dev` 看各组误报、漏检和 F1。CI 会列出每组混淆矩阵，新增任何一条误判都会失败。[本轮实验记录](verification/README.md)保留首次验证结果、公开回归和新一批独立样本的差别。

## 一次完整的技能实验

先写明改动假设，例如“先按日期核对现金余额，再计算债券到期资金缺口，且不得把可能转股写成自动转股”。在开发题上改一个技能，冻结候选后再看验证题。选择与待测模型不同家族的裁判。下面示范用已有的 OpenAI 兼容接口执行生成、用 Anthropic Messages 接口评阅。先在本地环境配置对应凭据、`RUNNER_MODEL` 和 `JUDGE_MODEL`，两者填写实际可用的固定型号。也可使用已有 CLI 后端。

真实调用会向选择的服务发送技能文本、材料、答卷或历史校准文章，并可能计费。只在可信工作区运行。切勿在不受信任的 PR 工作流中注入密钥。

```bash
# 1. 先在同一版本校准裁判。校准不合格时实验也会拒绝启动。
python3 evals/run_eval.py calibrate --strict --judge-backend anthropic \
  --judge-model "${JUDGE_MODEL:?请设置裁判型号}" \
  --output-json evals/runs/calibration.json

# 2. 只改变待测技能。首轮 A 再 B，次轮 B 再 A。
python3 evals/run_eval.py rsi --skill investment-research \
  --base-ref HEAD --candidate-file skills/investment-research-lite.md \
  --runner-backend openai --runner-model "${RUNNER_MODEL:?请设置待测型号}" \
  --judge-backend anthropic --judge-model "${JUDGE_MODEL:?请设置裁判型号}" \
  --rounds 2 --calibration evals/runs/calibration.json \
  --output-json evals/runs/decision.json
```

实际开发时，默认比较 `HEAD` 与工作树中同名的 `skills/<skill>.md`。候选已提交时，可用 `--base-ref origin/main` 或已知基线提交。执行器只从指定提交读取一份技能，不切换分支。工具、评分代码、工作区规则和材料来自当前评测版本。用同一份可信评测代码测两边，勿让候选同时改题或改判分。改评测协议时应重跑基线。

六道深度研究题、两轮、每轮两版，共生成 24 篇。单裁判每篇分三组评阅，预计 72 次裁判调用。首次完整校准再用 60 次，不含异常重试。用 `--plan` 查看不同技能和裁判面板的调用数。若使用 `--judge-panel`，校准和实验要使用相同的显式型号及顺序。

### 如何复核

决策 JSON 的 `baseline_runs` 和 `candidate_runs` 按轮次排列。下例中的 A1、A2、B1、B2 各替换为相应 run ID 或目录。每次运行保存 `evals/runs/<run_id>/answers/` 和 `summary.json`。复核必须使用同一实验的所有轮次，按原始顺序和基线、候选侧别配对。缺轮、反序、跨实验拼接或缺少配对记录时返回 `INVALID`。

```bash
python3 evals/run_eval.py gate --skill investment-research \
  --baseline A1 A2 --candidate B1 B2 \
  --calibration evals/runs/calibration.json \
  --output-json evals/runs/replayed.json
```

每题先跨轮次求平均分差（候选减基线），再对题目等权平均。报告给出逐题、逐轮、分组增益，新增与消除的评分缺陷、深度分项变化和耗时。另列去掉增益最大一题后的均值，用来识别单题影响。重复采样不会增加独立题目数。小样本的门槛是工程默认值，不能作为统计显著性的证据。

| 结论 | 退出码 | 默认条件与行动 |
|---|---:|---|
| `INVALID` | 2 | 漏题、超时、裁判错误、基线与候选内容相同、重复记录、配置不符、正文缺失或超出裁判阅读范围等。排除执行问题后再测 |
| `BLOCK` | 1 | 任一候选有 P0、拒稿、数字附页未通过、任一题通过次数下降，或单题平均退步超过 5 分。先修该题并补回归 |
| `HOLD` | 1 | 候选仍需修订、任一侧有 P0 裁判分歧、均分增益不足 2 分、验证集无正收益、全体或验证组正增益轮次未过半、去掉收益最大一题后平均分下降，或同题重复正文得到不同分数或裁决。保留原版 |
| `REVIEW` | 0 | 至少两轮，完整通过以上条件。维护者复核最差题与最大增益题，决定是否接受 |
| `PLAN` | 0 | 仅预算预览。自动化必须检查 `decision` 字段 |

[规则实现](rsi.py) 不会修改生产技能、更新基线、推送或自动合并。复核会校验指纹、重算数字、L1 与总分，并核对保存的裁判条目。它不重新判读语义，也不提供防恶意篡改的签名。需保留原始运行目录和可信代码版本，公开提交前另行检查隐私。

## 题库与核算

[题目与裁判参考](benchmark/tasks.json) 包含 16 道虚构公司的闭卷题和 4 道联网题。每次正式实验取指定技能的全部闭卷题，两组均须覆盖。公开验证题可被开发者看到，长期反复调优会产生过拟合。对重大变更建议另做未公开材料的盲审。新发现的失败案例先脱敏、冻结当时可用资料，明确正确与错误边界，再加入下一版开发集。

| 技能 | 开发题 | 公开验证题 |
|---|---|---|
| `investment-research` | 02 旧底稿、03 可转债、05 资本化与少数股东、14 回购与再投资 | 08 ADS 和持股重复计价、12 周期盈利与反推售价 |
| `earnings-review` | 01 单季与累计、调整口径、13 银行资本与资产质量 | 07 利润到现金的勾稽、09 订阅留存与事后公告 |
| `investment-checklist` | 06 返利重分类和压货 | 10 质押、并购与客户续约、15 关联表决与交割 |
| `wechat-article` | 04 供给约束和公开稿规范 | 11 汇率、渠道抽样与退货上限、16 酒店组合效应 |

普通 `run --track pack` 保留自由作答。加 `--numbers` 或使用 `rsi` 时，模型另交三个指定口径的数值。附页为末尾的 `metrics` 代码块，中间一行是 JSON 数组。程序把有效附页从正文剥离，按[可复算公式](numeric.py)用 Decimal 独立判定，绝对误差最多 0.01 个指定单位。百分数按百分数值填写。附页不能替代正文证据，格式错、缺项、十倍错或正负号错均不能晋级。附页问题会提示关注哪些指标，因此不与自由作答混排。

例如 PACK-03 的 80 亿港元可用现金是上次报表日余额。按题定的 12.5 个月匀速消耗假设，到期全额现金兑付后余额为 `80 − 1.8 × 7.8 × 12.5 / 6 − 65 = −14.25` 亿港元。只有在这组假设下才存在该缺口。转股是另一条路径，转股后的新增股占比与原股本增幅也不同。

联网题覆盖英伟达、快手、贵州茅台和 MiniMax。按各题指定截止日核对公开披露。外部资料会变动，联网题只作外部检验。临时工作区排除研报、评测代码及评测指南，闭卷请求关闭工具。CLI 能否强制隔离文件或网络取决于后端，请勿把临时目录当作安全沙箱。HTTP 文本接口本身不提供联网检索。

## 评分与裁判校准

[26 条评分规则](rubrics/core.json) 按[文体](rubrics/profiles.json)启用。10 条 P0 处理致命错误，1 项封顶 45 分，2 项及以上封顶 30 分，均拒稿。基础分 45 分，深度分 55 分。深度项逐条按 0–5 评分，按适用项归一。事实、逻辑、文风分组评阅。缺项、重复键、非法分数、失败或高分引文无法核实都会要求重评，仍不合格记为执行异常。

[校准清单](calibration/manifest.json) 含 10 篇好样本和 10 篇坏样本。裁判不接收标签和内部备注。完整校准按明细重算，需同时满足以下条件。

- 坏样本被拒稿或退修的比例至少 85%，好样本被拒稿的比例至多 15%，且至少 80% 好样本直接通过。
- 好坏样本平均分差至少 20 分。
- 至少 90% 的坏样本命中该篇预先标注的任一缺陷。只因其他问题退稿不能算找对错误。
- 预标缺陷逐条召回至少 75%。坏样本上所有报警中，至少 30% 对应预标缺陷，防止把每一项都判错。标签未穷尽所有问题，该占比不能当精确率。

以上为工程验收线。校准样本为空、正文重复或面板成员重复时提前报错，分数与裁决矛盾的记录无效。单篇模型评阅上限 8 万字符，双篇对比每篇 4 万字符，超长文章显式报错，避免截掉中间证据。

旧版[校准记录](calibration/latest_result.json)中，10 篇坏样本均被拦截，9 篇至少命中一项预标缺陷。BAD-01 的预标问题是股本十倍错误，旧版实际命中 R-L01 和 R-Q03。该记录仅供诊断，不能复用为新版校准凭证。离线 `--l1-only --strict` 只检查好样本及预标的确定性缺陷，不具有正式裁判资格。

## 其他入口

`check --fast` 发现 L1 致命错误后即停止，保留报告中的规则证据，不生成综合分。空文自动短路。加 `--strict` 时拒稿或 P0 有分歧都返回 1，需复核反对票理由和引文。两篇非空正文一致时，成对比较直接记平局。

```bash
python3 evals/run_eval.py check reports/英伟达/英伟达-research-20261122.md --l1-only
python3 evals/run_eval.py audit --split all
python3 evals/run_eval.py run --label trial --track pack --tasks PACK-02,PACK-03,PACK-05 \
  --runner-backend openai --runner-model "$RUNNER_MODEL" \
  --judge-backend anthropic --judge-model "$JUDGE_MODEL" --no-leaderboard
python3 evals/run_eval.py compare A1 B1 --pairwise \
  --judge-backend anthropic --judge-model "$JUDGE_MODEL"
```

`run` 未完赛返回 2，加 `--strict` 后有未通过题目或 P0 裁判分歧时返回 1。`compare` 要求相同题目集合，位置交换后两次意见不一致记作 `SPLIT`。一般跑分默认从本机记录重建榜单，临时试跑可用 `--no-leaderboard`。旧版测量见 [v3.1 报告](EVAL_REPORT-20261206.md)和[历史榜单](LEADERBOARD.md)，新旧协议的分数不直接比较。
