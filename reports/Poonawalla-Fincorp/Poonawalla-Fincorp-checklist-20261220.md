# Poonawalla Fincorp — Buffett Pre-Purchase Checklist

**Ticker:** NSE: POONAWALLA · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, filed 9 Oct 2026; Q3 FY27 not due until mid-Feb 2027) · **Report date:** 20 Dec 2026 (batch date; written 21 Dec)
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March. Track: **financial (NBFC, Cyrus Poonawalla group)**. FCF, gross margin and the OCF/PAT veto do not apply.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY — no veto; price caps it (base case ~9.0%/yr), and the business and moat gates are weak

- **Why not PASS:** the base case is **~9.0%/yr price CAGR + 0% dividend yield = ~9.0%/yr** (₹542 → ₹703 in 3 years), inside the 8–12% band, so GREY at best. The stock trades at **~47x TTM earnings and ~3.05x post-QIP book (est.)** for a lender whose ROE was **~6% in FY26** and is **~10% on the Q2 FY27 run-rate (est.)**.
- **Why not FAIL:** no veto fires; the turnaround is real in the data (ROA 0.69% → 2.18% YoY, GNPA 1.59% → 1.20%, AAA ratings), and the base case uses management's own AUM guidance with a haircut.
- **Price for ~12%/yr to the base case:** **₹500 (est.)**, ~8% below today's ₹542.
- **Key unknowns:** primary shareholding filing (pledge/NDU), FY26 auditor's report text, related parties, contingent liabilities — all Grey.

---

## Information richness: Grade B

Listed for years as Magma Fincorp; control passed to Rising Sun Holdings (Poonawalla group) in 2021 and the business has been rebuilt twice since (2021 clean-up; 2024 CEO change and Q2 FY25 loss). Pre-2021 history describes a different business, so 10-year averages mean little. Asset-quality and guidance figures come from the company's highlights page plus third-party concall summaries, not the transcript itself.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis.com | Check |
|---|---|---|---|---|
| Share price | ₹542.20 (NSE close 18 Dec 2026) | ₹537 (21 Dec intraday) | ₹537.15 (21 Dec intraday) | ✅ ~1% (different days) |
| Shares outstanding | 94.32 Cr (943,189,725 after 4 Dec 2026 QIP) | implied 94.3 Cr (₹50,630 Cr ÷ ₹537) | 943.19M | ✅ reconciled; Yahoo stage-1 count also matches |
| Market cap | **₹51,140 Cr** (`india_data.py marketcap`) | ₹50,630 Cr | ₹50,663 Cr | ✅ 0.94% |
| TTM PAT (Q3 FY26–Q2 FY27) | **₹1,088 Cr** (150 + 255 + 308 + 375) | ₹1,088 Cr | ₹1,088 Cr | ✅ |
| TTM EPS | ₹12.73 reported (weighted, pre-QIP shares); ₹11.54 on today's shares | 12.73 | 12.90 | ⚠️ 1.3%, share-count timing |
| Q2 FY27 PAT run-rate EPS | **₹15.90 (est.)** = ₹375 Cr × 4 ÷ 94.32 Cr | — | FY27E consensus EPS ₹17.58 (10 analysts) | used as base |
| Revenue TTM | ₹8,889 Cr (gross income) | ✅ | ₹4,068 Cr | ❌ 54% gap: stockanalysis is net of interest (definitional); PAT and mcap agree |
| Net worth | ₹13,754 Cr (Sep 2026); **₹16,754 Cr post-QIP (est.)**; BVPS **₹177.63 (est.)** | BV ₹156 (pre-QIP) | — | computed |
| AUM (30 Sep 2026) | **₹74,008 Cr**, +55.1% YoY, +10.4% QoQ | — | — | company highlights page; Free Press Journal |
| Dividend | none for FY25 and FY26 (yield 0%) | 0.00% | n/a | ✅ |
| Promoter holding | 59.01% (Sep 2026); 55.09% shown for Dec 2026 after QIP | ✅ | — | Arthneeti, Tickertape agree on 59.01% |

---

## Gate 1 — Circle of competence ★★★☆☆

