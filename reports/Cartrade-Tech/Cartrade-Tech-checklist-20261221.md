# CarTrade Tech — Buffett Pre-Purchase Checklist

**Ticker:** NSE: CARTRADE · BSE: 543333 · **Data cut-off:** price at NSE close 21 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026; Q3 FY27 results are not due until mid-Feb 2027) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY ZONE: no veto fires, but the base case is only 9.6%/yr

- **Base-case return:** price ₹2,517.90 → 3-yr base target ₹3,318 = **9.6%/yr price CAGR + 0.00% dividend yield = 9.6%/yr**. That falls in the 8–12% band, so GREY is the ceiling.
- **Flat-multiple test:** at today's 52.4x reported PE, base EPS growth alone gives **18.0%/yr** (target ₹4,137). It clears 12%, so the test is not the binding constraint. The ceiling comes from the base case assuming the multiple falls to 42x.
- **Knife-edge:** at a 42x exit, the verdict is GREY only for EPS growth between **16.2% and 20.5%/yr**. Below that it is FAIL, above it PASS is possible. At 18% growth, a ≥44.8x exit would clear 12%.
- **What a pass needs:** a price near **₹2,362 (est.)**, where the base case returns 12%/yr, or evidence that EPS can compound above ~20% after tax normalises.
- **Business quality:** ROE is only **9.5%** (FY26, owners), held down by ~₹1,500 Cr of acquired goodwill and intangibles (est.) and ~₹1,000 Cr+ of treasury cash. Cash conversion is strong and there is no debt.

---

## Information richness: Grade B

Listed since Aug 2021. Quarterly filings, an audited FY26 results PDF (read for this report) and concall coverage are available. Before FY23 the numbers are noisy (an FY22 loss with expenses of ₹446 Cr, cause not verified; an FY24 profit dip), so 5-yr averages and the PE band are distorted.

**Bonus/split check:** the local NSE store shows no split or bonus since listing. Equity capital jumped from ₹4 Cr to ₹47 Cr in FY22 around the IPO (cause not verified). The PE band therefore uses FY23–FY26 EPS only, all on today's share basis.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis / filing | Check |
|---|---|---|---|---|
| Share price (21 Dec 2026) | ₹2,517.90 | ₹2,518 | ₹2,520 (stockanalysis) · NSE store ₹2,517.90 | ✅ |
| Shares outstanding | 4.866 Cr | 4.866 Cr (implied from market cap) | 4.851 Cr | ✅ 0.3% gap. Share capital ₹47.88 Cr at FV ₹10 = 4.788 Cr at Mar-26 (filing); ESOP exercises since |
| Market cap | ₹12,252 Cr | ₹12,252 Cr | ₹12,225 Cr | ✅ price × shares recomputed (`india_data.py marketcap`): 0.00% / 0.09% |
| FY26 revenue from operations | ₹779 Cr (+21.5%) | 779 | 779.27 (audited filing) | ✅ |
| FY26 PAT, total | ₹243.5 Cr | 244 | 243.51 (filing) | ✅ |
| FY26 PAT, owners of parent | ₹223.0 Cr | — | 223.00 (filing); NCI ₹20.5 Cr | single source (primary) |
| TTM revenue (Q3 FY26–Q2 FY27) | ₹827 Cr | 827 | 8.27B | ✅ |
| TTM PAT | Screener ₹255 Cr vs stockanalysis ₹231 Cr | 255 | 231 | ❌ 9.4% gap, **likely explained**: Screener's figure includes non-controlling interest (FY26 NCI ₹20.5 Cr per filing; subsidiary not identified in the filing read). Owners' TTM ≈ basic EPS 48.08 × ~4.80 Cr shares ≈ ₹231 Cr (est.), which matches stockanalysis |
| TTM EPS | ₹48.08 basic | 48.08 | 46.20 (likely diluted) | ⚠️ 3.9% gap. FY26 basic 46.80 vs diluted 44.60 (filing): ESOPs dilute ~4.7% |
| Book value / share | ₹541 | 541 | PB 4.66x | ✅ |
| Owners' equity (Mar-26) | ₹2,483 Cr | 2,484 | 2,483.39 (filing) | ✅ |
| Cash & investments | ~₹1,000–1,400 Cr | investments ₹910 Cr | cash ₹1,088 Cr (stockanalysis); "reserves above ₹1,400 Cr" (concall, Sep-26) | ⚠️ definitions differ; not used in scoring beyond "large net cash" |
| Borrowings | ₹140 Cr (Mar-26) | 140 | lease liabilities ₹109 Cr non-current (filing) | ✅ these are leases, no bank debt |
| Dividend | none ever | 0% payout | none | ✅ |
| Promoter holding | **none**: no promoter category | no promoter row | 0.00% (aggregators) | ✅ (SHP filing itself not read) |

