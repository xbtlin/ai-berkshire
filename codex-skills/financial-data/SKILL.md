---
name: financial-data
description: "AI Berkshire skill: 财务数据获取与交叉验证规范. Source: skills/financial-data.md."
---

## Codex adapter note

This skill is generated from `skills/financial-data.md` so Claude Code and Codex users share one canonical workflow.

- Treat `$ARGUMENTS` as the user's request in the current Codex thread.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- If the source uses Claude Code team orchestration (TeamCreate, TaskCreate, TaskUpdate, SendMessage, TeamDelete) and this client has no equivalent, run each role as an independent parallel subagent (or sequentially if subagents are unavailable), collect each role's full report directly, and skip team creation, messaging, shutdown and cleanup steps. Keep every role's research requirements unchanged.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# 财务数据获取与交叉验证规范

本规范适用于所有涉及企业财务数据的研究。**每个关键数据必须来自两个独立来源，误差>1%须标记。**

---

## 数据源优先级

### 美股（PDD、腾讯ADR、网易ADR等）

| 优先级 | 来源 | URL | 获取方式 |
|--------|------|-----|---------|
| 1（主） | **macrotrends** | macrotrends.net/stocks/charts/{ticker} | 直接访问，无需注册 |
| 2（副） | **stockanalysis** | stockanalysis.com/stocks/{ticker}/financials | 直接访问，无需注册 |
| 原始一手 | SEC EDGAR | sec.gov/cgi-bin/browse-edgar | 10-K / 10-Q 原文 |

### 港股（腾讯0700、网易9999、美团3690等）

| 优先级 | 来源 | URL | 获取方式 |
|--------|------|-----|---------|
| 1（主） | **aastocks** | aastocks.com/tc/stocks/analysis/company-fundamental | 直接访问 |
| 2（副） | **macrotrends**（ADR代码） | 腾讯用TCEHY，网易用NTES | 直接访问 |
| 原始一手 | HKEX披露易 | hkexnews.hk | 年报PDF |

### A股（三七互娱、吉比特等）

| 优先级 | 来源 | URL | 获取方式 |
|--------|------|-----|---------|
| 1（主） | **东方财富** | eastmoney.com → 搜股票代码 → 财务报表 | 直接访问 |
| 2（副） | **巨潮资讯** | cninfo.com.cn | 原始年报/季报PDF |

### 台股（台积电2330、联发科2454、大立光3008等）

| 优先级 | 来源 | URL | 获取方式 |
|--------|------|-----|---------|
| 1（主） | **FinMind API** | api.finmindtrade.com | `tools/twstock_data.py`（零依赖脚本，见下） |
| 2（副） | **Goodinfo台湾股市资讯网** | goodinfo.tw/tw/StockDetail.asp?STOCK_ID={代码} | 直接访问 |
| 原始一手 | 公开资讯观测站（MOPS） | mops.twse.com.tw | 财报原文/月营收公告 |

**FinMind 取数工具**（分析台股时优先调用，输出自带市值验算）：

```bash
python3 tools/twstock_data.py quote 2330        # 最新行情 + PER/PBR/殖利率 + 市值验算
python3 tools/twstock_data.py valuation 2330    # 估值指标 + PER一年区间 + 52周高低
python3 tools/twstock_data.py financials 2330   # 近5年年度核心财务（营收/毛利率/归母净利/EPS/ROE）
python3 tools/twstock_data.py revenue 2330      # 近13个月月营收及同比
python3 tools/twstock_data.py dividend 2330     # 近年股利政策（现金/股票股利、除息日）
python3 tools/twstock_data.py search 台積        # 搜索股票代码（注意台股名称为繁体）
```

台股特别注意：

1. **货币单位是新台币（TWD）**，与港币/人民币/美元混排时必须显式标注，跨市场对比先统一换算
2. **月营收是台股独有优势**：上市柜公司每月10日前强制披露上月营收，是跟踪基本面拐点最快的公开信号，earnings-review/thesis-tracker 类分析应优先利用（`revenue` 子命令）
3. FinMind 损益表为**单季值**，工具已自动加总为年度值；不足4季的年份会标注"仅前N季累计"
4. FinMind 未注册可直接用（有小时级限额）。注册后的 API token **只存本机、严禁提交到 git**，工具按优先级自动读取：①环境变量 `FINMIND_TOKEN`；②本地文件 `local/finmind_token.txt`（`local/` 已被 `.gitignore` 永久排除，把 token 单独一行写入该文件即可）。token 不得出现在报告、skill、commit 中
5. 交叉验证：FinMind 数值与 Goodinfo（或 macrotrends 上的 ADR，如 TSM）对照，误差规则同下；台积电等有 ADR 的公司注意 ADR 与台股原股的汇率/存托比率差异（1 TSM ADR = 5 股 2330）

### 加纳股市 GSE（MTNGH、GCB、EGH、AGA 等，约39只上市股票）

