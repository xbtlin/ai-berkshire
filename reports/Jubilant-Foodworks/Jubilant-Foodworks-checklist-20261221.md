# Jubilant FoodWorks — Buffett Pre-Purchase Checklist

**Ticker:** NSE: JUBLFOOD · **Data cut-off:** price at close 21 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, results filed 6 Nov 2026) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March. Screen track: standard (Restaurants). Stage-1: PASS.

> For research and learning only. Not investment advice.

---

## Verdict: ❌ FAIL (price) — no veto; 2 of 6 gates passed

- **No India red flag fires.** Promoter pledge is 1.35% of promoter holding and flat for 3 quarters. Cash conversion as written is 356% (FY22–26 OCF ÷ PAT).
- **Price fails the return floor.** The base case (15% EPS growth, 65x exit) gives **₹533 in 3 years: +7.41%/yr price CAGR plus a 0.28% dividend yield = 7.69%/yr**. That is under the 8% floor, so the verdict is FAIL.
- **This verdict sits right on the line.** At a 66x exit the base case returns 8.24%/yr (GREY). At 68.6x, the 10th percentile of the underlying PE band, it returns 9.64%/yr (GREY). No reasonable base case reaches 12%.
- **Real cash generation is thin.** After lease payments, FCF was only **17% of PAT over FY22–26**. The TTM FCF yield is **0.99%**.
- **What a pass needs:** a price near **₹379** (est.), where the base case returns ~12%/yr, or proof of sustained ~15%+ EPS growth that holds up a 75x+ multiple.

---

## Information richness: Grade A

