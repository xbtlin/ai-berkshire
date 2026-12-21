# LIC Housing Finance — Buffett Pre-Purchase Checklist

**Ticker:** NSE: LICHSGFIN · **Data cut-off:** price at close 21 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, filed 30 Oct 2026); latest annual = FY26 (year to 31 Mar 2026, audited 13 May 2026) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr) unless stated. P&L / balance-sheet history is **consolidated** (Screener); asset quality, NIM, impairment and quarterly PAT of ₹1,508.78 Cr are **standalone** (company release via secondary coverage). The two bases differ by <1% on PAT. FY = April–March. Track: **financial (housing finance company)**; FCF, gross margin and the OCF/PAT veto do not apply.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY — no veto fires; price caps the verdict (base case ~10.4%/yr incl. dividend)

- **Why it is cheap:** India's second-largest HFC, LIC-promoted, at **5.4x normalised TTM earnings and 0.69x book**, the 7th percentile of its own 10-year PE band.
- **Why it is not a PASS:** base-case price CAGR **8.6%/yr** (₹549.50 → ₹703.5 in 3 years) **+ 1.8% dividend yield = ~10.4%/yr**, inside the 8–12% Grey band. Price for ~12%/yr (price-only): **₹501 (est.)**.
- **The business is mediocre, not broken:** ROE ~14% (10-yr and 5-yr average), ROA ~1.75%, loan growth only ~5% as banks take prime salaried borrowers (prepayments ~12% vs a 9–10% norm), spread down to 1.75% from 1.98%. H1 FY27 profit is flattered by a ₹257 Cr ECL write-back.
- **Moat is narrowing**, management is a rotating LIC deputation (new MD & CEO from 29 Aug 2026).

---

## Information richness: Grade A

