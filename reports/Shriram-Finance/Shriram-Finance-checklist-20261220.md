# Shriram Finance — Buffett Pre-Purchase Checklist

**Ticker:** NSE: SHRIRAMFIN · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026) · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March. Track: financial (NBFC lender rules: FCF, gross margin and the OCF/PAT veto do not apply).

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY ZONE — no veto; good lender at a fair price, not a cheap one

- **No veto fired.** Two India red flags breach a literal threshold but are explained: promoter shares are 100% "encumbered" (transfer restrictions under the MUFG shareholders' agreement, no pledge found), and share count is up ~25.8% in 3 years (MUFG issue) with EPS up ~68%.
- **Margin of safety: thin.** 16.5x TTM earnings, 1.88x book. Base case ₹1,148 in 3 years = **~8.9%/yr** price return + 1.4% dividend yield. Entry for ~12%/yr: **₹817 (est.)**, ~8% below today.
- **Earnings quality caveat:** the +59% YoY Q2 profit jump is mostly the ₹39,618 Cr MUFG equity replacing borrowings (lower interest cost, NIM 8.19% → 9.52%), not better credit. Impairment rose 41% YoY and credit-cost guidance went up to 230 bps.

---

## Information richness: Grade A

Listed for decades (as Shriram Transport Finance until the Dec 2022 merger with Shriram City Union), heavily covered. Caveat: price history in the local store starts Dec 2022, so the PE band covers only ~3.7 years and one benign credit cycle.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Share price (18 Dec 2026) | ₹889.00 | ₹889 | ₹889.00 | ✅ (NSE bhavcopy also ₹889.00) |
| Shares outstanding | 235.31 Cr | implied by mcap | n/a | equity capital ₹376 Cr ÷ ₹2 FV = 188 Cr + 47.11 Cr MUFG = 235.11 Cr ✅ |
| Market cap | ₹2,09,196 Cr | ₹2,09,196 Cr | ₹2.10T | ✅ `india_data.py marketcap`: 0.00% gap |
| TTM net profit | ₹12,687 Cr | 12,687 | ₹126.87B | ✅ 0.00% |
| TTM revenue | ₹51,877 Cr | 51,877 | ₹244.45B | ❌ definitional: stockanalysis appears to use net revenue; Screener (gross interest income) used |
| TTM EPS (current share count) | ₹53.92 | P/E 16.5 | EPS 33.35, PE 26.66 | ❌ stockanalysis EPS implies ~380 Cr shares — wrong share count; ignored |
| Book value / share | ₹474 | ₹474 | — | reconciles: (65,918 + 39,618 MUFG + 7,137 H1 PAT) ÷ 235.31 = ₹478.8 before H1 dividends |
| Dividend (TTM) | ₹12.50 (1.41%) | 1.21% yield | ₹12.50 | ~ (Screener on different window) |
| Q2 FY27 PAT | ₹3,683.81 Cr (+59.2% YoY) | 3,684 | — | ✅ Equitybulls, Cofacto/compoundingai |
| AUM (Sep 2026) | ₹3,29,022 Cr (+17.0% YoY) | — | — | single secondary source |
| Promoter holding | 20.30% (25.38% before MUFG issue) | ✅ | — | dilution, not selling |

**One-offs.** The Shriram Housing Finance (Truhome) stake-sale gain of ₹1,489 Cr post-tax (standalone; ₹1,657 Cr pre-tax) was booked in Q3 FY25 (Dec 2024). It is **not in the TTM window** (Dec 2025–Sep 2026), so underlying TTM PE = reported = **16.5x**. FY25 underlying EPS = (9,576 − 1,489) ÷ 188 = ₹43.02 **(est.: standalone gain subtracted from consolidated profit)**. Stage-1's 20.9x = market cap ₹2,09,196 Cr ÷ FY26 profit ₹10,024 Cr: it uses post-MUFG share count against pre-MUFG earnings, so it overstates the multiple.

**Other quality notes:** no exceptional items flagged in Q2 FY27; GST order ₹11.18 Cr and FY20 commercial-tax penalty ₹24.06 Cr are immaterial.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** borrows at ~8.4% (cost of liabilities) and lends at high yields to truck owners, small fleet operators, used-vehicle buyers, MSMEs, two-wheeler and gold-loan customers who banks underserve. NIM 9.52% (Q2 FY27). Used commercial vehicles are the historic core.
- **In 10 years:** very likely still India's largest used-vehicle and small-business lender; possibly closer to a bank-like franchise with MUFG as 20% partner.
- **Key variables:** credit cost through the cycle (monsoon, freight rates, fuel), funding cost, collection network productivity.
- **Why not 5 stars:** lending to sub-prime-ish borrowers is simple to describe but hard to judge from outside: losses show up years after the loans are written.

## Gate 2 — Is it a good business? (lender metrics) ★★★☆☆

| Metric | Shriram Finance | Standard | Pass? |
|---|---|---|---|
| ROE (FY23–FY26) | 17%, 16%, 16%, 16% (Screener); Q2 FY27 run-rate **13.2%** (calc; 13.19% reported by Geekchamp) | >15% good, >20% excellent | ⚠️ was ✅, now ❌ after MUFG equity |
| ROA | FY26 3.26% (calc); Q2 FY27 3.95% (Geekchamp) | >2% strong for NBFC | ✅ |
| NIM | 9.52% Q2 FY27 vs 8.19% Q2 FY26; mgmt medium-term 9%, long-term ~8% | — | ✅ (but guided to fall) |
| Gross Stage 3 | 4.65% (4.57% a year ago); GS3 assets +19.4% YoY vs AUM +17.0% | <3% comfortable | ❌ high and creeping up |
| Net Stage 3 / PCR | 2.31% / 51.48% (46.70% a year ago) | PCR >50% | ✅ improving |
| Credit cost | 2.03% Q2; H1 annualised ~2.26% (est.); FY27 guide raised to 2.30% from 2.00% | ~2% guide | ⚠️ rising; slippages +~50% YoY |
| CRAR | 33.24% (20.68% a year ago) | >15% regulatory | ✅ very strong |
| Leverage | Debt/equity 2.12x (3.88x pre-MUFG); FY26 borrowings ÷ equity 3.80x (calc) | — | ✅ now low |

Asset-quality metrics come from third-party summaries (Cofacto/compoundingai, Geekchamp, Sovrenn); the company presentation was not read.

**On the other hand:** GS3 near 4.5–5% is normal for used-CV lending, and Shriram has earned 12–20% ROE through every year since FY15 including COVID (low 11% in FY22). The ROE drop is capital-driven, not a business deterioration: the same business on ~3.8x leverage earned 16%.

## Gate 3 — Moat ★★★★☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | Partly | 50-yr name among truckers; yields far above bank rates | Stable |
| Switching costs | Moderate | Relationship lending, local collection agents, repeat customers | Stable |
| Network effects | No | — | — |
| Scale / cost | Yes | Largest used-CV lender, ₹3.29 lakh Cr AUM; cost-to-income ~23% (Sahi headline) | Widening: MUFG parentage should lower funding cost (incremental <8%) |
| Underwriting know-how | Yes | Valuing old trucks and informal incomes; decades of loss data | Stable |

**If a competitor got ₹10,000 Cr:** capital is not the bottleneck; the field network, collection culture and loss data are. Banks (HDFC, ICICI) and Chola/Mahindra Finance compete in new-vehicle segments, less in used CVs.
**On the other hand:** MSME (38% unsecured within the segment) and personal loans are less defensible than used CVs; growth there is where Stage 2/3 are rising.

## Gate 4 — Management ★★★★☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Profit CAGR 5-yr 32%, 3-yr 19% (Screener, merger-inflated); trimmed FY27 disbursement growth guidance to 15–17% from ~18% (Sovrenn) — honest, not over-promising |
| Capital allocation | Sold housing subsidiary at a gain (₹1,489 Cr); raised ₹39,618 Cr from MUFG at ₹840.93 (near market then; stock hit a record high on the news) — accretive to safety, dilutive to ROE |
| Shareholder alignment | Promoter group (Shriram Capital etc.) 20.30%; professional management; ~20% dividend payout |
| Governance | Minor RBI penalties (₹5.80 lakh Feb 2025 KYC; ₹2.70 lakh Jul 2025 digital lending). Auditor opinion **not read** |
| Succession | Professional-manager model; MUFG expected to nominate 2 directors (appointment not verified) |
| Runs without the CEO? | Yes |

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | History |
|---|---|---|
| PE, TTM (reported = underlying) | 16.5x (EPS ₹53.92) | 64th percentile of band (below) |
| PE on H1 FY27 annualised EPS ₹60.66 (est.) | 14.7x | — |
| Stage-1 PE | 20.9x | not comparable (see one-offs note) |
| P/B | 1.88x | FY-end: 1.08x FY23, 1.81x FY24, 2.18x FY25, 2.49x FY26 (calc, pre-MUFG book) |
| Dividend yield | 1.41% | — |

P/B is **not** comparable to its 2.2–2.5x history: the MUFG capital raised book per share while cutting ROE from ~16% to ~13%. Lower ROE deserves a lower P/B.

**PE band** (`india_data.py pe-band`, NSE prices Apr 2023–Dec 2026 ÷ Screener EPS; FY25 underlying ₹43.02 (est.)). Short history (starts Dec 2022), one credit cycle missing:
min 8.0x · p10 11.5x · p25 13.0x · **median 15.2x** · p75 17.8x · p90 20.0x · max 25.7x. Today 16.5x = 64th percentile.

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base TTM EPS ₹53.92, 235.31 Cr shares):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹889 |
|---|---|---|---|---|---|
| Bull | 20% | 18x | ₹93.17 | ₹1,677 | +88.7% |
| Base | 15% | 14x | ₹82.01 | ₹1,148 | **+29.1% (~8.9%/yr)** |
| Bear | 0% | 10x | ₹53.92 | ₹539 | **−39.3%** |

