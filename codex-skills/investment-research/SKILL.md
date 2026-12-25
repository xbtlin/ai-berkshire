---
name: investment-research
description: "AI Berkshire skill: 投资研究：巴菲特-芒格-段永平-李录 四大师综合分析框架. Source: skills/investment-research.md."
---

## Codex adapter note

This skill is generated from `skills/investment-research.md` so Claude Code and Codex users share one canonical workflow.

- Codex does not expand argument placeholders; treat the user's current request in this thread as the arguments.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- If the source uses Claude Code team orchestration (TeamCreate, TaskCreate, TaskUpdate, SendMessage, TeamDelete) and this client has no equivalent, run each role as an independent parallel subagent (or sequentially if subagents are unavailable), collect each role's full report directly, and skip team creation, messaging, shutdown and cleanup steps. Keep every role's research requirements unchanged.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# 投资研究：巴菲特-芒格-段永平-李录 四大师综合分析框架

对 the user's current request 进行系统化投资研究分析。

## 研究框架

基于巴菲特、芒格、段永平、李录四位投资大师的方法论，按以下七个模块顺序执行研究：

### 前置步骤：AI研究偏见自觉（必须执行）

在开始研究前，先评估该公司的"AI可研究性"，识别潜在的数据偏见：

**信息丰富度评级**：
| 等级 | 特征 | AI研究陷阱 | 应对策略 |
|------|------|-----------|---------|
| A级（信息充裕） | 上市多年、券商覆盖多、媒体报道密集 | 共识过强，AI输出趋同于市场定价，alpha有限 | 重点做反面检验：聪明人为什么不买？被忽略的风险是什么？ |
| B级（信息适中） | 上市1-3年、覆盖有限、部分数据需推算 | AI可能用"合理推测"填补空白，看起来完整实则虚假确定性 | 每个推算数据标注置信度，区分"有据推算"和"凭空填充" |
| C级（信息稀缺） | 刚上市/冷门股/新兴市场、几乎无覆盖 | AI会因资料不足而过度保守，误判为"看不清=不好" | 用第一性原理提问（见下方），从有限信息中提取商业本质 |

**C级公司的第一性原理研究法**：
当公开资料不足时，不要试图拼凑出"看起来完整"的报告，而是聚焦以下底层问题：
1. 客户是谁？为什么付钱？有没有替代选择？
2. 复购靠什么驱动？是习惯、锁定、还是持续创造新价值？
3. 竞争对手拿100亿能复制这门生意吗？
4. 管理层做过什么关键决策？这些决策反映了什么判断力和价值观？

**偏见自查清单**（研究全程保持警惕）：
- [ ] 我的"确定性"感受是来自生意本质，还是来自资料数量？
- [ ] 如果把这家公司的资料量减少一半，我的结论会变吗？
- [ ] AI输出的分析是否与市场共识高度雷同？如果是，我的信息优势在哪？
- [ ] 是否存在"公开资料很少但生意本质极好"的可能性被低估了？

将信息丰富度评级结果写入报告开头，并在最终结论中注明"AI研究置信度"与"实际投资确定性"的区别。

### 第一步：数据收集

> **数据源规范**：参见 `skills/financial-data.md`。所有财务数据必须来自两个独立来源，误差>1%须标记。
> - 美股：macrotrends（主）+ stockanalysis（副）
> - 港股：aastocks（主）+ macrotrends ADR（副）
> - A股：东方财富（主）+ 巨潮资讯（副）

使用 Task 工具启动后台 Agent，从网络收集以下数据：

1. 收入结构：最近财年及近4季度分部收入、增速、毛利率
2. 财务指标：近5年收入、净利润、毛利率、经营利润率、自由现金流、现金储备
3. 竞争格局：对多产品线公司按核心产品/细分品类列出主要竞品与市场份额对比表
4. 商业模式与护城河：核心竞争优势来源
5. 技术能力：核心技术栈、研发投入
6. 管理层：创始人/CEO履历、持股比例、关键决策记录
7. 行业前景：TAM（总可寻址市场）、增长预测
8. 风险因素：地缘政治、监管、供应链等
9. 当前估值：市值、PE、PS、PEG、EV/Revenue
10. 多空双方核心论点

#### 数据交叉验证（必须执行，使用金融严谨性工具）

数据收集完成后，**必须调用 `tools/financial_rigor.py` 对关键数据进行程序化验证**，杜绝LLM心算误差。

**必须验证的数据点**：
- 总股本（从交易所、Yahoo Finance、StockAnalysis 等至少2个源确认）
- 当前股价和市值（**手动计算 股价×总股本 并与报告市值对比，防止单位错误**）
- 最近财年收入和净利润（从公司年报+至少1个第三方源确认）
- 现金储备和净现金（现金+短期投资-总债务，注意口径差异）
- 管理层持股比例（区分经济权益和投票权，注意AB股结构）

