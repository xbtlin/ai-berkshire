# Power Finance Corporation — Buffett Pre-Purchase Checklist

**Ticker:** NSE: PFC · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026) · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March. Track: financial (lender rules: FCF, gross margin and the OCF/PAT veto do not apply).

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY ZONE — no veto; statistically cheap, but earnings have stalled and the REC merger dilutes

- **No veto fired.** Several India checks (auditor, related parties, contingent liabilities, surveillance lists) were not read and stay Grey.
- **The low PE is real.** Stage-1 flagged 4.0x as suspicious. Reconciled: Screener's ₹33,489 Cr TTM profit includes REC's minority holders; attributable profit is ₹26,338 Cr (stockanalysis) = EPS ₹79.82. PE **3.95x on attributable EPS**, P/B **0.71x**, dividend yield **5.88%**.
- **But not cheap against its own history.** On a bonus-corrected band, 4.0x sits at the **54th percentile** (median 3.5x). The market has priced PFC at 2–3x for most of FY19–FY23.
- **Earnings have flat-lined:** H1 FY27 consolidated profit ₹16,680 Cr vs ₹16,815 Cr a year earlier (−₹135 Cr); NII −4.4% YoY, PPOP −6.5% YoY (Q2); standalone loan book −0.2% YTD vs ~10% guidance; Q1 was flattered by a ₹1,523 Cr impairment reversal.
- **Merger:** REC folds into PFC at 88 PFC shares per 100 REC shares (target 1 Apr 2027). Pro-forma EPS **₹76.15 (est., −4.6%)**; government stake falls from 55.99% to **~42% (est.)** unless the Centre injects equity (reported ₹16–17k Cr need), which at P/B < 1 would dilute book further.
- **Base case (3 yrs, pro-forma):** ~5.9%/yr price + ~5.9% yield ≈ **~10.9%/yr total (est.)**. Price-only entry for ~12%/yr: **₹267 (est.)**, ~15% below today.

---

## Information richness: Grade A

Listed since 2007, Navratna PSU, rated by ICRA/CRISIL/CARE, heavily covered. Caveats: the local price store **missed the 1:4 bonus of 21 Sep 2023** (`adj_factor` = 1.0 across a 287 → 230 gap), so pre-Sep-2023 adjusted prices are 1.25x too high; fixed below for the PE band. The tool's 5-yr/10-yr price CAGR and pre-FY24 `history` rows are not used.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Share price (18 Dec 2026) | ₹315.30 | ₹315 | ₹315.30 | ✅ NSE bhavcopy ₹315.30 |
| Shares outstanding | 330.01 Cr | equity ₹3,300 Cr ÷ ₹10 FV | 3.30B | ✅ |
| Market cap | ₹1,04,052 Cr | ₹1,04,052 Cr | ₹1.04T | ✅ `india_data.py marketcap`: 0.00% gap |
| TTM profit, total (incl. minority) | ₹33,489 Cr | 33,489 | — | Screener "Net profit" row includes REC minorities |
| TTM profit, attributable | ₹26,338 Cr | EPS 79.82 × 330.01 = ₹26,341 Cr | ₹263.38B | ✅ 0.0% |
| Minority share (reconciliation) | ₹7,148 Cr | 33,489 − 26,341 | REC TTM profit ₹15,065 Cr × 47.37% = ₹7,136 Cr | ✅ gap 0.2% |
| TTM EPS (attributable) | ₹79.82 | 79.82 | 79.81 | ✅ |
| Book value / share (attributable) | ₹445.06 | ₹445 | ₹445.06 | ✅ (total equity incl. NCI ₹1.92 lakh Cr) |
| Dividend (TTM) | ₹18.55 (5.88%) | 5.88% | ₹18.55 | ✅ |
| FY26 profit, attributable | ₹25,901 Cr (EPS 78.49) | 78.49 × 330 | ₹259.01B | ✅ |
| Revenue TTM | ₹1,15,586 Cr | 1,15,586 | ₹535.08B | ❌ definitional: stockanalysis uses net revenue; Screener (gross interest income) used |
| Consolidated loan book (Sep 2026) | ₹11,89,152 Cr (+2.2% YTD) | — | — | multibagg / Cofacto (secondary) |
| Promoter (GoI) holding | 55.99% (flat 6 qtrs) | ✅ | — | ICRA: ~56% Dec 2025 |

