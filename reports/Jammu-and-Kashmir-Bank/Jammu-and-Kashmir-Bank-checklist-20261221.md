# Jammu & Kashmir Bank — Buffett Pre-Purchase Checklist

**Ticker:** NSE: J&KBANK · **Data cut-off:** price at close 21 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, results 22 Oct 2026) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated unless stated. FY = April–March. Track: financial (state-government-controlled private-sector bank).

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY (base case 8.6%/yr, in the 8–12% band; flat multiple 10.6%; no veto)

- **No veto fires.** The FY26 audit opinion is reported as unmodified. The promoter is the J&K government (59.40%, flat for 8 quarters). Dilution in the 3-yr window is +6.8%.
- **Asset quality is the best in a decade.** GNPA is 2.23% and NNPA 0.51%, with a PCR of 91.76%. CRAR is 16.57% and CET1 13.88%. CASA is 41.97%.
- **Reported earnings overstate the run-rate.**
  - Q4 FY26 tax was 7%. At a normal 26% (est.), TTM EPS falls from ₹21.44 to **₹19.99 (est.)**, so the normalised PE is **6.87x** against 6.40x reported.
  - H1 FY27 PAT was ₹982 Cr, flat against ₹980 Cr a year earlier.
  - Credit cost was 0.01% in FY26 and 0.18% in H1 FY27, close to zero.
- **There is no dividend.** None was proposed for FY26 (₹2.15 was paid for FY25), so the yield is **0%** and every return below is price-only.
- **Base case:** EPS grows 10.6%/yr after dilution and exits at 6.5x, giving **₹175.8**. That is an **8.58%/yr price CAGR plus a 0% dividend = 8.6%/yr: GREY** (8–12% band).
- **Flat-multiple test:** at an unchanged multiple on reported EPS, the price CAGR equals EPS growth, **10.6%/yr + 0% = 10.6% < 12%**. PASS is ruled out regardless.
- **Sensitivity:**
  - The verdict is close to the FAIL line. If assets grow at the 12% credit guidance rather than 13%, EPS growth falls to 9.6%/yr and the return to 7.6%/yr: FAIL.
  - An exit at the 6.1x band median also gives 6.3%: FAIL.
  - It cannot be a PASS without a re-rating above ~7.1x on normalised EPS.
- **Entry for 12%/yr:** ~₹125 (est.).

---

## Information richness: Grade B

- **Coverage:** quarterly filings and Screener/stockanalysis cover the bank well. Broker coverage is thinner than for national banks.
- **Gaps:**
  - NIM for Q2 FY27 alone and for FY26 is not disclosed in the sources read; only the H1 FY27 figure (3.22%) is available.
  - The cause of the low Q4 FY26 tax is not confirmed.
  - The FY24/FY25 audit opinions and the status of the GST demand after the April 2025 stay are not verified.
- **Consensus trap:** "a turnaround bank at 0.86x book" is a crowded story after a +31%/yr 5-yr price CAGR.

---

## Core data (two sources, cross-checked)

| Metric (₹ Cr unless stated) | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Price (21 Dec 2026) | ₹137.32 | ₹137 | ₹137.32 | ✅ also NSE bhavcopy (local store) |
| Shares outstanding | 110.12 Cr | equity capital ₹110 Cr ÷ FV ₹1; PAT 2,362 ÷ EPS 21.44 = 110.17 Cr | 1.10B | ✅ three bases agree within 0.1% |
| Market cap | ₹15,122 Cr | ₹15,121 Cr | ₹15,121 Cr | ✅ 0.00% gap (`india_data.py marketcap`) |
| TTM net profit | ₹2,362 | 2,362 | 2,362 | ✅ 0% |
| TTM EPS (reported) | ₹21.44 | 21.44 | 21.43 | ✅ |
| FY26 net profit | ₹2,360 consol. / ₹2,363.5 standalone (+13.5%) | 2,360 | — | ✅ Quartr Q4 FY26 summary, PSU Connect |
| Q2 FY27 profit | ₹553 consol. / ₹546 standalone (+10.6% YoY standalone) | 553 | — | ✅ PSU Connect, Greater Kashmir |
| Book value / share | ₹159.3 (Sep-26: equity 110 + reserves 17,433) | 159 | — | ✅ P/B 0.86x |
| Dividend | FY26: **none proposed** (FY25 ₹2.15, FY24 ₹2.15) | payout 0%, yield 0.00% | no dividend in past year | ✅ three sources (incl. Quartr) |
| Stage-1 numbers (Yahoo) | ROE 14%, PE 6.6x, mcap ₹15,487 Cr | — | — | ROE and PE broadly consistent; mcap 2.4% above today's |