- **Ceiling check (bull):** 20%/yr takes revenue to ~₹89,643 Cr; on ~17% AUM growth and a falling NIM (guided 9% → 8%) this is aggressive but not TAM-capped (Indian retail/MSME credit is far larger).
- **Floor check (bear):** flat EPS for 3 years = a credit-cost spike similar to FY20–FY22, when profit was flat at ~₹2,500 Cr and ROE fell to 11%. 10x sits between the band's minimum (8.0x, FY23) and p10 (11.5x).
- **Base case logic:** 15% from TTM includes the already-visible H1 run-rate (₹60.66, est.); from that run-rate, it implies only ~10.6%/yr — consistent with 15–17% book growth and NIM normalising.
- **Entry for ~12%/yr to base:** ₹1,148 ÷ 1.12³ = **₹817 (est.)**.
- **Would you add if it halved?** At ~₹445 it would be ~0.94x book and ~8x earnings: below the band minimum, attractive unless credit losses are structural.

## Gate 6 — Discipline

Not scored. Stock is −22.9% from its 52-week high (₹1,153.70) and +2.2% over 1 year, after +29.5%/yr over 3 years. Not a FOMO moment; the risk is the opposite (anchoring on the old high).

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge >25% or rising | ⚠️ Grey: 47.76 Cr shares (all 20.30% promoter holding) "encumbered" as **transfer restrictions** under the MUFG shareholders' agreement (from 8 Apr 2026, 3-yr lock-in; lapses if MUFG <10%). No pledge/borrowing against shares found. Sep 2026 shareholding filing **not read** | ScanX, Investywise, MarketsMojo (secondary) |
| Auditor resigned / qualified | ⚪ Grey: not verified | — |
| Cash conversion (OCF/PAT) | N/A for lenders (5-yr CFO −₹1,14,518 Cr = loan-book growth) | Screener |
| Related-party / group lending | ⚪ Grey: annual report not read | — |
| SEBI / ED / SFIO action | ✅ None found; only small RBI fines (2025) and tax orders | web search (limited) |
| GSM list | ✅ Nifty 50 / F&O stock; list not checked directly | — |
| Dilution (>25% in 3 yrs w/o earnings) | ✅ Clear on substance: shares 187 Cr (FY23, equity capital ₹374 Cr ÷ ₹2) → 235.31 Cr = **+25.8%**, but EPS ₹32.11 (FY23) → ₹53.92 TTM (+68%) and TTM profit +111% vs FY23; issue to MUFG (not an insider) at ₹840.93 | Screener, Business Standard |
| ⚠️ Promoter holding down >10 pp in 3 yrs | ✅ Clear: −5.08 pp, all from MUFG dilution, no selling | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated | ⚪ Contingent liabilities not checked; Q2 standalone ₹3,677 Cr vs consolidated ₹3,684 Cr, gap 0.2% ✅ | Equitybulls |
| ⚠️ ASM / free float | ✅ Clear: avg turnover ₹943 Cr/day | `india_data.py quote` |