**Stage-1 check:** PE 4.0x and mcap ~₹1.04 lakh Cr are confirmed. Stage-1 ROE 19.4% sits between TTM 18.65% (stockanalysis) and FY26 21% (Screener); the trend is down.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** borrows at near-sovereign cost (bonds, 54EC capital-gain bonds, foreign loans ~98% hedged) and lends long-dated to state power utilities, central PSUs and private generators/renewables. Consolidated NIM ~3.3% (9M FY26, ICRA), opex ~0.1% of assets.
- **In 10 years:** almost certainly still India's largest power lender (with REC merged in); the mix shifts from coal generation to renewables, transmission and distribution.
- **Key variables:** state DISCOM payment discipline and state-government guarantees; private-project losses; NIM vs bank competition; government policy (schemes, merger terms, dividend demands).
- **Why not 5 stars:** the business is simple; the credit risk is political. Repayment by weak state utilities depends on state budgets and central bail-outs, which can't be modelled from filings.

## Gate 2 — Is it a good business? (lender metrics) ★★★☆☆

| Metric | PFC | Standard | Pass? |
|---|---|---|---|
| ROE (attributable) | FY15–FY26: 20, 18, 6, 17, 23, 15, 21, 21, 20, 21, 21, 21% (Screener); TTM 18.65% (stockanalysis) | >15% good, >20% excellent | ✅ but falling |
| ROA / RoMA | Consolidated 2.7% (FY25, 9M FY26; ICRA); TTM 2.11% (stockanalysis) | >1.5% for wholesale lender | ✅ |
| NIM | 3.5% FY25 → 3.3% 9M FY26 (ICRA, consolidated); Q2 FY27 NII −4.4% YoY | stable | ⚠️ compressing |
| Gross Stage 3 | Consolidated 1.26% (Dec 2025, ICRA) → 0.66% (Mar 2026) → **0.55% (Sep 2026)**; standalone 0.91% (Sep 2026) | <2% | ✅ |
| Net Stage 3 | ₹1,874 Cr = 0.15% (Mar 2026, directors' report); Sep 2026 0.13–0.15% (sources conflict) | <1% | ✅ |
| Stage 3 coverage | Consolidated 76.46% (Sep 2026) vs 79.88% (Mar 2026); standalone 83.18% | >70% | ✅ |
| Credit cost | Negative in 9M FY26 (provision write-backs, ICRA); Q1 FY27 reversal ₹1,523 Cr, Q2 charge ₹172 Cr | — | ✅ (flattering earnings) |
| CRAR (standalone) | 23.89% (Sep 2026), Tier I 22.61% | >15% | ✅ |
| Leverage | Consolidated gearing 5.7x (Dec 2025, ICRA); borrowings ₹10,18,872 Cr vs attributable equity ₹1,46,874 Cr = 6.9x (Sep 2026, calc) | — | ⚠️ moderate-high |
| Concentration | Top-20 = ~53% of PFC advances, 57% of REC's (Dec 2025); distribution 39% of group AUM; private sector 20% | — | ❌ high |
| Growth | 5-yr profit CAGR 17% (Screener); TTM profit +6% (total), H1 FY27 flat; FY26 loan growth 7% vs 10–11% guided | — | ⚠️ stalling |

Sep 2026 asset-quality figures come from secondary summaries (Cofacto/compoundingai, Sarkaritel, multibagg); the company presentation was not read.

**On the other hand:** all Stage-3 assets are in the private book and heavily provided (ICRA: 11 of 21 PFC Stage-3 projects, ₹8,472 Cr, in NCLT). State-sector loans (~75–80% of the book) carry state guarantees and have had **no fresh slippage in three years** — in large part thanks to the 2022 Late Payment Surcharge rules and RDSS, i.e., policy rather than borrower strength. The low NPA today is the result of a benign phase; in FY17 profit fell 64% and in FY18 stressed assets were ~11% of the book.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Funding-cost advantage | Yes | Sovereign ownership → AAA-equivalent domestic ratings, tax-free/54EC bonds | Stable; depends on GoI staying >51% |
| Policy / nodal role | Yes | Nodal agency for RDSS, IPDS, PM Suryodaya; bid coordinator for transmission projects | Stable |
| Scale | Yes | Group book ₹11.9 lakh Cr; target ~40% share of power-infra financing (ICRA) | Widening after merger |
| Switching costs / pricing power | Weak | State utilities refinance with SBI/banks when cheaper; NII falling | Narrowing |
| Network effects / tech | No | — | — |

**If a competitor got ₹10,000 Cr:** it could not copy the funding cost or the nodal role; it could (and banks do) undercut PFC on the best state and central-PSU credits.
**On the other hand:** the "moat" is mainly government favour. It protects PFC's existence, not its shareholder returns: the same owner sets merger terms, scheme lending and dividends.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Loan growth missed guidance (FY26 7% vs 10–11%; H1 FY27 standalone −0.2% vs ~10%); Q2 FY26 call said spreads would hold, NII then fell (Cofacto) |
| Capital allocation | Bought GoI's 52.63% REC stake for ~₹14,500 Cr in 2019 (a government disinvestment routed through PFC); now merging at a swap that dilutes PFC EPS ~4.6% (est.); ~23% payout, 5.9% yield |
| Shareholder alignment | GoI 55.99%; managers are career PSU officials, no meaningful holdings; minority interests secondary to policy goals |
| Governance | Gensol Engineering: SEBI found misuse of ~₹977.75 Cr of loans from IREDA and PFC (2025) — an underwriting lapse on the private book. Auditor opinion **not read** |
| Succession / runs without the CEO? | Yes (institutional PSU) |

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | History |
|---|---|---|
| PE, TTM (attributable) | 3.95x (EPS ₹79.82) | 53rd–54th percentile of corrected band |
| Forward PE (stockanalysis) | 4.08x | above trailing → consensus sees lower EPS |
| PE, merger pro-forma | 4.14x (EPS ₹76.15, est.) | — |
| P/B | 0.71x | — |
| Dividend yield | 5.88% | — |

**PE band** (`india_data.py pe-band`, NSE prices ÷ Screener EPS). Screener EPS is already restated to 330 Cr shares (FY15: ₹6,004 Cr ÷ ₹18.19 = 330 Cr), while the store's prices before 21 Sep 2023 are not bonus-adjusted; FY18–FY22 EPS were therefore scaled ×1.25 to match unadjusted prices. FY2017 (one-off collapse year, EPS ₹6.78) and FY2023 (window straddles the bonus) are excluded:
min 1.9x · p10 2.5x · p25 2.9x · **median 3.4x** · p75 5.5x · p90 6.9x · max 9.5x. Today 4.0x = **56th percentile**. *Re-run on corrected store data (20 Dec, all windows FY18–FY26 including FY23, no manual scaling): min 1.9x · p10 2.5x · p25 2.9x · **median 3.5x** · p75 5.6x · p90 7.7x · max 9.7x; today 4.0x = **54th percentile**.* FY24–FY26 windows traded at 4.0–9.5x after the 2023–24 PSU re-rating.

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base = merger pro-forma EPS ₹76.15 (est.) on 439.78 Cr shares (est.)):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹315.30 |
|---|---|---|---|---|---|
| Bull | 10% | 6.0x | ₹101.36 | ₹608 | +92.9% |
| Base | 3% | 4.5x | ₹83.21 | ₹374.5 | **+18.8% (~5.9%/yr; ~10.9%/yr incl. dividends, est.)** |
| Bear | −10% | 2.5x | ₹55.51 | ₹139 | **−56.0%** |