**Normalisation (pe_basis = normalised):**
- **Low Q4 FY26 tax:** Q4 FY26 PBT was ₹862 Cr with tax at 7%, against 22–31% in other quarters. Taxed at 26% (est.), PAT would have been ₹637.9 Cr, so ₹161.1 Cr is treated as one-off (cause not confirmed). Normalised TTM PAT is ₹2,201 Cr and **EPS ₹19.99 (est.)**.
- **Underlying trend:** TTM PBT is ₹3,008 Cr against ₹2,862 Cr a year earlier, **+5.1%**. The headline +13% profit growth comes mostly from the tax line.
- **Credit cost:** 0.01% in FY26 and 0.18% in H1 FY27 (annualised), against management's own guidance of 0.1–0.2% before ECL. No further adjustment is made, but the bear case covers it.
- **Bonus/split:** `india_data.py quote` lists no split or bonus in the last 5 years, and Screener shows FV ₹1 with EPS on the current share basis. The price store is split-adjusted.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** the bank takes ₹1.77 lakh Cr of deposits, 42% of them CASA. Its dominant base is the UT of J&K and Ladakh, where it is also the government's banker. It lends ₹1.34 lakh Cr (gross) to retail (about 60% of incremental credit), agriculture, government-linked and corporate borrowers. It earns a ~3.2% NIM (H1 FY27) plus fees and treasury income.
- **In 10 years:** very likely still the dominant J&K bank under state control.
- **Key variables:** the J&K economy and security situation, the credit cycle (FY17 and FY20 were loss years), deposit costs, the ECL transition and government direction.
- **Not 5 stars:** a concentrated regional book, a political-economy overlay and a history of credit/governance shocks.

## Gate 2 — Is it a good business? (lender metrics) ★★★☆☆

| Metric | J&K Bank | Standard | Pass? |
|---|---|---|---|
| ROE (Screener, consolidated) | 15% last yr · 16% 3-yr · 14% 5-yr · **7% 10-yr** | >15% good | ⚠️ recent ok; 10-yr poor (FY17 −27%, FY20 −18%) |
| ROA | 1.07% Q2 FY27; 1.12% normalised TTM (est.) vs FY27 guidance ~1.2–1.4% | ≥1% | ✅ adequate |
| GNPA / NNPA | 2.23% / 0.51% (Mar-24: 4.08% / 0.79%) | <3% / <1% | ✅ |
| PCR | 91.76% | >70% | ✅ |
| Slippage / credit cost | 0.35% annualised Q2 slippage; credit cost 0.18% H1 (0.01% FY26) | <1% | ✅ but **unsustainably low** |
| NIM | 3.22% H1 FY27; FY27 guidance ~3.5%; management admits FY26 contraction | ~3%+ | ✅ / ⚠️ falling |
| CASA | 41.97% (45.65% at Mar-26) · cost of deposits 4.79% (4.70%) | >35% strong | ✅ strong but **−3.7 pp in 6 months** |
| CRAR / CET1 | 16.57% / 13.88% | CET1 >11% | ✅ |
| Loans vs deposits | gross advances +6.9% in H1 vs deposits +6.9% (16.3% YoY); CD ratio 74% | balanced | ✅ |

The data show a sharply cleaner balance sheet: GNPA has fallen from 4.08% to 2.23% in 30 months, and CASA remains above 40%. **On the other hand:**
- ROE averaged 7% over 10 years.
- Current ROA depends on near-zero credit cost and recoveries.
- CASA fell 3.7 pp in six months.
- Management plans a ₹1,000 Cr equity raise despite a 13.88% CET1. That is a signal that growth needs outside capital.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Regional franchise / government banker | Yes | Banker to the UT government; dense branch network in J&K | Stable |
| Low-cost funding | Yes | CASA ~42–46%, among the highest of mid-size banks | Narrowing (45.65% → 41.97%) |
| Switching costs | Moderate | Salary and government accounts are sticky | Stable |
| Scale / technology | No | Small nationally; private and PSU banks are expanding in J&K | — |