**Profit quality note:** other income was **31% of FY26 PBT** (₹90.5 Cr: ₹43.1 Cr fair-value/sale gains on investments, ₹28.0 Cr interest, ₹15.6 Cr liabilities written back). The FY26 tax rate was only **16.0%**, including a ₹7.6 Cr prior-year credit. In Q2 FY27 the tax rate rose to **22.8%** (PBT ₹85.45 Cr, PAT ₹65.95 Cr) as OLX's tax shelters ran out. This is why H1 FY27 EPS grew only **6.3%** while operating profit grew **28.7%** and revenue **13.1%**.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** three online/offline auto marketplaces. **Consumer** (CarWale, BikeWale etc.: new-vehicle leads and ads for OEMs and dealers): FY26 revenue ₹308 Cr, segment margin 40%. **Remarketing** (Shriram Automall: physical plus online auctions of used and repossessed vehicles for lenders): ₹259 Cr, 28%. **Classifieds** (OLX India): ₹218 Cr, 35%. Source: FY26 segment note.
- **In 10 years:** very likely still matching vehicle buyers, sellers, lenders and OEMs. The business is a toll on India's auto and used-goods transactions.
- **Key variables:** OEM ad and lead budgets, lender repossession volumes, OLX monetisation, Google/Meta traffic costs, competition (CarDekho, Spinny/Cars24 for used cars).
- **Why not 5 stars:** three different businesses, and OLX's turnaround is recent. A large part of profit is treasury income and tax effects.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | CarTrade | Standard | Pass? |
|---|---|---|---|
| ROE | FY26 9.5% (owners, avg equity); 5-yr avg ~3% (Screener) | >15% | ❌ |
| Gross margin | 60.7% (stockanalysis) | >40% | ✅ |
| FCF ≈ net profit | FY26 OCF ₹257 Cr vs PAT ₹244 Cr; TTM FCF ₹241 Cr | ≈100% | ✅ |
| Capex intensity | FY26 capex ₹26.6 Cr = 3.4% of revenue | asset-light | ✅ |
| Debt / net profit | 0.6 years (₹140 Cr lease liabilities ÷ ₹231 Cr) | <3 years | ✅ |

Four of five pass, but the one that fails is the core metric. The rubric count says ★4; it is scored **★3** because 9.5% ROE on owners' equity is about two-thirds of the bar, and the 5-year average is ~3%. ROE is depressed by acquired goodwill and intangibles (fixed assets ₹1,522 Cr, mostly from acquisitions (est.)) and idle cash. Operating returns on tangible capital are high: consumer earns a 40% segment margin on a light asset base.

**On the other hand:** ROE has risen every year since FY24 (Screener: 3% → 6% → 10%), and OPM went from 9% (FY23) to 35% (TTM). Management's "₹1,000 Cr profit company in 4–5 years" aspiration (concall, not formal guidance) implies **34–44%/yr** profit growth from ~₹231 Cr, well above this report's base case.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | Partial | CarWale/BikeWale are leading auto-research portals; OLX is a household name for classifieds | Stable |
| Switching costs | Partial | Lenders use Shriram Automall's yards and auction network for repossessed stock | Stable |
| Network effects | Yes | OLX and the auction platform: more buyers bring more sellers. Classifieds revenue +26% in Q2 FY27 | Widening (OLX monetisation) |
| Scale / cost | Partial | Physical yard network in remarketing; OEM ad budget share in consumer | Stable |
| Technology / patents | No | — | — |