- **How it makes money:** borrows at ~7.8% (cost of borrowing, Q2 FY27) on an AAA rating and lends at a ~14% portfolio yield across personal loans, business loans, LAP, pre-owned car loans, gold loans and newer digital products. Secured:unsecured on-book mix is **52:48**.
- **In 10 years:** almost certainly still a diversified retail lender. The question is which products and at what loss rates.
- **Key variables:** credit cost on the unsecured half of the book (now 2.19%), funding cost as group/AAA support, and execution of ~400 new branches in FY27 plus new products (28% of disbursements).
- **Why 3 stars:** lending is simple; this lender is not stable. Since 2021 it has been through a change of control, a business clean-up, a CEO change in 2024, a ₹471 Cr quarterly loss (Q2 FY25) and now 55% AUM growth with a new product set. The book that matters is less than two years old.

## Gate 2 — Is it a good business? (lender metrics) ★★☆☆☆

| Metric | Poonawalla Fincorp | Standard | Pass? | Source |
|---|---|---|---|---|
| ROE | **5.9%** FY26 (avg equity, computed); 6% FY26, −1% FY25, 14% FY24 (incl. ~₹829 Cr one-off other income in Sep 2023 quarter), 7% FY23 (Screener); 3-yr avg 6% | >15% | ❌ | Screener, `calc` |
| ROE run-rate | **~9.8% (est.)**: Q2 PAT × 4 ÷ avg of Sep-26 and post-QIP net worth | >15% | ❌ | `calc` |
| ROA | **2.18%** Q2 FY27 (1.98% Q1, 1.81% Q4 FY26; +149 bp YoY) | >2% for a retail NBFC | ✅ (recent) | company highlights; Multibagg |
| GNPA / NNPA | **1.20% / 0.61%** (Sep 2026), from 1.37% / 0.70% in Q1; GNPA −39 bp YoY | <2% / <1% | ✅ | company highlights; Multibagg |
| Provision coverage (implied) | **~49% (est.)** from GNPA/NNPA | >50% | ⚠️ borderline | `calc` |
| Credit cost | **2.19%** of avg AUM (2.40% Q1); guided to stabilise ~2% | <1.5% for a mixed book | ⚠️ high | Multibagg; compoundingai summary |
| NIM (incl. fees) | 9.26% (9.10% Q1) | stable/rising | ✅ | Multibagg |
| CRAR / Tier 1 | **18.68% / 17.15%** (Sep 2026, before the ₹3,000 Cr Dec QIP) | >15% | ✅ | Multibagg; company PR via search |
| Leverage | 5.4x assets/equity (Sep 2026); lower after QIP | — | — | `calc` |

**Track record:** PAT FY21 −₹559 Cr, FY22 ₹375 Cr, FY23 ₹685 Cr, FY24 ₹1,683 Cr (includes a large one-off gain), FY25 −₹98 Cr, FY26 ₹542 Cr, TTM ₹1,088 Cr. Screener's 3-yr profit CAGR is 5%. Operating cash flow is negative every year since FY22 (normal for a growing lender; funded by ₹48,436 Cr → ₹59,309 Cr of borrowings).

**On the other hand:** the trend is sharply up. PAT has risen six quarters in a row (₹19 Cr in Q3 FY25 → ₹375 Cr in Q2 FY27), and ROA is now at a level that, at ~5x leverage, supports a mid-teens ROE. The 2 stars reflect what has been proven, not what is guided.

## Gate 3 — Moat ★★☆☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | Weak | Personal and business loans are rate-shopped; ~14% yield is mid-market | Stable |
| Switching costs | No | Retail borrowers refinance freely | — |
| Network effects | No | — | — |
| Cost of funds / parentage | **Yes** | AAA (CRISIL & CARE), Poonawalla group backing, promoter capital (₹1,500 Cr in 2025, ₹500 Cr pending) | Stable |
| Technology / cost | Claimed | 143 AI projects; voicebots said to cut outreach cost >60% (management claim, not verified) | Unproven |