**If a rival got ₹1 lakh Cr:** it could not quickly replicate the government-banker role or the local deposit base. **On the other hand:** the moat is geographic and political, not economic. Outside J&K the bank has no edge, and its own lending outside the state produced the large past losses.

## Gate 4 — Management ★★☆☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | FY26 CASA (45.65%) beat guidance; NIM missed. FY27 ROA guidance has been trimmed from 1.25–1.3% to 1.2% (Q2 call). H1 FY27 profit is flat YoY |
| Capital allocation | No FY26 dividend despite record profit. A ₹1,000 Cr Tier-1 raise (approved at the AGM on 22 Sep 2026) would be ~6.6% dilution at today's price, which is below book (0.86x). Equity capital has risen from ₹71 Cr (FY21) to ₹110 Cr through repeated raises |
| Government influence | The J&K government holds 59.40%. Board and chairman appointments are political: the chairman was removed in 2019 and the stock fell ~13–20% |
| Governance history | Cases involve **former** chairmen and officials, with the bank as victim: a court ordered ACB charges in a backdoor-appointments case (reported Feb 2026), a CBI case over the 2010 Mumbai building purchase, and an ACB chargesheet in a ₹270 Cr loan fraud. No open action against the bank itself or its promoter was found. **⚠️ GST demand of ₹16,261–16,322 Cr (half of it penalty) is ~93% of net worth and is stayed by the High Court (Apr 2025); its later status is not verified.** This drops one star under the contingent-liability rule |
| Audit | FY26 standalone and consolidated opinions are unmodified (Quartr Q4 summary), with a C&AG supplementary audit. Statutory central auditors rotated at the end of tenure (18 Sep 2026), not mid-term. FY24/FY25 opinions not read: Grey |
| Runs without the CEO? | Yes, it is an institution, though leadership changes have repeatedly moved the stock |

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value | History |
|---|---|---|
| PE, reported TTM | 6.40x (EPS ₹21.44) | band (FY19, FY21–26 EPS): min 1.5x · p10 4.4x · p25 5.4x · **median 6.1x** · p75 7.1x · p90 9.4x · max 12.9x → 60th percentile on FY26 EPS |
| **PE, normalised TTM** | **6.87x** (EPS ₹19.99, est.) | above the band median |
| Forward PE | 6.62x (stockanalysis) | — |
| P/B | 0.86x (book ₹159.3) | — |
| Dividend yield | **0%** | FY26 none; FY25 ₹2.15 |

The PE band is from `tools/india_data.py pe-band`: NSE adjusted prices ÷ Screener consolidated FY EPS. FY17 and FY20 are excluded as loss years.

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹19.99 normalised):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | Price CAGR | + dividend | Total |
|---|---|---|---|---|---|---|---|
| Bull | 15% | 8.0x | ₹30.40 | ₹243.2 | +21.0% | 0% | 21.0% |
| Base | 10.6% | 6.5x | ₹27.04 | ₹175.8 | **+8.58%** | 0% | **8.6% → GREY** |
| Bear | −10% | 4.4x | ₹14.57 | ₹64.1 | −22.4% | 0% | −22.4% (−53% over 3 yrs) |

- **Base growth:**
  - Assets grow ~13%/yr. That is the midpoint between FY27 credit guidance of 12% (which management calls conservative) and the Q2 call's 14%+ loan target; deposits grew +16% YoY.
  - ROA is held at ~1.1%, because higher NIM guidance is offset by normal credit cost and ECL.
  - The ~6.6% one-time dilution from the ₹1,000 Cr raise is deducted: (1.13³ ÷ 1.066)^(1/3) − 1 = **EPS 10.6%/yr (est.)**.
  - The exit of 6.5x sits between the band median (6.1x) and today's normalised 6.87x.
- **Ceiling check (bull):** 15% EPS growth requires ROA to reach the 1.4% guidance with no credit-cost normalisation. An 8x exit sits between the band's p75 and p90.
- **Floor check (bear):** anchored on absolute history, not on today's price. Credit cost returns to ≥1% and ECL hits the P&L, taking ROA to ~0.6% (est.). That is far milder than FY17/FY20, when the bank made losses. The 4.4x exit is the band's p10 and implies ~0.35x of today's book. In FY20 the stock traded at ₹12.45 (adjusted).
- **Sensitivity (annual return, price only = total, since the yield is 0%):**