**强制验证步骤（使用Bash调用工具）**：

Step 1 — 市值验算（精确十进制，非浮点）：
```bash
python3 tools/financial_rigor.py verify-market-cap \
  --price {股价} --shares {总股本} --reported {报告市值} --currency {币种}
```

Step 2 — 关键数据多源交叉验证：
```bash
python3 tools/financial_rigor.py cross-validate \
  --field {字段名} --values '{"来源1": 数值, "来源2": 数值}' --unit {单位}
```
对收入、净利润、现金储备分别执行。

Step 3 — 估值指标精确验算（PE/PB/ROE/FCF Yield 等）：
```bash
python3 tools/financial_rigor.py verify-valuation \
  --price {股价} --eps {EPS} --bvps {每股净资产} --fcf-per-share {每股FCF} --dividend {每股股息}
```

**验证规则**：
1. 每个关键数据点至少2个独立来源
2. 发现来源间有差异时，优先采用公司年报/交易所数据，并注明差异原因
3. **所有涉及计算的数据必须通过工具验算，禁止LLM心算**
4. 工具输出结果直接嵌入报告附录"关键数据交叉验证记录"
5. 如果工具报告 ❌ 偏差过大，必须排查原因后才能继续分析

**常见错误防范**：
- 市值单位：港币亿 vs 人民币亿 vs 美元亿，容易漏写/多写一个零
- FCF口径：不同来源对资本支出的定义可能不同（是否含租赁、收购等）
- 债务口径：是否包含经营租赁负债
- 持股比例：AB股公司的经济权益 ≠ 投票权

### 第二步：生意本质分析 — 段永平"对的生意"

分析要点：
- 用一句话定义这门生意的本质
- 收入结构拆解（图表）
- 5年盈利能力趋势（图表）
- 商业模式画布：一次性销售 vs 订阅/复购？硬件 vs 软件 vs 平台？
- 生态粘性/客户锁定强度
- 毛利率水平与同行对比，解释为什么高/低
- 经营杠杆分析
- **段永平式追问**：这门生意好在哪？如果只能用一句话描述，是什么？

### 第三步：护城河评估 — 巴菲特"经济护城河"

逐一验证五类护城河：

| 护城河类型 | 验证方法 |
|-----------|---------|
| 品牌/定价权 | 是否能在不损失销量的情况下提价？ |
| 转换成本 | 客户迁移到竞品的成本有多高？ |
| 网络效应 | 用户越多产品越好吗？ |
| 规模效应 | 规模带来的成本优势有多大？ |
| 技术/专利壁垒 | 技术领先几年？能否被复制？ |

分析护城河趋势：过去5年变宽还是变窄？未来5年预判。

**巴菲特式追问**：10年后这条护城河还在吗？什么能摧毁它？

### 第四步：逆向思考与风险清单 — 芒格"反过来想"

- 列出"这家公司可能失败的所有路径"（表格：路径/概率/影响程度）
- 历史类比：找到历史上处于相似位置的公司，结局如何？
- 跨学科分析：用网络效应理论、技术采纳曲线、竞争博弈等模型交叉验证
- 偏误自查：叙事偏差、锚定效应、幸存者偏差
- 收集空方核心论点

**芒格式追问**：我最可能在哪里犯错？聪明人为什么会不买/做空这家公司？

### 第五步：管理层评估 — 段永平"对的人" + 巴菲特"管理层诚信"

- CEO/创始人关键决策复盘（表格：时间/决策/结果/评分）
- 资本配置能力：研发回报率、并购成功率、回购时机
- 股东利益一致性：管理层持股、薪酬结构、减持记录
- 组织能力：团队稳定性、关键人才风险
- 企业文化特征

**段永平式追问**：如果CEO退休，这家公司还能保持竞争力吗？

### 第六步：行业与文明趋势 — 李录"文明演进框架"

- 判断所在行业是否处于"文明级范式转移"
- 历史技术革命类比（蒸汽机/电力/互联网/AI）
- TAM增长曲线与天花板分析
- 公司在产业价值链中的位置
- 技术路线风险
- 客户/供应商集中度分析

**李录式追问**：站在20年后回看，这家公司是"这个时代的标准石油"还是"昙花一现的3Com"？

### 第七步：估值与安全边际 — 巴菲特"内在价值" + 段永平"对的价格"

