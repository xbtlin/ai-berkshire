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

### 印度股 / Indian stocks（NSE / BSE：Reliance、TCS、HDFC Bank、Titan 等）

| Priority | Source | URL | Access |
|----------|--------|-----|--------|
| 1 (primary) | **Screener.in** | screener.in/company/{NSE_SYMBOL}/consolidated/ | Free, no login for the main page; 10-12 years of P&L, balance sheet, cash flow, ratios, shareholding |
| 2 (secondary) | **Trendlyne** or **stockanalysis** | trendlyne.com (search by symbol) · stockanalysis.com/quote/nse/{SYMBOL}/financials/ | Free tier |
| Primary filings | **NSE / BSE corporate filings** | nseindia.com → Corporate Filings (Announcements, Financial Results, Annual Reports, Shareholding Pattern) · bseindia.com → Corporates → Corp Announcements / Results | Official exchange filings; annual report PDFs are the final authority |
| Regulatory record | **SEBI orders**, **MCA21** | sebi.gov.in → Enforcement → Orders · mca.gov.in (charges, director data) | Use for management-integrity and pledge/charge checks |

**Local NSE price tool** (official NSE bhavcopy, read-only local store; prices only, not fundamentals):

```bash
python3 tools/india_data.py quote TITAN          # latest close, 52-week range, adjusted 1/3/5/10-yr CAGR, turnover, delivery %, F&O
python3 tools/india_data.py history TITAN        # fiscal-year (Apr–Mar) adjusted close / high / low
python3 tools/india_data.py pe-band TITAN --eps 2024:39.38 2025:37.59 2026:57.14 --current-eps 71.66   # historical PE band (EPS from Screener/filings)
python3 tools/india_data.py marketcap TITAN --shares 8.8779e8 --reported 4.13939e12                    # price × shares check
python3 tools/india_data.py nifty50 --prices     # official Nifty 50 list + latest prices/returns
python3 tools/india_data.py nifty500 --prices --sort r3 --top 30 --industry Consumer --csv local/n500.csv   # Nifty 500 universe table
python3 tools/india_data.py index niftymidcap150 --prices   # also niftynext50, nifty100, nifty200, niftysmallcap250
```