| | Exit 5.5x | Exit 6.1x | Exit 6.5x | Exit 6.87x | Exit 7.5x |
|---|---|---|---|---|---|
| 8% growth | 0.3% | 3.8% | 6.0% | 8.0% | 11.2% |
| 10.6% growth | 2.7% | 6.3% | **8.6%** | 10.6% | 13.9% |
| 13% growth | 4.9% | 8.6% | 10.9% | 13.0% | 16.4% |

  Most of the grid lies below 12%. At 9.6% growth (12% asset growth) and a 6.5x exit, the return is 7.6% (FAIL).
- **Flat-multiple test:** at today's 6.40x on reported EPS (₹21.44), the price CAGR equals EPS growth, **10.6%/yr + 0% = 10.6% < 12% → capped at GREY**.
- **Entry for 12%/yr to the base case:** ₹175.8 ÷ 1.12³ = **₹125 (est.)**, about 6.3x normalised EPS and 0.79x book.
- **Would you add if it halved?** At ~₹69 the stock would be ~3.4x earnings and ~0.43x book. That is buyable only if the fall were not caused by a GST loss or a credit shock.

## Gate 6 — Discipline

Not scored. The stock is −31.9% from its 52-week high of ₹201.75 but +39.5% over 1 yr and +30.8%/yr over 5 yrs; over 3 years it is only +3.6%/yr. The pull is "cheap turnaround bank below book". Test whether the case survives without the words "0.86x book".

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge >25% or rising | ⚪ Grey: not verified. The promoter is the Government of J&K (59.40%, flat Dec-24 to Sep-26); a pledge or NDU is implausible for a sovereign holder, and Screener shows none, but the Reg 31(4) filing was not read | Screener shareholding |
| Auditor resigned / qualified | ✅ FY26 unmodified (single source); auditors rotated at the end of tenure Sep 2026, not mid-term. ⚪ FY24/FY25: Grey, not read | Quartr Q4 FY26; NSE/scanx auditor filings |
| Cash conversion (OCF/PAT) | n/a for banks | brief: financial track |
| Material related-party / group lending | ⚪ Grey: not verified (government-linked lending is structural) | — |
| SEBI / ED / SFIO / CBI action against company or promoter | ✅ None against the bank or promoter found. CBI/ACB cases target ex-chairmen and officials (bank as victim) | Organiser (Feb 2026), ThePrint, Kashmir Monitor |
| GSM list | ⚪ Not checked directly; unlikely with ₹60.8 Cr daily turnover | NSE bhavcopy |
| Dilution >25% in 3 yrs / below-market allotments | ✅ Clear: equity capital ₹103 → ₹110 Cr since Mar-23 (+6.8%). Since Mar-21 it is 71 → 110 (+55%) but outside the window, matched by profit up ~5x. The planned ₹1,000 Cr Tier-1 raise (~6.6%) is approved; whether it will be a QIP or a preferential issue is not verified; the FY24 issue (capital ₹103 → ₹110 Cr) type is not verified either | Screener; PSU Connect (AGM 22 Sep 2026) |
| ⚠️ Promoter holding down >10 pp in 3 yrs | ✅ Clear: −4.01 pp in 3 yrs (equity raises); flat for 8 quarters | Screener |
| ⚠️ Contingent liabilities >50% of net worth | **⚠️ Fires:** the GST demand of ₹16,261 Cr is 93% of net worth (₹17,543 Cr); Screener's contingent liabilities of ₹7,878 Cr (45%) appear to exclude it. Stayed by the J&K & Ladakh HC on 8 Apr 2025; current status not verified. −1 star on management and safety | Business Standard, Taxscan, bank stay-order filing |
| ⚠️ ASM / free float | ✅ Clear: ₹60.8 Cr average daily turnover, 41% delivery | NSE bhavcopy |

---

## Key risks