- 当前市场定价（关键估值指标表格）—— **必须通过工具验算**
- 反向DCF：当前股价隐含了什么增长预期？
- 三情景估值 —— **必须通过工具精确计算，禁止心算**：
```bash
python3 tools/financial_rigor.py three-scenario \
  --price {股价} --eps {EPS} --shares {总股本亿} \
  --growth {乐观增速} {中性增速} {悲观增速} \
  --pe {乐观PE} {中性PE} {悲观PE} --years 3 --currency {币种}
```
  - **悲观锚定纪律（防随现价漂移）**：悲观情景必须锚定**绝对基本面数量**——盈利公司先写明“3 年后悲观情形下的（经调整）净利润约 X 亿”及从收入/利润率出发的推导链，再由 X 倒推增速；悲观退出 PE 须附**绝对依据**（同口径历史大底倍数考证或可比公司悲观样本）。未盈利公司改锚收入路径、现金消耗与再融资稀释。禁止使用“PE 杀至恐慌区”“比当前低 N 档”等锚定当前市况的相对表述；三情景参数须注明属于推演假设而非事实数据点。
  - **乐观上限核验（TAM 天花板约束）**：设定乐观增速前，必须核验「当前收入 × (1 + 乐观增速)^3」对应的 3 年后隐含收入，对照第六步估算的「环节 TAM × 合理份额上限」。若 3 年后隐含收入超过天花板的 80%，必须下调乐观增速或相应压缩乐观退出 PE，禁止脱离行业天花板空拍高增速。
- 与自身历史估值对比
- 与同行估值对比

#### 长期折现估值（十年尺度；凡是给出十年 IRR 或终值倍数，都必须执行）

**分工**：三年情景判断"贵不贵"，十年折现只是仓位压力测试。十年 IRR 低于 r，只能收紧仓位上限，不能单独把结论改成回避或观望。禁止为了想买，把 r 调出币种区间。

**终值倍数**只用 `PE = (1 − g/ROIC) / (r − g)`，不用同业倍数类比。

**三个输入**（报告里逐项写理由）：
- **r**：和现金流同币种。人民币 6%–9%，主用 8%；美元或港元 9%–11.5%，主用 10%。
- **ROIC**：稳态增量回报，取值夹在存量 ROIC 和派息反解出的隐含值之间。
- **g**：终值年之后的永续增速。人民币不超过 2%，美元不超过 4%。g 不随 r 变。

**命令**：先 audit，准出后才能出数。打回原因工具会直接给出。
```bash
python3 tools/terminal_value.py audit --currency {币种} --r {r} --roic {ROIC} --g {悲},{基},{乐} --rf {无风险利率} \
  --beta 1.0 --discrete-risks "{风险}:{情景|尾部档|概率|未建模},..."
python3 tools/terminal_value.py pe --roic {ROIC} --g {g} --r {r}
python3 tools/terminal_value.py irr --profit {终值年利润} --mcap {市值} --pe {退出PE} --years 10 --payout {股息率-稀释率}
python3 tools/terminal_value.py flip --name {公司} --r {r} --delta 0.02 --currency {币种} --g-shift {平移} --rf {无风险利率} \
  [--roic .. --g 悲,基,乐 --p 悲,基,乐 --irr10=悲,基,乐 --k ..]
```

audit 的三条检查：
- **C1**：r 和 g 同币种。
- **C2**：每档 r − g 至少 5 个百分点。只做情景时加 `--upside-only`。
- **C3**：退市、断供、监管这类离散风险，只能放进情景或尾部档，不能放进 r 或 β。

flip 的用法：
- 内置 7 家预设公司，只传 `--name`；新公司用内联参数，或者 `--config`。
- `irr10` 是 r=10% 时三档的十年 IRR，用 `pe` 加 `irr` 先算出来。
- 多公司横评时，用 `sweep` 看排序稳不稳。

完整论证见 `reports/7公司10年投资价值横评-确定性调整后回报-20260814.md` 第 3.4–3.6 节。

**报告必写**：
1. r、币种、g 的上限，以及每档 r − g 的宽度。宽度不到 5 个百分点的，标"仅作情景参考"。
2. r ± 2 个百分点时的期望 IRR，以及结论是否翻转。
   - 区间外的档位不能用来论证买入。
   - 两侧都落在区间外时，用 `--delta 0.01` 复核。
   - 结论会翻转的，标"对折现率敏感，仓位降级"。
3. 标为"未建模"的风险，写进"限制"一节。
4. 十年结论和三年结论、或和前六步的倾向方向相反时，单开一节「估值分歧对账」：哪一方是定价判断，哪一方是压力测试，结论怎样由六个维度综合得出，仓位怎样收紧。

巴菲特式追问：r 错 2 个百分点，结论会翻转吗？这个结论买的是公司，还是折现率？

### 第八步：综合决策备忘录

汇总表格（**六个维度并列**；估值一格须同时反映三年"贵不贵"与十年仓位压力测试，**禁止**只填十年 IRR 相对 r 的通过/未通过）：