Long-listed, widely covered (29 analysts on stockanalysis), with quarterly filings, investor letters and call transcripts. **Consensus trap:** analysts rate it "Buy" with a ₹544 target. They expect a sharp earnings rebound (forward PE 54x vs 80x TTM), but normalised H1 FY27 profit is up only ~4% (est.).

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Share price (21 Dec 2026) | ₹430.00 | ₹430 | ₹430.00 | ✅ (local NSE store also ₹430.00) |
| Shares outstanding | 65.99 Cr | 65.98 Cr implied (mcap ÷ price) | 65.53 Cr | 0.7% gap. Trendlyne SHP: 65.99 Cr total. The gap is likely JFL Employees Welfare Trust treasury shares. 65.99 Cr used |
| Market cap | ₹28,377 Cr | ₹28,373 Cr | ₹28,179 Cr | ✅ price × shares vs Screener 0.01% (`india_data.py marketcap`); stockanalysis −0.69% |
| FY26 revenue | ₹9,513 Cr | 9,513 | 95,125M | ✅ 0.0% |
| TTM revenue (Oct 25–Sep 26) | ₹10,106 Cr (+14%) | 10,106 | 101,062M | ✅ |
| TTM net profit | ₹367 Cr | 367 (total) | 3,558M | 3.0% gap. Likely NCI (stockanalysis shows owners' share). TTM EPS ₹5.39 on both ✅ |
| FY26 net profit | ₹444 Cr incl. ₹84.7 Cr Russia disposal gain (Q2 FY26) | 444 | 4,285M | underlying ~₹359 Cr (est.; the gain is single-source, compoundingai) |
| Book value / share | ₹37.7 | 37.7 | — | single source |
| Dividend | ₹1.20 / share (flat FY22–26) | yield 0.28% | ₹1.20, 0.28% | ✅ |
| Borrowings (Mar 26) | ₹4,902 Cr | 4,902 | — | presumably **includes lease liabilities** (Ind AS 116); not asserted |
| Borrowings ex-lease (Sep 26) | ₹1,651 Cr (Mar 26: ₹1,745 Cr) | — | — | secondary (compoundingai), basis unclear |
| Promoter holding | 40.27%, flat for 6 quarters (41.94% before Jun 2025) | 40.27 | Trendlyne 40.3 | ✅ |

**Split / bonus history:** a 1:1 bonus in 2019 (equity capital ₹66 Cr → ₹132 Cr, shown from FY19) and a 1:5 split in Apr 2022 (FV ₹10 → ₹2). Screener's EPS series and the local price store (`quote`: "2022-04-19 x0.2") are on today's share basis, so the PE band and CAGRs below are like-for-like.

**Profit quality:** the TTM window (Dec 25–Sep 26) excludes the Russia gain. Q2 FY27 reported PAT was ₹111.6 Cr (−43% YoY, all base effect). One source says continuing profit before exceptional items was flat at ₹113.9 Cr. Normalised H1 FY27 PAT of ₹212 Cr vs ~₹204 Cr in H1 FY26 = **+4%** (est.).

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** runs Domino's Pizza in India, Sri Lanka and Bangladesh under a master franchise from Domino's Pizza Inc. It also owns a controlling stake in DP Eurasia (Domino's in Turkey, plus Azerbaijan and Georgia) and is building Popeyes and Hong's Kitchen. Standalone (India) revenue was ₹1,886 Cr of ₹2,608 Cr consolidated in Q2 FY27. Delivery via its own app and riders is the core.
- **In 10 years:** very likely still selling delivered pizza and chicken to Indian urban households.
- **Key variables:** like-for-like (LFL) growth (2.5% Q1 → 4.1% Q2 FY27; guided 5–7% for FY27, secondary source), store maturity on ~1,000 India openings over FY26–28, food and labour inflation, aggregator competition (Swiggy/Zomato), and Turkish hyperinflation (Ind AS 29).
- **Why not 5 stars:** it does not own the core brand (franchise renewal and royalty risk). Turkey adds currency and accounting noise.

## Gate 2 — Is it a good business? ★★☆☆☆

| Metric | JFL | Standard | Pass? |
|---|---|---|---|
| ROE (FY22–26 avg) | 17% (`calc` on Screener PAT ÷ equity); Screener 5-yr 17%, 3-yr 15%; TTM 14.3% on BVPS | >15% good, >20% excellent | ⚠️ passes the 15% line only; falling from 25%+ pre-FY20 |
| Gross margin | 52.8% TTM (57.5% FY22 → 52.3% FY26) | >40% | ✅ but eroding |
| FCF ≈ net profit | OCF − capex − lease payments, FY22–26 = **17% of PAT**; TTM post-lease FCF ₹282 Cr (₹4.28/share) vs PAT ₹367 Cr | ≈100% | ❌ |
| Capex intensity | ₹999 Cr FY26 capex (~10.5% of sales), plus ₹641 Cr lease payments | asset-light | ❌ |
| Debt / net profit | 4.5 yrs on ₹1,651 Cr ex-lease borrowings; 13.4 yrs on Screener's ₹4,902 Cr | <3 yrs | ❌ (debt free until FY19) |

**1–2 of 5 pass.** Reported OCF looks huge only because Ind AS 116 moves rent into financing. After paying rent and building stores, little cash is left for owners. ROCE fell from 44% (FY19) to 15% (FY26).

**On the other hand:** FY25–26 post-lease FCF was positive (₹250 Cr and ₹253 Cr). Management targets positive FCF and is on track (H1 FY27 company-defined FCFF ₹159 Cr). Much of the FY22–24 drag was the store build-out and the DP Eurasia acquisition, which can moderate.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | Yes, licensed | Domino's is India's largest pizza chain; 21M monthly active app users (secondary) | Stable. Gross margin down 5 pts in 4 years suggests limited pricing power |
| Switching costs | Weak | Loyalty programme; consumers switch easily | — |
| Network effects | Partial | Store density → 20–30 min delivery → more orders → more stores | Stable |
| Scale / cost | Yes | 3,820 group stores (Q2 FY27); own delivery fleet and commissaries | Widening in store count |
| Technology | Modest | Own app and ordering stack; less reliance on aggregators than peers | — |

**If a rival got ₹10,000 Cr:** it could not quickly replicate Domino's delivery density, but aggregators already give every restaurant reach. Pizza Hut, Burger King, McDonald's and cloud kitchens compete for the same orders.
**On the other hand:** India LFL fell from 9% (Q2 FY26, secondary) to 2.5–4.1% in FY27, with the store base growing ~9%/yr. That raises the question of whether new stores cannibalise old ones.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Store-opening targets on track. The FY27 LFL guidance of 5–7% is not yet met (H1 at 2.5–4.1%) |
| Capital allocation | Mixed. DP Eurasia control (FY24) brought hyperinflation exposure. The Russia business was sold (₹84.7 Cr gain), Dunkin' was discontinued, and the Sri Lanka investment was impaired by ₹86.6 Cr (FY26 KAM). Dividend flat at ₹1.20 for 5 years |
| Shareholder alignment | Bhartia family (Jubilant Consumer) holds 40.27%. They sold 1.67 pts in Jun 2025. Small pledge (1.35% of holding) for Jubilant Enpro's loan |
| Governance | Auditor Deloitte Haskins & Sells LLP. The FY26 annual standalone opinion is **unmodified**, with internal financial controls unmodified. CARO remarks (see red flags). The consolidated audit report text was not read; the company declared unmodified opinions in its 20 May 2026 filing |
| Succession / continuity | **CFO Suman Hegde resigned 5 Dec 2026, leaving 8 Jan 2027**, no successor named. Reuters reports she is joining Godrej Consumer as CFO |
| Runs without the CEO? | Largely. The Domino's system is process-driven |

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value |
|---|---|
| PE, reported TTM | **79.8x** (EPS ₹5.39; Screener 73.5x on its own basis, stockanalysis 79.7x) |
| PE, last FY | 66.3x reported (FY26 EPS ₹6.49 incl. Russia gain); **81.9x underlying** (₹5.25, est.) |
| Forward PE | 54.0x (stockanalysis consensus) |
| PB | 11.4x |
| Dividend yield | 0.28% |
| FCF yield (TTM, post-lease) | 0.99% |

**PE band (`india_data.py pe-band`, NSE adjusted prices FY19–FY27 ÷ Screener FY EPS; FY26 EPS set to underlying ₹5.25):** min 45.6x · p10 68.6x · p25 81.1x · median 93.1x · p90 200.4x. Today sits at the **27th percentile** on last-FY underlying EPS. With reported FY26 EPS (₹6.49) the tool says 12th percentile, but that reading comes from the Russia gain. The band is also inflated by depressed-EPS years (FY21 COVID, FY25), so its median overstates a "normal" multiple.

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹5.39, 65.99 Cr shares):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | Total | Per year |
|---|---|---|---|---|---|---|
| Bull | 22% | 80x | ₹9.79 | ₹783 | +82.1% | +22.1% |
| **Base** | 15% | 65x | ₹8.20 | **₹533** | +23.9% | **+7.41%** (+0.28% yield = 7.69%) |
| Bear | 5% | 45x | ₹6.24 | ₹281 | −34.7% | −13.2% |

- **Base-case rationale:** 15% EPS growth is already above the 3-yr profit CAGR (8%) and the 5-yr CAGR (14%), and above H1 FY27 normalised growth (~4%). The 65x exit is about the reported band's p10 (65.2x) and near the FY27-to-date low (62.2x on reported FY26 EPS). It is below the underlying band's p10 (68.6x). **Sensitivity:** 66x → 8.24%/yr (GREY); 68.6x → ₹562, 9.64%/yr (GREY); 75x → ₹615, 12.66%+0.28% (would allow PASS). Every case at the base growth rate lands in 7.7–9.6%/yr unless the multiple stays near today's.
- **Ceiling check (bull):** management targets ~1,000 India stores over FY26–28 on a 3,820 group base (~9%/yr store growth) plus 5–7% LFL guidance. That supports ~14–16% revenue growth (TTM revenue at 15% → ₹15,370 Cr). 22% EPS growth needs margin expansion and lower lease/interest drag on top, which is optimistic.
- **Floor check (bear):** 45x is the band's all-time minimum (FY20, 45.6x), and 5% growth matches the current near-flat normalised profit. This is a real worst case.
- **Entry price for ~12%/yr to the base case:** ₹533 ÷ 1.12³ = **₹379** (est.).
- **Would you add if it halved?** At ~₹215 it would trade at ~40x TTM, below its historical floor. That is tempting for this franchise, but only if post-lease FCF keeps improving.

## Gate 6 — Discipline

Not scored. The stock is −23.7% in 1 year and −8.8%/yr over 5 years, so this is not a FOMO moment. The risk runs the other way: anchoring on past 90x+ multiples makes 80x look "cheap".

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% or rising | ✅ Clear on pledge: 1.35% of promoter holding (36 lakh shares, 0.55% of capital), flat Mar–Sep 2026. It secures Jubilant Enpro's loan from Bajaj Finance. ⚪ **NDU not verified:** none found; the FY26 Reg 31(4) declaration was reported only by a secondary source | Trendlyne SHP; Emkay; investywise/scanx (secondary) |
| Auditor resigned / qualified opinion | ✅ FY26 standalone opinion unmodified (Deloitte). ⚠️ CARO notes: audit trail not enabled for two legacy software systems (1 Apr–11 Dec 2025); lease deeds not executed in the lessee's name for 40 properties given on lease. Both are procedural, not money-related | IIFL copy of FY26 auditor's report; NSE outcome 20 May 2026 |
| Cash conversion: 5-yr OCF < 50% of PAT | ✅ Clear: 356% as reported (₹6,518 Cr OCF vs ₹1,832 Cr PAT, FY22–26); **232% after lease payments**. FCF after leases is the real weakness (17%, Gate 2) | Screener; stockanalysis |
| Receivables outgrowing revenue | ✅ Clear: debtor days 17 → 15 → 14 (FY24–26), falling | Screener |
| Material related-party / group lending | ⚪ Grey: related-party note not read. Guarantees of ₹1,229 Cr outstanding are to **subsidiaries** (CARO iii), not the promoter group | FY26 auditor's report |
| SEBI / ED / SFIO action | ✅ None found (limited search) | web search |
| GSM list | ✅ F&O stock, ₹74 Cr daily turnover; list not checked directly | local NSE store |
| Dilution | ✅ Clear: equity capital ₹132 Cr unchanged since FY19 (2019 bonus only); trust buys shares in the market | Screener; stockanalysis |
| ⚠️ Promoter holding down >10 pts in 3 yrs | ✅ Clear: −1.67 pts (Jun 2025) | Screener |
| ⚠️ Contingent liabilities | ⚪ Grey: total not read. Disputed dues include an income-tax demand of ₹216 Cr (FY21) and GST of ₹95 Cr. A KAM flags GST anti-profiteering litigation. Net worth ~₹2,292 Cr | FY26 auditor's report (CARO vii) |
| ⚠️ ASM / free float | ✅ Clear | — |

---

## Key risks

1. **Growth stall:** India LFL is 2.5–4.1% while ~9%/yr store growth continues. Without a better LFL, new stores dilute returns and the 80x multiple has no support.
2. **Cash vs. accounting:** rent and store capex absorb most of the OCF. Owners have received ~17% of reported profit as FCF over 5 years.
3. **Turkey (DP Eurasia):** hyperinflation accounting, lira risk and acquisition debt add noise to consolidated profit (Eurasia LFL −2.1% in Q2 FY27).
4. **Franchise dependence:** the core brand belongs to Domino's Pizza Inc; royalty terms or renewal are outside JFL's control.
5. **Finance leadership gap:** the CFO leaves 8 Jan 2027 with no successor named.

---

## Mirror test

> "I'm buying Jubilant FoodWorks at ₹430 because:
> 1. The business is delivering Domino's pizza across urban India; I understand it.
> 2. Its moat is delivery density and scale on a licensed brand. It is stable, with pricing power under pressure.
> 3. Management is a family-controlled professional team with mixed capital allocation, adequate but not outstanding.
> 4. The current price is about ___ of intrinsic value — **cannot be completed.** The base case returns ~7.7%/yr; there is no discount.
> 5. If I'm wrong, the downside is ~35% (bear at the all-time-low multiple)."

**Line 4 fails. Not passed.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Jubilant FoodWorks | ❌ Fail (price, no veto) | ★★★★☆ | ★★☆☆☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | India's Domino's franchise at 80x TTM earnings and a ~1% post-lease FCF yield. Base case 7.7%/yr, a hair under the 8% floor. Watch list: ~₹379, or LFL back above 7% with rising post-lease FCF. |

**Gaps to close before acting:** the consolidated audit report and contingent-liability note; the related-party note; NDU columns in the Sep 2026 shareholding pattern (NSE filing timed out); confirmation of the Russia gain (₹84.7 Cr) and of borrowings ex-lease from the filings.

> "Price is what you pay; value is what you get." — Warren Buffett

---

## Sources

- Screener.in, JUBLFOOD consolidated: https://www.screener.in/company/JUBLFOOD/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:JUBLFOOD overview, income statement, cash flow (fetched 21 Dec 2026)
- Trendlyne shareholding / pledge: https://trendlyne.com/equity/share-holding/701/JUBLFOOD/latest/jubilant-foodworks-ltd
- Local NSE price store: `python3 tools/india_data.py quote / history / pe-band / marketcap JUBLFOOD` (data to 21 Dec 2026)
- compoundingai, Q2 FY27 analysis (Russia gain, borrowings, FCFF): https://compoundingai.in/market-news/jublfood-q2-fy27-results-analysis
- Kotak Neo / Sahi, Q2 FY27 revenue ₹2,608.7 Cr: https://www.kotakneo.com/news/stocks/jubilant-foodworks-q2-fy27-revenue-rises-11-9-percent/
- Upstox, Q2 FY26 operating metrics: https://upstox.com/news/market-news/stocks/jubilant-food-works-shares-surge-most-in-over-15-months-after-profit-nearly-triples-in-q2-here-is-what-analysts-say/article-184647
- IIFL, FY26 auditor's report (standalone): https://www.indiainfoline.com/company/jubilant-foodworks-ltd/reports/auditors-report
- Pledge disclosures: https://www.investywise.com/?p=58502 · https://filingreader.com/news-wire/mumbai/2025-08-19/jubilant-foodworks-promoter-releases-major-share-pledge · https://scanx.trade/stock-market-news/companies/jubilant-foodworks-declares-no-share-encumbrance-for-fy26-under-sebi-regulations/38363178
- CFO resignation: https://www.indiainfoline.com/news/companies/jubilant-foodworks-cfo-resigns-to-leave-on-january-8-shares-decline-2