Use it for price, 52-week range, historical returns and the PE band; it is one independent source for price/market cap, Screener is the other. Check the "data current to" line: if the store is stale, say so instead of calling it the latest price. Splits, bonuses and demergers are adjusted in the store itself (including ISIN-changing splits such as BAJFINANCE 2025 and NESTLEIND 2024); `quote` lists the actions applied in the last 5 years. A "⚠️ check" note marks an unexplained one-day move (real crash, data error or missed action): verify before quoting long-run returns for that stock. **Bulk screening (many Indian stocks at once):** `python3 tools/india_fundamentals.py fetch --index nifty500` caches ~4 fiscal years of consolidated statements from Yahoo Finance (and today's exchange rates in `local/fx_rates.json`); `show SYMBOL` prints them as company fundamentals in ₹ (USD reporters such as INFY converted at the cached, dated rate); `python3 tools/india_screen.py --index nifty500` then applies the `/quality-screen` rules plus the India cash-conversion veto to every stock and writes `reports/India-screens/`. Yahoo is a screening source only: any company taken further must be re-verified against Screener.in and NSE/BSE filings. After full checklists, `python3 tools/india_index_report.py --index nifty50` (or `niftysmallcap100`, `niftymidcap100`, any index above) combines the screen with checklist verdicts from `local/stage2_results/{SYMBOL}.json` into one index report; `--checked-only` lists only the checklisted names.

**Price-store caveat (NSE bhavcopy adjustment):** since 20 Dec 2026 the store applies NSE's own bonus/split list (`btag/refdata/nse_splits_bonuses.csv`, 2016–2026), so small bonuses (1:3, 1:4, 1:5, 1:10) are adjusted. It also links a company's old and new ISIN across a face-value split (and across a trading halt of up to ~1 year), applies actions whose ex-date fell inside a halt on the next traded day, and the tools read the BE / BZ (trade-for-trade) segments too, so a stock under surveillance keeps a current price and correct return anchors. The weekly job refreshes the list (`nse_bhavcopy actions`). Days no action explains are flagged `ca_suspect`; any return or PE band spanning one, or a `jump`, needs a manual check. Reports dated 20 Dec 2026 for PFC, REC and BLS were written before these fixes (BLS's 5-yr price CAGR is now +42.8%, not +36.5%). In code, read prices through `tools/india_prices.py` (`load_prices`: one read, raises instead of exiting).

For `/industry-funnel` or `/quality-screen` on Indian stocks, start the universe from `nifty500 --prices` (filtered by `--industry`) instead of a web search for "most active" lists; the price table is not a value screen, fundamentals still come per company from Screener and filings.

Rules specific to Indian stocks:

1. **Currency is INR (₹).** Indian sources quote amounts in **crore and lakh**: 1 lakh = 1,00,000 = 10^5; 1 crore = 1,00,00,000 = 10^7; 1 lakh crore = 10^12 = ₹1 trillion. Screener shows "Rs. Cr." by default. Before using `financial_rigor.py`, convert everything to plain rupees (₹2,000 Cr = 2e10). State the unit in every table header, never mix crore/million/billion in one table, and don't convert to USD unless you are comparing companies across markets.
2. **Always use consolidated numbers.** Indian companies report both **standalone** (parent only) and **consolidated** figures. Use consolidated by default (Screener's `/consolidated/` URL). The standalone page can look much better or worse when the subsidiaries carry the debt or the losses, so a gap between the two is itself something to investigate.
3. **Fiscal year runs April–March.** "FY25" = 1 Apr 2024 – 31 Mar 2025. Q1 = Apr–Jun, Q4 = Jan–Mar. Never line FY25 up against a calendar-2025 period.
4. **Results timing (SEBI LODR Reg. 33):** quarterly results are due within 45 days of quarter end; Q4 plus the audited annual results within 60 days of the year end. The full annual report (with notes, related-party transactions, contingent liabilities and the auditor's report) usually arrives months later, ahead of the AGM. Check which of these has actually been published as of today before saying "latest".
5. **Shareholding pattern is filed every quarter** (within 21 days of quarter end). It is the primary source for promoter holding, **promoter shares pledged/encumbered**, FII/DII/public split. Track it over at least 8 quarters, not just the latest.
6. **Accounting standard is Ind AS** (converged with IFRS). Older years (pre-FY17 for most companies) are under Indian GAAP; mark the break when using 10-year series.
7. **Banks, NBFCs and insurers:** free cash flow and gross margin are meaningless. Use GNPA / NNPA %, provision coverage, CASA ratio (banks), NIM, credit cost, capital adequacy (CRAR/CET1), ROA, and for insurers VNB margin / embedded value.
8. **Price adjustment:** bonus issues and splits are frequent in India. Use adjusted prices for any historical series (see the 复权 rules below); Screener and NSE "adjusted" data handle this, raw exchange bhavcopy prices do not.
9. **ADR / GDR names** (Infosys INFY, Wipro WIT, HDFC Bank HDB, ICICI Bank IBN, Dr. Reddy's RDY, MakeMyTrip MMYT, etc.): the US listing reports under US GAAP or IFRS in USD while India reports Ind AS in INR. Check the current depositary ratio on the depositary bank's page before comparing prices; don't assume 1:1.
10. **Cross-checking:** compare Screener against Trendlyne/stockanalysis using the error-rate rules below. If they disagree by more than 5%, the NSE/BSE results filing decides. The most common causes are standalone vs consolidated and a source that hasn't updated to the latest quarter yet.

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
| Standalone vs consolidated (India) | One source shows parent-only figures, the other consolidated |
| Crore / lakh / million units (India) | ₹1 Cr = 10 million; a 10x or 100x gap usually means a unit mix-up |
| Exceptional items (India) | Some sources report PAT before exceptional items, others after |

---

## 特别规则

1. **未上市公司**（米哈游、莉莉丝等）：只有一手数据来源时，数据前标记 `[估计]`，不执行交叉验证
2. **季度数据 vs 年度数据**：优先使用年度数据做交叉验证，季度数据部分来源可能有滞后
3. **原始财报优先**：若两个来源均与原始财报（10-K/年报PDF）不符，以原始财报为准，标记来源错误

---

## 最新财报期数与业绩预告规范

1. **动态确认日期基准**：每次取数前先运行 `date` 确认当日日期，结合对应市场披露节奏推算最新应已披露的完整财季或年报，禁止凭模型训练记忆假设“最新”期数，并在报告开头标明数据截止日。
2. **同步检查业绩预告与快报**：A 股标的除正式定期报告外，必须同步检索最新的**业绩预告**与**业绩快报**（通常早于正式财报披露）；港美股同步检索公司已发布的初步业绩公告或管理层最新指引。Indian stocks: check the latest quarterly results filing on NSE/BSE, plus the investor presentation and earnings-call transcript that are filed alongside it (Indian companies seldom issue formal guidance, so the call transcript is the closest equivalent).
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
| Reliance Industries | screener.in/company/RELIANCE/consolidated/ | Trendlyne / BSE 500325 filings |
| TCS | screener.in/company/TCS/consolidated/ | Trendlyne / BSE 532540 filings |
| HDFC Bank | screener.in/company/HDFCBANK/consolidated/ | BSE 500180 filings / HDB (ADR, check ratio) |
| Infosys | screener.in/company/INFY/consolidated/ | BSE 500209 filings / INFY (ADR) |