**If a competitor got ₹10,000 Cr:** they could buy traffic (CarDekho, Google itself), but rebuilding OLX's two-sided liquidity and a lender auction network would take years.
**On the other hand:** consumer revenue grew only 4% YoY in Q2 FY27. Auto-portal leads depend on search traffic, which AI-driven search could divert. OEMs can shift ad budgets quickly.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | FY25–26 delivered a sharp margin turnaround (OPM 16% → 33%); OLX integration has gone well. Concall guidance is qualitative |
| Capital allocation | No dividend or buyback despite ₹1,000 Cr+ of cash and investments; growth through acquisitions (Shriram Automall, OLX India). Cash earns treasury yields. ❌ for minority shareholders so far |
| Shareholder alignment | **No promoter.** Insider ownership 0.05% (stockanalysis). Largest holders are institutions (Macritchie Investments 9.05% at Mar-26; SMALLCAP World Fund 6.27% after Nov-26 purchases). Founder/CEO stake **not verified** |
| Dilution / SBC | Share-based expense ₹15.5 Cr in FY26 (5.4% of PBT); diluted EPS 4.7% below basic; ESOP proceeds ₹16.1 Cr. Share count +0.9% in FY26 (4.744 → 4.788 Cr) |
| Governance | Auditor S.R. Batliboi & Associates LLP (EY network): **unmodified opinion on FY26 audited results** (company's covering letter in the board-outcome filing, 7 May 2026). The FY26 annual report audit report was not read |
| Runs without the CEO? | Partly: three operating subsidiaries with their own management, but capital allocation is concentrated |

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value |
|---|---|
| PE, reported TTM (basic EPS ₹48.08) | **52.4x** (Screener 51.5x) |
| PE, diluted TTM (EPS ₹46.20) | 54.5x |
| Forward PE | 41.7x (stockanalysis consensus) |
| PB | 4.65x |
| Dividend yield | 0.00% |
| FCF yield (TTM FCF ₹241 Cr) | 1.97% |

**PE band (`india_data.py pe-band`, NSE prices ÷ Screener FY EPS, FY23–FY26):** range 34.9x–592.5x. The band is **short (listed Aug 2021) and distorted**: FY24 EPS of ₹3.05 produced 220–592x multiples. The percentile output (6th–8th) is not a meaningful "cheap" signal. In clean-earnings years the trailing PE ranged 49–115x (FY25 EPS) and 35–69x (FY26 EPS, current year).

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹48.08 TTM):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | Total | Per year |
|---|---|---|---|---|---|---|
| Bull | 28% | 55x | ₹100.8 | ₹5,546 | +120% | +30.1% |
| Base | 18% | 42x | ₹79.0 | ₹3,318 | +32% | **+9.6%** |
| Bear | 8% | 35x | ₹60.6 | ₹2,120 | −16% | −5.6% |
| Flat multiple | 18% | 52.4x (today) | ₹79.0 | ₹4,137 | +64% | **+18.0%** |