**If a competitor got ₹10,000 Cr:** it could build this book. Bajaj Finance, banks and fintechs already lend in the same segments. The AAA funding is an edge over smaller NBFCs, not over banks.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Delivering since the 2024 reset: ROA, GNPA and PAT have improved every quarter for six quarters. New guidance: AUM CAGR **35–40%** FY27–FY29, credit cost ~2%, an ROA commitment "by June 2028" (third-party call summary; target number not found) |
| Capital allocation | ⚠️ **Heavy equity raising:** ₹1,500 Cr promoter preferential (2025, at ₹452.51, ~9% above the pre-announcement close); ₹2,500 Cr QIP (Apr 2026); ₹3,000 Cr QIP (allotted 4 Dec 2026 at ₹480, 4.8% below floor); ₹500 Cr promoter preferential approved 1 Dec 2026 at ₹506.18 (~at market, pending). ~₹7,000 Cr raised in ~18 months. No dividend for FY25–FY26 |
| Shareholder alignment | Promoter (Rising Sun Holdings) keeps putting in capital at or above market: a positive signal |
| Governance record | 2021: SEBI interim order barred the then-MD (Abhay Bhutada) and others for insider trading around the 2021 change of control; he resigned; SEBI revoked the order against him in 2022 and settled with other entities in 2023 (not open). Aug 2024: RBI ₹10 lakh penalty for charging interest from before disbursal (fair-practices breach). Dec 2024: CTO resigned alleging harassment by the HR head (no company response found). Cause of the Q2 FY25 ₹471 Cr loss: **not verified** in this run |
| Auditor | FY26 audited results carry a declared **unmodified opinion** (NSE filing declaration; full report not read). Joint auditors Kirtane & Pandit (term ending at 2026 AGM, replaced by B. K. Khare & Co.) and M S K A & Associates; FY25 report unmodified, KAMs on ECL and IT controls. Rotation at term end is not a mid-term resignation |
| Runs without the CEO? | Not yet proven; the current strategy is the CEO's (in post since 2024) |

**Why 3 stars:** the operating record since 2024 is good, the promoter funds growth at market prices, and no open enforcement action was found. **Why not 4:** a governance history that includes a regulator's action against a former MD, a fair-practices penalty, and a growth plan that depends on repeated dilution.

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value | History |
|---|---|---|
| PE, TTM (mcap ÷ TTM PAT) | **47.0x** (Screener 46.5x) | PE band not meaningful: FY24 EPS includes a one-off gain, FY25 is a loss, only 923 sessions of history |
| PE, Q2 FY27 run-rate | 34.1x (est.) | — |
| Forward PE (FY27E consensus ₹17.58) | ~31x; stockanalysis 24.5x on a later year | — |
| P/B (post-QIP BVPS ₹177.63, est.) | **3.05x** | FY-end P/B FY22–FY26: 3.43x, 3.28x, 4.39x, 3.32x, 2.88x (local NSE closes ÷ Screener book; est.) → low end of its own range |
| Dividend yield | 0% | — |
| Analyst targets | avg ₹537, median ₹565, range ₹395–625 (10 analysts, Nov 2026) | — |

**Three scenarios (3 years, `financial_rigor.py three-scenario`, start EPS ₹15.90 run-rate, est.).** EPS is built as AUM × ROA ÷ shares, with new equity raised to hold ~16.5% equity/AUM:

| Scenario | AUM CAGR | Year-3 ROA | Shares (Cr) | EPS CAGR | Exit PE | Target EPS | Target price | Price CAGR |
|---|---|---|---|---|---|---|---|---|
| Bull | 38% | 2.8% | ~102.7 (raise at ₹700) | 42% | 24x | ₹45.75 | **₹1,098** | +26.5%/yr |
| Base | 30% | 2.4% | ~98.2 (pref + ₹1,748 Cr raise at ₹600) | 30% | 20x | ₹35.14 | **₹703** | **+9.0%/yr** |
| Bear | 20% | 1.5% | ~95.3 (pref only) | 5% | 14x | ₹18.45 | **₹258** | −21.9%/yr |