- **Base logic:** 3%/yr, not the 17% 5-yr CAGR: H1 FY27 profit is flat, NII and PPOP are falling, loan growth is ~2% YTD, Q1 included a ₹1,523 Cr provision reversal, and the repo rate rose 25 bps in Oct 2026. Exit 4.5x is between the long-run median (3.4x) and FY25–FY26 medians (5.8x / 4.9x). At 3.4x the base target is ₹283 (below today).
- **Ceiling check (bull):** 10% EPS growth matches management's 10% loan-growth guidance with flat NIM; the group already holds ~40% of power-infra lending, so faster growth would require market-share gains it has not shown.
- **Floor check (bear):** −10%/yr EPS for 3 years (cumulative −27%) is milder than FY17 (−64% in one year) and similar to FY20 (−28%); 2.5x = band p10, near FY21–FY22 medians (2.2–2.8x). A state-DISCOM stress episode or a large private-project slippage would produce this.
- **Entry for ~12%/yr (price only) to base:** ₹374.5 ÷ 1.12³ = **₹267 (est.)**. Including ~₹18.55/yr dividends the base case already returns ~10.9%/yr at ₹315.
- **Would you add if it halved?** At ~₹158 it would be ~0.35x book and ~2x earnings — below every band year; yes, unless the cause were a state-sector credit event.