| 优先级 | 来源 | URL | 获取方式 |
|--------|------|-----|---------|
| 1（主） | **GSE-API（kwayisi 免费公开 API）** | dev.kwayisi.org/apis/gse | `tools/gse_data.py`（零依赖脚本，见下；2026-12-22 实测可用） |
| 2（副） | African Financials / GhanaStocks / Mansa Markets | africanfinancials.com、ghanastocks.net、mansamarkets.com | 直接访问，交叉验证价格与市值 |
| 原始一手 | GSE 官网公告 + 公司年报 PDF | gse.com.gh | 年报/季报原文（多年财务数据唯一可靠来源） |
| 付费兜底 | EODHD GSE / GSE 官方数据服务 | eodhd.com/exchange/GSE、gse.com.gh/data-services | 需注册/付费，用于回测级历史数据 |

**GSE 取数工具**（分析加纳股时优先调用，输出自带市值验算与 as_of 时间戳）：

```bash
python3 tools/gse_data.py live                        # 全市场实时快照（价格/涨跌/成交量）
python3 tools/gse_data.py quote MTNGH                  # 单股行情 + 市值验算（价格×股本 vs 报告市值）
python3 tools/gse_data.py quote MTNGH --fx 12.0275     # 附 USD 折算（汇率必须显式给出并标注日期）
python3 tools/gse_data.py index                         # GSE-CI 大盘指数
python3 tools/gse_data.py search MTN                    # 按代码/名称搜索
```

加纳股市特别注意：

1. **货币单位是加纳塞地 GHS**——与美元/港币混排时必须显式标注；GSE 头寸并入多币种组合或与美股对比时，一律 GHS 原生币种 + 表头/脚注写明汇率基准日、采用汇率（如 BoG 中间价）、来源；不得混用塞地 CAGR 叙事与美元总回报。
2. **数据完整度降级模式（关键）**：免费 API 只有实时行情+当期 fundamentals（price/capital/shares/eps/dps），**没有历史K线、没有多年财务报表、没有分红历史**。因此 quality-screen 的 7 条中"10年平均ROE"、"5年累计FCF"对 GSE 标的默认"数据不足"，不得凭空判通过/不通过。处理方式二选一：
   - (a) 对有信心的标的，人工从 GSE 年报 PDF/官网公告录入近5-10年财务数据到本地缓存（`local/gse_fundamentals/<SYMBOL>.json`，`local/` 已 gitignore），工具读取并标注"人工录入+来源"；
   - (b) 降级质量模式：用可得年份 + 资产负债表偿债能力 + 股息持续性评估，并在报告中强制标注「多年历史未核验」降级。
3. **披露节奏**：GSE 无台股式月营收披露；最新完整财期以年报（审计后）和半年报/季报快报为准，另查 GSE 公告栏的初步业绩公告；禁止用训练记忆假设"最新期数"。
4. **税**：加纳对股息征收 8% 预扣税（居民与非居民均适用，条约另有规定的除外）；做股息率/税后收益计算时须扣除，并在报告中注明。
5. **流动性/集中度护栏**：GSE 成交高度集中（MTNGH 常占日成交 70-90%），小盘股常有多日零成交。研究结论须标注：仓位规模相对 trailing 成交量的滑点风险，优先限价/分批/长期持有框架；流动性或治理不过关时允许明确"回避"结论。
6. **代码规范**：报告与索引统一用 `GSE:<SYMBOL>`（如 GSE:MTNGH），在 `reports/_index/config.json` 登记，避免与美股同名代码混淆。
7. **流动性前置检查**：GSE 建仓前必须先跑 `python3 tools/gse_liquidity.py all`（全市场分级）和 `one <SYMBOL>`（单股建议仓位上限示意），成交额占比过高的市场（头部股常占 70-90%）和 C/D 级个股须在报告中标注滑点风险。
8. **备选免费数据源（2026-12-22 核验）**：epigos/ghana-data-mcp（托管 MCP，每日价格历史可回溯至 2007，含 BoG/GSS/IMF 宏观数据；github.com/epigos/ghana-data-mcp）、StatsGH 免费 API（60次/分钟，CC BY 4.0）。Kwayisi 主站偶发超时，主 API 实测可用但不保证 SLA。

---

## 执行规范

### 第一步：获取数据

对每个财务指标（收入、净利润、毛利率、经营现金流、资产负债率等），分别从**来源1**和**来源2**取数。

### 第二步：误差计算与标记

```
误差率 = |来源1数值 - 来源2数值| / 来源1数值 × 100%
```

| 误差 | 处理方式 |
|------|---------|
| ≤ 1% | ✅ 一致，取来源1数值，标注两个来源 |
| 1% ~ 5% | ⚠️ 标记"数据存在差异"，注明两个数值，说明可能原因（汇率/会计口径） |
| > 5% | ❌ 标记"数据存在重大差异"，必须查原始财报核实，不得直接使用 |