- **Base-case return = 9.0%/yr price + 0% dividend yield = ~9.0%/yr → GREY band.**
- **Base anchors:** AUM 30% vs guidance 35–40% (haircut for a lender that has never compounded at this size); ROA 2.4% vs 2.18% today; exit 20x = ~2.57x year-3 book at a ~12.9% ROE (est.). Peer checklists in this batch used 22–28x only for ~19–20% ROE lenders.
- **Sensitivity:** 30% EPS growth at a 22x exit gives ₹773 (~12.6%/yr); 25% growth at 22x gives ₹683 (~8.0%/yr). Holding today's 3.05x P/B on year-3 book of ~₹253 gives ~₹773 (est.). The verdict sits close to both the 8% and 12% lines; the exit multiple decides.
- **Ceiling check (bull):** 38% AUM CAGR takes AUM to ~₹1.94 lakh Cr, still small against India's retail credit market; the constraint is credit quality and capital, not TAM. Bull needs ~₹5,166 Cr of fresh equity (est.).
- **Floor check (bear):** absolute story = an unsecured-credit cycle pushes credit cost up and ROA to 1.5% (between the FY25 loss and today), AUM growth slows to 20%, and the market pays 14x (~1.35x book), which is near the 12.6x low of its short PE history.
- **Price for ~12%/yr:** ₹703 ÷ 1.12³ = **₹500 (est.)**. For ~8%/yr: ₹558 (est.); today's ₹542 is just inside.
- **Would you add if it halved?** At ~₹271 (~1.5x book) only if credit cost had not broken out; a halving here would most likely come with exactly that.

## Gate 6 — Discipline

Not scored. The stock is at a 52-week high (₹542 vs ₹545 high), +22% in a year and +47% in FY27 to date, and just priced a QIP. Buying now means buying the story at its most popular point: the opposite of Buffett's "be greedy when others are fearful."

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% or rising | ⚪ **Grey: not verified** from the primary filing. Three aggregators (Arthneeti, MarketsMojo, Tickertape) show **no pledged promoter shares**; non-disposal undertakings not checked | aggregators, Sep 2026 |
| Auditor resigned / qualified opinion | ✅ No: FY26 unmodified (filing declaration), FY25 unmodified (report read via IIFL); rotation at term end | NSE filing 5 May 2026; IIFL |
| Cash conversion (OCF/PAT) | N/A for lenders (brief rule) | — |
| Material related-party / group lending | ⚪ Grey: annual report not read | — |
| SEBI / ED / SFIO / CBI action | ✅ None open found: 2021 insider-trading case revoked/settled by 2023 | Business Standard, SEBI settlement order |
| GSM list | ⚪ Not checked directly; ₹51,140 Cr cap, ₹95 Cr daily turnover makes it unlikely | `india_data.py quote` |
| Dilution | ⚠️ **Not fired, close:** shares 77.0 Cr (FY24) → 94.32 Cr (+22.5%); **+23.8%** after the pending preferential. Promoter preferentials priced at/above market (₹452.51 vs ~₹416; ₹506.18 vs ₹503.90). Earnings did grow (TTM PAT ₹1,088 Cr vs FY23 ₹685 Cr), but per-share growth lags | Screener equity capital; local NSE closes; `calc` |
| ⚠️ Promoter holding down >10 pp in 3 yrs | ✅ No: 62.13% (Mar 2024) → 59.01% (Sep 2026) → 55.09% after Dec QIP: dilution, not selling | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: not checked | — |
| ⚠️ ASM / free float | ✅ Clear: ~41–45% float, high liquidity | Screener, local store |

---

## Key risks

1. **Unsecured credit cycle:** 48% of the on-book loans are unsecured and credit cost is already 2.19%; a sector downturn hits a two-year-old book with no through-cycle record.
2. **Growth-driven dilution:** 35–40% AUM growth at ~16–18% capital needs repeated equity; per-share growth will trail AUM growth.
3. **Execution:** ~400 branches and several new products in a single year; new-branch breakeven (13 months for gold) is a plan, not a result.
4. **Valuation:** 47x TTM / 3x book for a ~10% ROE today; any slip in the ROA path compresses the multiple and earnings at once.
5. **Governance history:** past regulator actions and senior exits; the primary pledge, related-party and contingent-liability checks are still open.

---

## Mirror test

> "I'm buying Poonawalla Fincorp at ₹542 because:
> 1. The business is borrowing on an AAA rating and lending to retail and small-business borrowers at ~14%; I understand it.
> 2. Its moat is group-backed cheap funding; real but narrow, and stable rather than widening.
> 3. Management has delivered six quarters of improvement since 2024, but relies on constant equity raises and the company has a mixed governance history.
> 4. The price is ~108% of a 12%-return entry (₹500 est.); there is no margin of safety.
> 5. If I'm wrong, the bear case is ~−52%, because a 3x-book multiple on an unproven unsecured book has a long way to fall."