## Gate 6 — Discipline

Not scored. Stock is −35.2% from its 52-week high (₹486.50) and −5.9% over 1 year; no FOMO. The pull is the opposite: "4x PE and 6% yield" is a statistic that has been true of PFC for most of the last decade while the stock went sideways from FY18 to FY23.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge >25% or rising | ✅ N/A in substance: promoter is the President of India (55.99%); pledge data not read | Screener SHP |
| Auditor resigned / qualified | ⚪ Grey: not verified (PSU auditors appointed by C&AG) | — |
| Cash conversion (OCF/PAT) | N/A for lenders | brief |
| Related-party / group lending | ⚪ Grey: annual report not read. Lending to REC/central PSUs is policy, not promoter tunnelling | — |
| SEBI / ED / SFIO action against company | ✅ None found against PFC; PFC is a **victim** in the Gensol case (SEBI action against Gensol promoters) | web search (limited) |
| GSM list | ⚪ Grey: not checked directly; Nifty/F&O stock, futures OI ₹3,324 Cr | `india_data.py quote` |
| Dilution >25% in 3 yrs w/o earnings | ✅ Clear today (330 Cr shares since the 2023 bonus). Upcoming: +33% shares for REC minorities (109.77 Cr, est.) — but this buys out REC's ~47% minority profit, so EPS dilution is ~4.6% (est.), not 33% | calc |
| ⚠️ Promoter holding down >10 pp in 3 yrs | ✅ Clear now (flat 55.99%). ⚠️ Merger would cut GoI to ~42% (est.) unless GoI injects equity — unresolved | UBS via Upstox/Angel One |
| ⚠️ Contingent liabilities / standalone vs consolidated | ⚪ Contingent liabilities not read. Standalone Q2 PAT ₹4,987 Cr (+11.8%) vs consolidated ₹7,682 Cr (−2%): explained by the REC subsidiary | Cofacto |
| ⚠️ ASM / free float | ✅ Clear: avg turnover ₹189.5 Cr/day | `india_data.py quote` |