---

## Key risks

1. **Credit cycle:** GS3 rising faster than AUM, slippages +~50% YoY, credit cost guidance raised to 230 bps; monsoon/drought and fuel shocks hit truckers first.
2. **ROE reset:** ~13% ROE on the enlarged equity until leverage rebuilds; NIM guided down from 9.5% to ~8% long-term.
3. **Earnings optics:** the 59% profit jump is a one-time step from deleveraging; extrapolating it overstates growth.
4. **Unsecured MSME/personal-loan growth** where the moat is thinner.
5. **MUFG governance shift:** a foreign strategic partner with board seats; benefits (funding cost) and risks (strategy/control change) both unverified.

---

## Mirror test

> "I'm buying Shriram Finance at ₹889 because:
> 1. The business is lending to truckers and small businesses banks avoid, at a 9%+ margin; I understand it.
> 2. Its moat is underwriting know-how plus scale in used-vehicle finance, stable to widening with MUFG funding.
> 3. Management is professional and has delivered through cycles; minor regulatory fines only.
> 4. The current price is about **1.09x** the ₹817 (est.) entry for 12%/yr — at or slightly above fair value, no discount.
> 5. If I'm wrong, the bear case is −39%, but capital (CRAR 33%) means a cycle hurts earnings, not survival."