1. **Earnings quality:** the 7% Q4 tax rate, near-zero credit cost and recoveries flatter ROA. H1 FY27 PAT is flat YoY. ECL from April 2027 has no disclosed impact.
2. **GST demand of ~₹16.3k Cr (≈93% of net worth):** it is stayed, not resolved. An adverse outcome would be existential for equity. The bank says the demand relates to inter-branch transfer pricing for July 2017 to March 2020.
3. **Regional and political concentration:** J&K security and economy, state-directed lending, and leadership changes driven by politics.
4. **Dilution and no payout:** a ₹1,000 Cr raise below book and no FY26 dividend. Minority shareholders fund growth and receive no cash.
5. **Funding drift:** CASA fell from 45.65% to 41.97% and cost of deposits is rising, while NIM recovery is still only guidance.

---

## Mirror test

> "I'm buying J&K Bank at ₹137.32 because:
> 1. The business is gathering J&K deposits, including the government's, and lending them to retail, agri and government-linked borrowers. I understand it.
> 2. Its moat is a regional, government-backed deposit franchise. It is stable but geographic, and CASA is narrowing.
> 3. Management is state-appointed, pays no dividend, is raising equity below book and carries a long legacy of governance cases. **Not clearly trustworthy.**
> 4. The current price is roughly **1.1x the 12%-entry value (₹125, est.)**. The base case returns ~8.6%/yr with no dividend, so the **margin of safety is thin**.
> 5. If I'm wrong, the bear case loses ~53%, and the GST demand is a tail risk that the 0.86x book does not cover."

**Lines 3, 4 and 5 fail. Mirror test: not passed.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| J&K Bank | ❓ Grey (base 8.6%/yr; no veto) | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | Clean NPAs (2.23%/0.51%) and 42% CASA at 0.86x book, but normalised PE 6.87x is above its band median, there is no dividend, H1 profit is flat, a raise below book is coming and a ₹16k Cr GST demand is stayed, not resolved. Base ~8.6%/yr (FAIL at 12% asset growth or a band-median exit); flat multiple 10.6%. Watch level ~₹125. |

**Gaps to close before acting:**
- Cause of the Q4 FY26 7% tax rate (deferred tax or refund).
- Current status of the GST writ petition.
- FY24/FY25 audit opinions.
- Q2 FY27 NIM and ECL estimate from the investor presentation (8 Dec 2026).
- Structure and pricing of the ₹1,000 Cr raise.
- Reg 31(4) encumbrance filing.

> "Turnarounds seldom turn." — Warren Buffett. J&K Bank has turned, but at ~6.9x normalised earnings with no dividend, the price already assumes it stays turned.

---

## Sources

- Screener.in, J&KBANK consolidated: https://www.screener.in/company/J&KBANK/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:J&KBANK overview and dividend history: https://stockanalysis.com/quote/nse/J&KBANK/ · https://stockanalysis.com/quote/nse/J&KBANK/dividend/
- NSE bhavcopy via `tools/india_data.py` (quote, history, pe-band, marketcap; data to 21 Dec 2026)
- Sovrenn, Q2 FY27 concall (NIM 3.22% H1, CASA 41.97%, CRAR/CET1, ₹1,000 Cr raise, ROA guidance): https://www.sovrenn.com/knowledge/the-jammu-kashmir-bank-q2-fy27-concall-14-loan-growth-target-outlook
- Multibagg, Dec 2026 presentation (GNPA/NNPA/PCR history, deposits, CASA, credit cost): https://www.multibagg.ai/market-pulse/articles/j-k-bank-gnpa-slippages-ppt-cmxepgoeh000z28nteg9qbf29
- Quartr, Q4 FY26 summary (no FY26 dividend, unmodified opinion, FY27 guidance): https://quartr.com/events/jammu-and-kashmir-bank-limited-j-kbank-q4-25-26_F49pjNO6
- PSU Connect, Q2 FY27 profit ₹546 Cr: https://www.psuconnect.in/financial/j-k-bank-q2-net-profit-rises-28-8-qoq-to-546-cr
- GST demand and HC stay: Business Standard (Feb 2025), Taxscan, bank filing https://jkbank.com/pdfs/investor/announcements/Stay_Order_09042025.pdf (search results, not fetched)
- Governance cases: Organiser (Feb 2026), ThePrint, Kashmir Monitor (search results, not fetched); auditor rotation: scanx.trade / NSE filing 19 Sep 2026 (search results)