**Merger pro-forma arithmetic (est.):** REC shares 263.32 Cr (derived: stockanalysis mcap ₹75,442 Cr ÷ ₹286.50) × 47.37% non-PFC × 0.88 = 109.77 Cr new PFC shares → 439.78 Cr total. Pro-forma EPS = ₹33,489 Cr ÷ 439.78 Cr = ₹76.15. GoI 184.77 Cr ÷ 439.78 Cr = 42.0%, matching UBS's ~42%. Assumes no GoI top-up and REC TTM profit unchanged (REC TTM profit −12.6% YoY per stockanalysis).

---

## Key risks

1. **State-utility credit:** ~39% of AUM is distribution (DISCOMs) plus heavy state generation exposure; repayment rests on state guarantees and central schemes. A political loosening of LPS rules or a state fiscal squeeze would show up here first.
2. **Earnings plateau:** NII down, provision write-backs ending, bank competition for good state credits, repo hike in Oct 2026; consensus (forward PE > trailing) expects lower EPS.
3. **Merger and government stake:** 4.6% EPS dilution (est.); GoI must restore 51% (reported ₹16–17k Cr infusion or a law change) — a preferential issue below book would dilute minorities. Approvals (shareholders, creditors, NCLT) still pending.
4. **Concentration and lumpy private losses:** top-20 = 53% of PFC advances; private book 20% (Gensol-type lapses; 21 Stage-3 projects in resolution).
5. **Policy use of the balance sheet:** directed lending (liquidity packages, schemes) and GoI dividend demands rank ahead of minority returns.

## Mirror test

> "I buy Power Finance Corporation at ₹315.30 because:
> 1. The business is a sovereign-backed power lender earning ~2–2.7% ROA at ~6x leverage — I understand it. ✅
> 2. Its moat is funding cost and nodal status from GoI ownership; stable, not widening, and owned by the government more than by me. ⚠️
> 3. Management is a competent PSU bureaucracy that missed growth guidance and accepts policy-set merger terms — trustworthy on honesty, not on capital allocation for minorities. ⚠️
> 4. The price is ~0.71x book and 4x earnings, but at the 54th percentile of its own history; base case ~11%/yr total return (est.) — no clear margin of safety. ❌
> 5. If I'm wrong, a state-sector credit event takes it to ~₹139 (−56%); the 5.9% dividend softens but doesn't cover that. ⚠️"

**Result: not passed (sentences 4 and 5 are not complete).**

## Conclusion

**❓ GREY ZONE (no veto).** PFC is a high-ROE, well-capitalised, low-NPA lender trading at 4x earnings — but those numbers are the normal state of a government power financier that the market has always discounted for state-utility and policy risk. Profit has stalled, the REC merger dilutes EPS and the government stake, and the stock is not cheap against its own band. Price-only entry for ~12%/yr: **₹267 (est.)**; investors who count the ~5.9% yield may accept today's price for a ~11%/yr base case.

> Buffett: "Rule No. 1: never lose money." For PFC the risk is not the P/E; it is who decides when the state utilities pay.

### Sources (fetched 20 Dec 2026)
Screener.in PFC consolidated; stockanalysis.com PFC quote and statistics, RECLTD quote; ICRA rating rationale on PFC (file dated 31 Mar 2026, data to Dec 2025); Cofacto/compoundingai Q2 FY27 analysis; Sarkaritel, multibagg (Q2 FY27); Business Today, PSU Connect, Upstox/Angel One (merger, GoI stake); PSU Watch/Angel One (Gensol); NSE bhavcopy via `tools/india_data.py`.

## Update note (20 Dec 2026, price data corrected)

The NSE price store now applies NSE's official bonus list, including the 1:4 bonus of 21 Sep 2023 that this report corrected by hand (scaling FY18–FY22 EPS ×1.25). Re-running the band on the fixed data, with all windows including FY23, confirms that correction: median **3.5x** (was 3.4x), today **54th percentile** (was 56th). Corrected price CAGR: 5-yr +27.0%, 3-yr −8.5% per year (the caveat that these were unusable no longer applies). Scenarios, entry price and verdict (Fail) are unchanged.