**Line 4 fails: no margin of safety. Grey, not a buy at ₹889.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Shriram Finance | ❓ Grey | ★★★★☆ | ★★★☆☆ | ★★★★☆ | ★★★★☆ | ★★★☆☆ | Strong, well-capitalised used-vehicle lender at a fair 16.5x; asset quality slipping and ROE diluted to ~13%. Revisit near ₹817 or if GS3 turns down. |

**Gaps to close before acting:** read the Q2 FY27 investor presentation (GS3/NS3/PCR/CRAR are third-party), the Sep 2026 shareholding pattern (pledge vs restriction), the FY26 annual report (auditor's opinion, related parties, contingent liabilities).

> "Price is what you pay; value is what you get." — Warren Buffett

---

## Sources

- Screener.in, SHRIRAMFIN consolidated: https://www.screener.in/company/SHRIRAMFIN/consolidated/ (fetched 20 Dec 2026)
- stockanalysis.com, NSE:SHRIRAMFIN overview (18 Dec 2026)
- Local NSE bhavcopy store: `tools/india_data.py quote / history / pe-band / marketcap SHRIRAMFIN`
- Equitybulls, Q2 FY27 consolidated results: https://www.equitybulls.com/news/377571/shriram-finance-limited-delivers-strong-q2-fy27-financial-performance-as-consoli
- Cofacto/compoundingai, Q2 FY27 analysis (AUM, GS3, NS3, PCR, CRAR): https://compoundingai.in/market-news/shriramfin-q2-fy27-results-analysis
- Sovrenn, Q2 FY27 concall (NIM, credit cost, guidance): https://www.sovrenn.com/knowledge/shriram-finance-q2-fy27-concall-15-17-full-year-disbursement-guidance-outlook
- Geekchamp, Q2 FY27 (ROA 3.95%, ROE 13.19%, PCR): https://geekchamp.com/shriram-finance-q2-fy27-profit-jumps-59-yoy-to-rs-3677-crore-on-stronger-interest-income-and-lower-funding-costs/
- Business Standard, Q3 FY25 one-time gain: https://www.business-standard.com/amp/markets/capital-market-news/shriram-finance-q3-pat-surges-96-yoy-to-rs-3-570-cr-on-one-time-gain-125012401026_1.html
- Business Standard, MUFG preferential issue: https://www.business-standard.com/companies/news/shriram-finance-mufg-invest-39618-crore-20-percent-stake-preferential-issue-125121900473_1.html ; completion: https://www.business-standard.com/companies/news/mufg-bank-acquires-20-percent-stake-shriram-finance-deal-126040801287_1.html
- ScanX, promoter transfer restrictions under MUFG agreement: https://scanx.trade/stock-market-news/government-policy-and-regulation/shriram-finance-promoter-entities-create-transfer-restrictions-on-47-76-crore-shares-under-mufg-bank-agreement/37969592
- RBI penalty press releases: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=59771 ; https://www.business-standard.com/finance/news/rbi-fines-hdfc-bank-shriram-finance-125071101319_1.html