**Line 4 fails. Not passed.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Poonawalla Fincorp | ❓ Grey | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | ★★★☆☆ | ★★☆☆☆ | A turnaround that is working, priced as if it has already worked: ~9%/yr base case at 3x book. |

**Gaps to close before acting:** Sep 2026 shareholding pattern from NSE (pledge, NDU); FY26 annual report (full auditor's report, related parties, contingent liabilities); cause and recoveries of the Q2 FY25 loss; post-QIP CRAR; the numeric ROA target for June 2028; segment-level credit cost for the unsecured book.

> "Rule No. 1: Never lose money. Rule No. 2: Never forget rule No. 1." — Warren Buffett

---

## Sources

- Local NSE bhavcopy store: `python3 tools/india_data.py quote / history / pe-band / marketcap POONAWALLA` (data to 18 Dec 2026); issue-date closes via `tools/india_prices.py`
- Screener.in consolidated: https://www.screener.in/company/POONAWALLA/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com quote and forecast: https://stockanalysis.com/quote/nse/POONAWALLA/ · https://stockanalysis.com/quote/nse/POONAWALLA/forecast/ (21 Dec 2026)
- Company Q2 FY27 highlights: https://poonawallafincorp.com/investor-financials
- Multibagg, Q2 FY27 results: https://www.multibagg.ai/market-pulse/articles/poonawalla-fincorp-q2-fy27-results-cmv0xljy2000439qp8otyhxaq
- Free Press Journal, Q2 FY27: https://www.freepressjournal.in/business/poonawalla-fincorp-reports-q2-fy27-profit-of-375-crore-aum-reaches-74008-crore
- Q2 FY27 call summaries: https://compoundingai.in/market-news/poonawalla-q2-fy27-earnings-call · https://www.sovrenn.com/knowledge/poonawalla-fincorp-concall-q2-fy27-results-rs-74-000-cr-e-m-28-new-product-mix-growth-outlook
- Capital raises: https://www.multibagg.ai/market-pulse/articles/poonawalla-fincorp-qip-discount-announcement-cmx9be99h00382kqa1lt62zg3 · https://www.arthneeti.com/announcements/poonawalla-fincorp-ltd-announcement-under-regulation-30-lodr-preferential-issue-01-dec-2026 · https://www.goodreturns.in/news/poonawalla-fincorp-share-jumps-12-board-approves-rs1500cr-promoter-infusion-by-rising-sun-holdings-t-1457451.html · https://businesstoday.in/markets/stocks/story/poonawalla-fincorp-qip-floor-price-set-at-rs-39026-per-share-key-details-524978-2026-04-10
- SEBI 2021 case: https://www.business-standard.com/amp/article/markets/sebi-bars-ceo-of-poonawalla-finance-seven-others-for-insider-trading-121091501368_1.html · https://www.business-standard.com/article/markets/sebi-revokes-order-against-poonawalla-finance-md-122060301064_1.html · https://www.sebi.gov.in/enforcement/orders/mar-2023/settlement-order-in-the-matter-of-investigation-in-the-insider-trading-activities-of-certain-entities-in-the-matter-of-poonawalla-fincorp-ltd_69412.html
- RBI penalty (Aug 2024): https://zeebiz.com/companies/news-rbi-imposes-penalties-on-three-companies-bank-of-maharasthra-poonawalla-fincorp-hinduja-leyland-finance-latest-news-309081
- CTO exit (Dec 2024): https://www.businesstoday.in/latest/corporate/story/poonawalla-fincorp-cto-dhiraj-saxena-resigns-over-alleged-harassment-by-firms-hr-head-456601-2024-12-08
- Auditor: https://www.indiainfoline.com/company/poonawalla-fincorp-ltd/reports/auditors-report (FY25) · https://nsearchives.nseindia.com/corporate/POONAWALLA_05052026170110_PFLoutcomeofBM05052026_1.pdf (FY26 outcome, via search) · https://www.tipranks.com/news/company-announcements/poonawalla-fincorp-clears-fy26-results-skips-dividend-and-plans-auditor-change
- Shareholding / pledge: https://www.arthneeti.com/stocks/poonawalla-fincorp-ltd/shareholding · https://www.tickertape.in/stocks/poonawalla-fincorp-MAGM (via search)