Listed since 1994, F&O stock, broker-covered, quarterly presentations and concall transcripts. Gaps this run: NSE archive filings timed out twice (FY26 results PDF and iXBRL); FY26 CRAR conflicts between sources; FY26 related-party note and contingent liabilities not read (FY25 Board's Report was read instead).

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in (consol.) | stockanalysis.com | Check |
|---|---|---|---|---|
| Share price (21 Dec 2026) | ₹549.50 (NSE bhavcopy, local store) | ₹550 | ₹549.50 | ✅ |
| Shares outstanding | 55.006 Cr | equity ₹110 Cr ÷ FV ₹2 = 55.0 Cr | 550.06 M | ✅ (PL report also 550.06 M) |
| Market cap | ₹30,226 Cr | ₹30,226 Cr | ₹302.26 B | ✅ 0.00% (`india_data.py marketcap`) |
| TTM net profit (Q3 FY26–Q2 FY27) | ₹5,897 Cr | 1,398+1,493+1,499+1,507 | ₹5,896 Cr | ✅ 0.02% |
| TTM EPS (reported) | ₹107.19 | ₹107.19 | ₹107.19 | ✅ |
| TTM EPS, normalised for ECL write-back | **₹101.28 (est.)** | H1 FY27 ₹256.8 Cr impairment gain replaced with a 10 bp/yr charge (₹161 Cr), 22% tax → PAT −₹326 Cr | — | used for valuation |
| TTM revenue | ₹28,577 Cr (gross interest income) | ✅ | ₹8,957 Cr | ⚠️ definition gap: stockanalysis reports net-of-interest revenue (28,577 − 19,697 interest = 8,880) |
| FY26 PAT | ₹5,604 Cr consol. / ₹5,595 Cr standalone | ✅ | — | Board's results coverage (scanx, whalesbook) |
| Book value / share | ₹798 (Screener); standalone net worth ₹43,768 Cr Sep 2026 → ~₹796 | ✅ | — | ✅ 0.3% |
| Dividend (FY26) | ₹10 / share; yield 1.82%; payout 10% | ✅ | ₹10, ex-date 21 Aug 2026 | ✅ |
| Promoter (LIC of India) | 45.24%, flat for 8 quarters | ✅ | — | Emkay / Upstox / PL agree |

**Stage-1 numbers vs verified:** avg ROE 14% ✅; profit CAGR 25% = 3-yr FY23–26 (24.7%) off a depressed FY23 base; 5-yr is 15.4%, TTM growth 7%. PE last FY 5.6x vs 5.4x now; market cap ₹31,348 Cr vs ₹30,226 Cr (price fell 3.6% on 21 Dec). OCF/NI −2.79 is irrelevant for a lender.

**Bonus/split check:** `india_data.py quote` lists no split/bonus in the last 5 years; face value ₹2 throughout Screener's series (equity ₹101 Cr FY15–FY21). Equity capital rose ₹101 → ₹110 Cr in FY22 (+8.9%); cause not verified in this session (not a bonus — no price adjustment in the store). PE band and CAGRs are on a consistent share basis.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** borrows (NCDs 45%, banks 38%, NHB 9%, deposits 3%; total ₹2.79 lakh Cr) at ~7.3% and lends ~97% retail home loans/LAP at ~9.0% (H1 FY27), 99% floating, ~85% salaried. Spread 1.75%, NIM 2.58%.
- **In 10 years:** almost certainly still a mortgage lender; Indian mortgage penetration is low.
- **Key variables:** cost of funds vs banks' repo-linked pricing, prepayment/balance-transfer leakage, the shift to LAP / self-employed / project loans (higher yield, higher risk), and recovery of legacy developer NPAs.
- **Why not 5 stars:** a thin-spread, ~6.5x leveraged spread business whose growth now depends on moving up the risk curve.

## Gate 2 — Is it a good business? (lender metrics) ★★★☆☆

| Metric | LIC HF | Standard | Pass? | Source |
|---|---|---|---|---|
| ROE | 14.4% FY26 (avg equity); 10-yr avg 14%, 5-yr 14%; trough 10–11% FY22–23 | >15% | ❌ just below | Screener, computed |
| ROA | 1.75% FY26 (avg total assets); guidance 1.75–1.80% | >1.5% HFC | ✅ | computed; compoundingai (guidance) |
| GNPA / NNPA (Stage 3) | 2.05% / 1.03% Sep 2026 (2.51% / 1.16% a year earlier) | <2% / <1% | ⚠️ just above | PL (company data), multibagg |
| Provision coverage (Stage 3) | 49% (53% a year earlier) | >50% | ⚠️ falling | PL, compoundingai |
| Stage 2 | 2.53% (−7 bp QoQ) | — | ok | PL |
| Credit cost | FY26 ECL charge ₹330 Cr (~10 bp); H1 FY27 **net write-back ₹257 Cr**; FY27 guidance 8–10 bp | <50 bp | ✅ | FY26 auditor's KAM (IIFL); multibagg |
| NIM / spread | 2.58% Q2 FY27 (2.62% a year ago); spread 1.75% vs 1.98% | stable | ⚠️ compressing | multibagg (Q2 PPT) |
| CRAR | 23.20% Mar 2025 (FY25 Board's Report, primary); Mar 2026 reported as 24.22% / 25.48% (secondary) vs PL table 22.1% — **conflict unresolved** | >15% | ✅ all sources clear 15% | Board's Report FY25; Quartr, scanx, PL |
| Leverage | Debt/equity 6.51x (7.27x a year ago); equity/assets 12.7% | — | ok | compoundingai, computed |

**Track record:** PAT 5-yr CAGR 15.4% (FY21–26), 10-yr 13%; book value 5-yr CAGR 15.0%; revenue 5-yr CAGR only 7.7%. Profit growth came from lower credit costs after the FY22–23 clean-up, not from loan growth.

**On the other hand:** loan book grew only ~5% YoY to ~₹3.22 lakh Cr (standalone net; ₹3.26 lakh Cr gross per the release) against 8–10% AUM guidance; ₹1,360 Cr of NPAs sit with two Subhash Chandra-linked accounts; non-housing-corporate Stage 3 remains elevated. PL (2 Nov 2026) forecasts FY28E EPS **down** 4.5% to ₹101.2 as write-backs fade and NIM eases to 2.5%.

## Gate 3 — Moat ★★☆☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / parentage | Yes | LIC name and AAA-type funding access (rating not re-verified); LIC itself held ₹7,550 Cr of the company's NCDs at Mar 2025 | Stable |
| Cost / scale | Partly | ~₹3.2 lakh Cr book; opex lean | **Narrowing**: banks with cheaper deposits win prime salaried borrowers; spread −23 bp YoY |
| Switching costs | No | Prepayments ~12% vs 9–10% norm; balance-transfer outflows ~₹500 Cr/month (PL concall notes) | Narrowing |
| Network effects / tech | No | — | — |

Would ₹10,000 Cr let a competitor replicate it? Banks already compete head-on with a lower cost of funds; the response (LAP, self-employed, small-ticket project loans) trades margin for credit risk. Verdict: moat being eroded → ★2.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Leadership | MD & CEO is an LIC deputee: Y. V. Gowd to Jul 2023, T. Adhikari Aug 2023–28 Aug 2026 (superannuation), **Sandeep Kumar from 29 Aug 2026** (ex-COO from May 2026). Three-year tenures limit long-term ownership. |
| Promise vs delivery | FY27 guidance: AUM +8–10% (tracking ~5%), NIM 2.5–2.6% (2.58% ✅), GNPA ~1.9% (2.05%, close), credit cost 8–10 bp (beating, via write-backs). |
| Capital allocation | Dividend payout cut from ~16–20% (FY15–23) to 10% (FY24–26) while loan growth is 5% → capital piles up (CRAR 23–25%, ROE stuck ~14%). No buybacks. |
| Governance | Joint auditors Shah Gupta & Co. and Batliboi & Purohit (new for FY26); FY26 opinion **unmodified**; FY25 also unmodified (per "other matter" paragraph). FY25 related-party transactions are LIC funding the company (NCDs, interest ₹867 Cr), board-certified at arm's length; no loans to the promoter group seen. |
| Key-person risk | Low: institution-run, LIC-backed. |

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | History | Note |
|---|---|---|---|
| PE (TTM, normalised) | 5.4x (₹549.50 ÷ ₹101.28) | 7th percentile on the band's own last-FY basis (FY26 EPS ₹101.87 → 5.4x) | reported TTM 5.1x (₹107.19) |
| 10-yr PE band | min 4.0x · p10 5.5x · p25 6.5x · median 8.6x · max 20.3x | FY25 window 4.7–6.5x (median 5.7x); FY24 5.7–9.4x (median 7.3x) | pre-2019 multiples (12–20x) belong to a higher-growth era |
| P/B | 0.69x (BV ₹798) | — | ROE 14% vs ~12–13% cost of equity (est.) |
| Dividend yield | 1.82% | — | payout 10% |

**Three scenarios (3 years, `financial_rigor.py three-scenario`, normalised EPS ₹101.28):**

| Scenario | EPS growth/yr | Exit PE | EPS FY+3 | Target price | Price CAGR | Anchor |
|---|---|---|---|---|---|---|
| Bull | 9% | 7.5x | ₹131.16 | ₹983.7 | +21.4% | loan growth back to guidance 8–10%; FY24 median PE 7.3x |
| **Base** | 5% | 6.0x | ₹117.24 | **₹703.5** | **+8.6%** | ~5–6% loan growth, stable credit cost; 6.0x sits inside the FY25 window and below p10 of the 10-yr band |
| Bear | −3% | 4.5x | ₹92.44 | ₹416.0 | −8.9% | credit cost normalises up, NIM 2.4–2.5%; 4.5x = FY20 (COVID) and FY25 lows; 0.52x book |

**Defending the 6.0x base exit:** at 6.0x and 90% retention, projected book is ~₹1,100 (est.), so ₹703.5 implies **0.64x P/B — lower than today's 0.69x**. The base case therefore assumes no P/B re-rating, only a modest PE uplift from today's write-back-depressed normalised figure.

**On the other hand:**
- At a **flat 5.4x**, base becomes ₹636 → **5.0%/yr + 1.8% = 6.8% (FAIL band)**.
- On **PL's EPS path** (FY29E ₹107.9): 6.0x → 5.6%/yr; flat 5.4x → 2.1%/yr. The base-case EPS (₹117) sits above that single broker forecast.
- Worst case at today's price: −24% (bear), with book value per share still rising.

**Base-case return = 8.6%/yr price + 1.8% dividend = ~10.4%/yr → GREY ceiling.** Price for ~12%/yr (price-only): **₹501 (est.)**; including the dividend yield, ~₹526 (est.).

## Gate 6 — Discipline

- No FOMO: stock is −12% from its 52-week high; 10-yr price CAGR +0.1%, 5-yr +9.9%.
- Five-year suspension test: acceptable (a book-value compounder at ~14% ROE), but the 10-year chart shows how long "cheap" can stay cheap.
- 200-word thesis is writable; it is a value-trap-or-not call, not a quality call.

---

## India red flags (step 5)

| Check | Input | Result |
|---|---|---|
| Promoter pledge / encumbrance | LIC of India 45.24%; pledge shown as "-" / nil by PL (Nov 2026), MarketsMojo, Equitymaster (secondary sources; SHP filing not read) | ✅ no veto (secondary-sourced) |
| Auditor | FY26 unmodified (Shah Gupta & Co., Batliboi & Purohit, signed 13 May 2026); FY25 unmodified per other-matter para; FY24 and consolidated opinion **not read** | ✅ / Grey for FY24 |
| Cash conversion | n/a for lenders (OCF negative every year; loan growth funded by borrowings) | n/a |
| Related parties | FY25: LIC holds ₹7,550 Cr NCDs, ₹867 Cr interest paid, dividend ₹224 Cr; no loans/guarantees to promoter group. FY26 note **not read** | ✅ FY25 / Grey FY26 |
| Regulatory / enforcement | No open SEBI/ED/SFIO/CBI action found; not specifically searched | Grey: not verified |
| GSM / ASM | Stock is in F&O; not checked against the live list | Grey (F&O status makes it unlikely) |
| Dilution | Equity ₹101 → ₹110 Cr (+8.9%) in FY22, flat since; <25% in 3 years | ✅ |
| ⚠️ Promoter holding change | 45.24% flat 8 quarters | ✅ |
| ⚠️ Contingent liabilities | Not read; CARO lists disputed tax dues (e.g. ₹5.05 Cr AY 2018-19) — small vs ₹43,768 Cr net worth | Grey: not verified |
| CARO notes | Borrower frauds ₹9.75 Cr in FY26; 90+ dpd loans ₹3,774 Cr; no default to lenders | noted |

**Veto: none.**

---

## Key risks

1. **Growth stall:** banks' cheaper funding keeps eroding the prime salaried book; 5% loan growth with 14% ROE means book value compounds but EPS doesn't.
2. **Risk-curve drift:** LAP targeted at 20% of FY27 business, self-employed and small-ticket project loans in tier 2–4 cities raise future credit cost.
3. **Write-back normalisation:** H1 FY27 ECL gains (₹257 Cr) will not repeat; PL sees FY28E EPS −4.5%.
4. **Legacy developer NPAs:** ₹1,360 Cr Subhash Chandra-linked exposure; resolution via ARC sales pending.
5. **Rate cycle:** repo hike lifts cost of funds ~10 bp (management); 99% floating book helps, but passing it on accelerates balance transfers.

## Mirror test

> "I buy LIC Housing Finance at ₹549.50 because:
> 1. It is a plain mortgage lender funded by NCDs and banks — understood;
> 2. Its moat is LIC parentage and scale, **narrowing** as banks take prime borrowers;
> 3. Management is a competent but rotating LIC deputation;
> 4. Price is 5.4x normalised earnings and 0.69x book, but the base case gives only ~10.4%/yr incl. dividend;
> 5. If wrong, downside is ~−24% (bear) with book value still rising."

**Result: incomplete pass.** Sentences 2 and 4 do not support a buy at this price; they support a watch at ≤ ₹501.

---

## Scorecard

| Gate | Stars | Pass? |
|---|---|---|
| 1 Competence | ★★★★☆ | ✅ |
| 2 Business (lender metrics) | ★★★☆☆ | ⚠️ ROE 14%, GNPA 2.05%, PCR 49% each just miss |
| 3 Moat | ★★☆☆☆ | ❌ narrowing |
| 4 Management | ★★★☆☆ | ⚠️ |
| 5 Margin of safety | ★★★☆☆ | ⚠️ 10.4%/yr base → Grey band |
| 6 Discipline | — | ✅ |

**Final: ❓ GREY.** Cheap on every multiple, but the cheapness reflects ~5% growth, a narrowing moat and a profit line flattered by write-backs. Buffett: "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." Revisit below ~₹501, or if loan growth returns to 8–10% without the spread falling further.

---

## Data issues

- NSE archive (FY26 results PDF, iXBRL integrated filing) timed out twice; FY26 audit opinion taken from IIFL's reproduction of the auditor's report.
- FY26 CRAR conflict: 24.22% (Quartr, Whalesbook) vs 25.48% (scanx, Quartr Q1 FY27) vs 22.1% (PL table). FY25's 23.20% is primary.
- Small conflicts: NNPA 1.03% (PL) vs 1.06% (compoundingai); loan book ₹3,26,173 Cr (gross, release) vs ₹3,21,965 Cr / ₹3,219.6 bn (net of ECL).
- Revenue definition gap Screener vs stockanalysis (gross vs net interest).
- FY26 related-party note, contingent liabilities, FY24 audit opinion, SEBI/ED actions and live GSM/ASM list not checked.
- Pledge status from secondary sources only.

## Sources (fetched 21 Dec 2026)

- Screener.in consolidated: https://www.screener.in/company/LICHSGFIN/consolidated/
- stockanalysis.com: https://stockanalysis.com/quote/nse/LICHSGFIN/
- Local NSE bhavcopy store: `python3 tools/india_data.py quote / pe-band / marketcap LICHSGFIN`
- Q2 FY27 coverage: https://www.multibagg.ai/market-pulse/articles/lichfl-q2-profit-impairment-gain-ppt-cmvvqak7w00qu2klzprhnna44 · https://compoundingai.in/market-news/lichsgfin-q2-fy27-results-analysis
- Prabhudas Lilladher Q2 FY27 result update (2 Nov 2026): https://investmentguruindia.com/editorial/uploads/news-pdf/0fbb845c_LICHF-2-11-26-PL.pdf
- FY26 auditor's report (IIFL): https://www.indiainfoline.com/company/lic-housing-finance-ltd/reports/auditors-report
- FY25 Board's Report (company): https://online.lichousing.com/e-Annual-Report/pdf/Board’s-Report.pdf
- CEO change: https://www.sahi.com/news/lic-housing-appoints-sandeep-kumar-as-managing-director-and-ceo-starting-august-29-2026-1648-PE1_COR
- CRAR (FY26, secondary): https://scanx.trade/stock-market-news/companies/lic-housing-finance-fy26-results-net-profit-up-3-yoy-to-5-595-crore/47372338 · https://quartr.com/events/lic-housing-finance-lichsgfin-q4-25-26_FLH0iDtK
- Shareholding: https://www.emkayglobal.com/company-info/shareholding/lic-housing-finance-ltd