### 第三步：数据呈现格式

每个关键数据必须按以下格式标注：

```
收入：1,239亿元 ✅
  - macrotrends: 1,241亿元
  - stockanalysis: 1,237亿元
  - 误差: 0.3%
```

差异示例：
```
净利润：245亿元 ⚠️ 数据存在差异
  - macrotrends: 245亿元（GAAP）
  - stockanalysis: 278亿元（Non-GAAP）
  - 误差: 13.5% — 原因：会计口径不同（GAAP vs Non-GAAP）
```

---

## 常见差异原因（不一定是数据错误）

| 原因 | 说明 |
|------|------|
| GAAP vs Non-GAAP | 最常见，尤其是利润类数据 |
| 汇率换算 | 港币/人民币/美元换算时间点不同 |
| 财年定义 | 自然年 vs 财年（如苹果财年10月结束） |
| 合并口径 | 是否含少数股东权益 |
| 数据更新滞后 | 某平台尚未更新最新一期财报 |

---

## 特别规则

1. **未上市公司**（米哈游、莉莉丝等）：只有一手数据来源时，数据前标记 `[估计]`，不执行交叉验证
2. **季度数据 vs 年度数据**：优先使用年度数据做交叉验证，季度数据部分来源可能有滞后
3. **原始财报优先**：若两个来源均与原始财报（10-K/年报PDF）不符，以原始财报为准，标记来源错误

---

## 最新财报期数与业绩预告规范

1. **动态确认日期基准**：每次取数前先运行 `date` 确认当日日期，结合对应市场披露节奏推算最新应已披露的完整财季或年报，禁止凭模型训练记忆假设“最新”期数，并在报告开头标明数据截止日。
2. **同步检查业绩预告与快报**：A 股标的除正式定期报告外，必须同步检索最新的**业绩预告**与**业绩快报**（通常早于正式财报披露）；港美股同步检索公司已发布的初步业绩公告或管理层最新指引。
3. **滞后数据源标注**：若第三方数据网站尚未更新至最新已披露财季，优先查阅交易所或公司 IR 原始公告；若确实无法获取，统一标注「数据源尚未更新至 {期数}」，禁止用推测或旧期数冒充最新。

---

## 币种一致性与换算规范

1. **保留原生披露币种**：默认沿用公司财报与交易市场的原生币种（人民币/港币/美元/新台币/日元等），不强行将所有非人民币金额统一换算为美元，避免引入额外汇率失真。
2. **同域单一币种**：**同一张表、同一段估值分析、同一组价格区间内只能使用一种币种口径**，严禁多种货币混排。
3. **跨币种换算必注口径**：凡涉及换算值（如港股人民币财报对应港币股价、ADR 与本土原股对照），必须在表头或脚注写明汇率基准日、采用汇率及 ADR 换算比例。

---

## 股价与复权（历史序列必读）

价格有三种口径，混用会让历史股价位置、长期涨幅、历史估值分位全部失真：

| 口径 | 含义 | 用途 |
|------|------|------|
| 不复权 | 实际成交价，除权除息日跳空 | 仅用于"当前时点"快照 |
| 前复权 | 以最新价为基准回调历史价 | 历史股价对比、N年涨幅、历史PE band 一律用它 |
| 后复权 | 以上市首日为基准前推 | 计算历史总回报/年化收益 |

规则：

1. 涉及历史价格的分析统一用**前复权**，且同一分析内**不得混用**复权与不复权来源。
2. 当前市值/当前PE 用**当前实际股价 × 当前总股本**即可，与复权无关——复权只影响历史序列。
3. 跨越拆股/大比例送转的每股指标（历史EPS、历史股价），必须复权还原后再同比。
4. 总回报/年化收益需计入分红（后复权已含），只看价格涨幅会低估。
5. 增发/回购后市值验算以最新总股本为准（`financial_rigor.py verify-market-cap` 偏差>5% 会提示核对）。

---

## 快速索引

| 场景 | 主要来源 | 备用来源 |
|------|---------|---------|
| PDD / 拼多多 | macrotrends.net/stocks/charts/PDD | stockanalysis.com/stocks/pdd |
| 腾讯 | macrotrends.net/stocks/charts/TCEHY | aastocks（0700.HK） |
| 网易 | macrotrends.net/stocks/charts/NTES | aastocks（9999.HK） |
| 三七互娱 | eastmoney.com（002555） | cninfo.com.cn |
| 吉比特 | eastmoney.com（603444） | cninfo.com.cn |
| Nintendo | macrotrends.net/stocks/charts/NTDOY | stockanalysis.com/stocks/ntdoy |
| Capcom | macrotrends（CCOEY） | stockanalysis（CCOEY） |
| 台积电 | tools/twstock_data.py（2330） | goodinfo.tw / macrotrends（TSM，注意1 ADR=5股） |
| 联发科 | tools/twstock_data.py（2454） | goodinfo.tw |