| 维度 | 结论 | 信心度 |
|------|------|--------|
| 生意质量（段永平） | | |
| 护城河（巴菲特） | | |
| 管理层（段永平+巴菲特） | | |
| 最大风险（芒格） | | |
| 文明趋势（李录） | | |
| 估值（巴菲特+段永平） | 三年：… / 十年压力测试：…（附 flip 是否翻转） | |

**估值解除语（硬约束）**：上表估值维度**不是**最终决策的唯一裁决。十年折现未覆盖 r，只能下调仓位建议，不得单独把空仓者/持仓者策略改成"回避/观望"。若十年结论与三年/thesis 分歧，必须已完成第七步的「估值分歧对账」块。

最终决策表格：

| 策略 | 建议 |
|------|------|
| 空仓者 | |
| 持仓者 | |
| 卖出信号 | |
| 加仓信号 | |

#### 四位大师模拟点评（硬约束：先读原文，禁止发明引语）

写巴菲特 / 芒格 / 段永平 / 李录的模拟点评之前，**必须**对每位大师执行：

1. **Read 原始出处**：优先读本仓库内与该公司相关的一手材料（如 `reports/.../段永平雪球发言-*.md`、大师公开信/演讲摘录、已引用的权威转载）；若仓库无存档，用公开可核验来源（雪球原文、股东信、访谈实录）并在点评下标注 URL 或文件路径。
2. **引用原话**：每位至少给出 **1 条可核验原话**（短引 + 出处），模拟点评只能是对该原话立场的延伸，不得换成相反立场。
3. **禁止发明引语**：不得捏造大师未说过的句子，不得用大师名字给与其公开立场相反的结论背书。
4. **冲突处理**：若模拟点评为迎合本报告"观望/回避"而写出的立场，与已 Read 到的原话**相反**，必须二选一——**(a)** 改正点评使其与原话一致，或 **(b)** 在报告中显式标注「与大师公开立场冲突：原话=…；本报告估值压力测试=…」，**禁止**静默歪曲。
5. **读不到就不代言**：若某位大师对该公司/该议题无足够原文可 Read，写「资料不足，不模拟代言」，不得凭训练语料编一段"听起来像"的点评。

## 输出要求

1. 所有分析必须有数据支撑，附数据来源
2. 使用 Markdown 表格呈现关键数据
3. 每个模块末尾必须有对应大师的"追问"
4. 最终将完整报告写入 `~/[公司名]投资研究报告.md`
5. 结论要明确，不回避给出买入/观望/回避的建议
6. 估值部分必须给出具体的价格区间
7. **报告开头**必须包含"信息丰富度评级"（A/B/C）和"AI研究局限性声明"
8. **报告结尾**必须区分"AI分析置信度"与"投资确定性"——前者取决于资料量，后者取决于生意本质。明确告知读者：本报告的哪些结论基于充分数据，哪些基于有限信息的推理
9. 如果公司属于C级（信息稀缺），报告末尾必须列出"需要一手验证的问题清单"——建议读者通过田野调查、产品体验、供应链访谈等方式补充AI的盲区

## 数据抽检（准出流程）

报告写入文件后，**必须**执行数据抽检，通过后方可发布：

**Step 1 — 提取抽检清单（15%随机抽样）：**
```bash
python3 tools/report_audit.py extract \
  --report <报告文件路径>
```
输出 JSON 模板，每项含 `fetched_value`（待填）。

**Step 2 — 取数核验：**
对清单中每个数据点，按 `skills/financial-data.md` 规范从可靠信源取数
（美股：macrotrends+stockanalysis；港股：aastocks+macrotrends；A股：东方财富+巨潮资讯），
填入 `fetched_value` / `fetched_source` / `fetched_value2` / `fetched_source2`。

**Step 3 — 输出判决：**
```bash
python3 tools/report_audit.py verdict \
  --results '<填好的JSON>' \
  --report <报告文件名>
```

- **【准出】**：所有抽检点偏差 ≤ 1% → 报告可发布
- **【打回】**：任意点偏差 > 1% → 修正对应数据后重新抽检，直到准出

**Step 4 — 估值口径复检（含十年折现估值的报告必须执行）：**

如果报告里出现了十年期 IRR 或终值倍数，把最终定稿用的参数再跑一遍 audit，确认写进报告的数字与准出时的一致：

```bash
python3 tools/terminal_value.py audit \
  --currency {币种} --r {r} --roic {ROIC} --g {三档g} --rf {无风险利率} \
  --beta {β} --discrete-risks "{风险归属清单}"
```

- **【准出】**（退出码 0）→ 报告可发布
- **【打回】**（退出码 1）→ 修正后重跑，直到准出

**这一步不能跳过的原因**：第七步的 audit 是在算数之前做的，而写报告的过程中经常会回头调 g 或 r。**准出前的最后一次 audit 才是对报告负责的那一次。**