- **Base anchors:** 18% EPS growth sits between H1 FY27 EPS growth (6.3%, tax-hit) and operating-profit growth (28.7%). Revenue is compounding ~13–16% with operating leverage, offset by a tax rate normalising from 16% toward ~23–25% and other income (31% of PBT) that is not growing. The 42x exit is close to today's consensus forward PE (41.7x), i.e. the market's own multiple on next year's earnings.
- **On the other hand (consensus):** the 41.7x forward PE implies consensus next-year EPS of ~₹60.3, i.e. **~25.5% growth** on basic TTM EPS (~31% on stockanalysis's diluted 46.20). That is above the 20.5% PASS threshold. The 3-year base sits at 18% because one strong year is not three: the tax rate is still rising (Q2 FY27 22.8% vs 16.0% FY26), other income (31% of PBT) is not growing, and H1 FY27 EPS grew only 6.3%. If consensus proves right for three years, the verdict would move up.
- **Ceiling check (bull):** 28% EPS growth needs revenue of ~₹1,429 Cr (est., at 20%/yr) and owners' profit of ~₹491 Cr (est., ₹100.8 EPS × 4.866 Cr shares) in 3 years. That is still under half of management's ₹1,000 Cr aspiration, so the bull case does not exceed the company's own stated ceiling. An independent TAM figure was not verified.
- **Floor check (bear):** a 35x exit is the **lowest trailing PE seen since listing** (34.9x, FY26 band). 8% growth means tax normalisation eats most of the operating growth. The history is only ~4 years, so a lower trough (e.g. 25–30x, typical for slower-growth internet names (est.)) cannot be ruled out. At 30x the bear target would be ₹1,817 (−28%).
- **Entry price for 12%/yr to the base case:** ₹3,318 ÷ 1.12³ = **₹2,362** (est.).
- **Would you add if it halved?** At ~₹1,260 it would be ~26x TTM EPS with cash and investments of ~18–23% of market cap. Yes, if OLX growth holds.

## Gate 6 — Discipline

Not scored. The stock is −8% over 1 year and −23% from its 52-week high, after +158% in FY25. It has been on BSE's ASM list seven times since 2023 (last exit 13 Jul 2026), which says momentum traders drive the price. Don't buy because of the 3-yr chart (+51.9%/yr).

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge / encumbrance >25% or rising | ✅ **N/A**: no promoter category (so no pledge or NDU possible at promoter level). SHP filing not read directly | Screener SHP (no promoter row); aggregators 0.00% |
| Auditor resigned / qualified opinion | ⚪ Grey: FY26 unmodified opinion per the company's covering letter (S.R. Batliboi); audit report text, FY24–25 opinions and CARO remarks not read. No resignation found | NSE board outcome, 7 May 2026 |
| Cash conversion: 5-yr OCF < 50% of PAT | ✅ Clear: FY22–26 OCF ₹555 Cr vs PAT ₹328 Cr = **169%** (110% excluding the FY22 loss year) | Screener cash flow; FY26 filing |
| Receivables outgrowing revenue | ✅ Clear: debtor days 55 → 49 → 44 (FY24–26) | Screener |
| Material related-party / group lending | ⚪ Grey: not verified (no promoter group, but the annual report's RPT note was not read) | — |
| SEBI / ED / SFIO / CBI action | ✅ None found; Q2 FY27 governance filing reports no fines or penalties | NSE governance filing, Oct 2026; web search |
| GSM list | ✅ Not on GSM (never listed) | Trendlyne, 21 Dec 2026 |
| Dilution | ✅ Clear: share capital ₹47 Cr (FY22) → ₹48 Cr (FY26), ~+2% in 4 years; ESOP-driven | Screener; filing |
| ⚠️ Promoter holding falling | ✅ N/A (no promoter) | — |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: not checked | — |
| ⚠️ ASM / free float | ✅ Not on ASM now (exited 13 Jul 2026), but seven ASM stints since 2023. ₹80 Cr average daily turnover | Trendlyne; NSE store |

---

## Key risks

1. **Tax and other-income normalisation:** the tax rate is rising from 16% toward ~23–25%, and a third of PBT is treasury income. Reported EPS growth could lag operating growth for several more quarters, as in H1 FY27 (+6%).
2. **Valuation:** 52x reported earnings with no dividend; the bear case is −16% even at the all-time-low multiple.
3. **Traffic dependence:** consumer portals rely on search and social traffic; AI search answers and OEM ad-budget cuts could hit the highest-margin segment (40%).
4. **Capital allocation:** ₹1,000 Cr+ of cash with no payout policy; the risk is a value-destroying acquisition.
5. **Repossession cycle:** remarketing volumes depend on lender repossessions, which fall when credit is benign.

---

## Mirror test

> "I'm buying CarTrade Tech at ₹2,518 because:
> 1. The business is three vehicle and classified marketplaces (CarWale, Shriram Automall, OLX) that take a toll on transactions; I understand it.
> 2. Its moat is network effects in OLX and the auction platform plus brand in auto research, stable to widening.
> 3. Management has turned margins around and runs a clean balance sheet, but hoards cash and has no owner-promoter; acceptable, not outstanding.
> 4. The current price is about ___ of intrinsic value — **cannot be completed with a discount**: the base case returns ~9.6%/yr, roughly fair value.
> 5. If I'm wrong, the downside is ~16% at the lowest multiple seen so far, ~28% if it de-rates to 30x."

**Line 4 fails. Grey.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| CarTrade Tech | ❓ Grey | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | Debt-free, cash-generative marketplace group with an improving but still sub-10% ROE; at 52x the base case is ~9.6%/yr. Revisit near ₹2,360 or if post-tax EPS growth sustains >20%. |

**Gaps to close before acting:** read the FY26 annual report (auditor's report, RPT note, contingent liabilities, goodwill/intangibles split); confirm the founder/CEO stake and the Shriram Automall ownership %; read the Sep-26 shareholding pattern filing directly.

> "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." — Warren Buffett. CarTrade is a fair-to-good company at a full price.

---

## Sources

- Screener.in, CarTrade consolidated: https://www.screener.in/company/CARTRADE/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:CARTRADE statistics: https://stockanalysis.com/quote/nse/CARTRADE/statistics/ (updated 21 Dec 2026)
- NSE, FY26 board outcome with audited results, segments and auditor statement: https://nsearchives.nseindia.com/corporate/CARTRADE_07052026113614_Outcome_of_BM.pdf
- NSE governance filing, Q2 FY27 (no fines): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_GOVERNANCE_204257_26102026164924_iXBRL_WEB.html
- Multibagg, Q2 FY27 concall (record PBT, segment growth, ₹1,000 Cr aspiration): https://www.multibagg.ai/market-pulse/articles/cartrade-tech-record-pbt-margin-concall-cmw37ut3o000r2hmn7xr3xzwq
- Inc42 / Entrackr, Q2 FY27 results: https://inc42.com/buzz/cartrade-q2-profit-rises-3-yoy-to-₹66-cr-revenue-up-10/ · https://entrackr.com/fintrackr/cartrade-posts-rs-213-cr-revenue-and-rs-66-cr-profit-in-q2-fy27-12760382
- Trendlyne, ASM/GSM history: https://trendlyne.com/equity/asm-status/621767/543333/cartrade-tech-ltd/
- Shareholding aggregators via web search (0% promoter; Macritchie 9.05% at Mar-26), e.g. https://www.canmoney.in/fundamental/shareholdingpattern/cartrade-tech-ltd
- Local NSE bhavcopy store: `tools/india_data.py quote / history / pe-band / marketcap CARTRADE` (21 Dec 2026)
