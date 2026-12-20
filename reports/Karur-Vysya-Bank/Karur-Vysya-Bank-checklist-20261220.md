# Karur Vysya Bank — Buffett Pre-Purchase Checklist

**Ticker:** NSE: KARURVYSYA · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026) · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr). FY = April–March. Track: financial (old private-sector bank, Karur, Tamil Nadu). Per-share figures are adjusted for the 1:5 bonus of 2025 (96.67 Cr shares now).
KVB has no material subsidiaries: Screener's "consolidated" page shows the same numbers as standalone.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY ZONE (no veto; a very good bank at a roughly fair price, flattered by recoveries)

- **No red flag fires.** GNPA 0.69%, NNPA 0.18%, PCR ~96%, CRAR 18.76% (Mar-26). ROA ~2.1%, ROE ~20%: top-decile for an Indian bank.
- **Reported TTM PE is 10.8x, but ~15% of TTM profit comes from recoveries of written-off loans** (~₹580 Cr pre-tax over four quarters, est.). Stripping them all gives underlying EPS ₹26.11 (est.) and **PE 12.7x**, at the median of the 2022–26 band (12.5x). P/B is 2.08x vs 1.7–2.0x at recent FY-ends.
- **Management's own FY27 guidance is below the current run-rate:** NIM 3.75–3.8% (later "4%+") vs 4.26% now; ROA 1.7–1.8% vs 2.1%.
- **Base case:** ~9.3%/yr price + ~0.8% dividend ≈ **10%/yr**, below the 12% hurdle. **Entry for 12%/yr ≈ ₹308 (est.)**, ~7% below ₹331.40.
- **Key dispute:** is a ~20% ROE the new normal for KVB, or a peak built on recoveries and a benign credit cycle? FY18–FY21 ROE was 3–6%.

---

## Information richness: Grade B+

Mid-size listed bank (₹32,035 Cr market cap), quarterly filings, broker coverage (Elara, JM). The bank's own transcripts (kvb.bank.in) returned HTTP 403; Q1/Q2 FY27 operating metrics come from third-party concall summaries (Sovrenn, Multibagg, EquityBulls/Elara). These summaries are partly inconsistent (NIM guidance 3.7–3.8% vs 4%+).

---

## Core data (two sources, cross-checked)

| Metric (₹ Cr unless stated) | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Price (18 Dec 2026) | ₹331.40 | price field blank | ₹331.40 | ✅ also NSE bhavcopy (local store) |
| Shares outstanding | 96.67 Cr | equity ₹193 Cr ÷ FV ₹2 = 96.5 Cr | 966.65M | ✅ |
| Market cap | ₹32,035 Cr | blank | ₹320.35B | ✅ price × shares, 0.00% gap (`india_data.py marketcap`) |
| TTM net profit (Q3 FY26–Q2 FY27) | ₹2,959 | 690+725+756+788 = 2,959 | 2,958 | ✅ 0.02% gap (`cross-validate`) |
| TTM EPS | ₹30.61 | quarters sum 30.61 | 30.59 | ✅ |
| FY26 net profit | ₹2,510 (+29.2%) EPS ₹25.97 | 2,510 | 2,510 | ✅ also Angel One / Trade Brains |
| Q2 FY27 net profit | ₹788 (+37% YoY) | 788 | — | ✅ DT Next, EquityBulls |
| Book value / share | ₹159.24 (Sep-26: equity 193 + reserves 15,200) | — | — | Screener balance sheet |
| Dividend (FY26) | ₹2.60 · yield 0.78% | — | 2.60 | ✅ |

Stage-1 (Yahoo) said PE 12.8x: that is price ÷ FY26 EPS, not TTM. Profit CAGR 31.4% matches FY23–26 (1,106 → 2,510), but starts from a depressed base.

**Recoveries from written-off accounts (the main earnings-quality item):**

| Quarter | Recovery (pre-tax) | Source |
|---|---|---|
| Q2 FY26 | ₹295 (₹157 principal + ₹139 interest, one account) | search summary of Q2 FY26 call |
| Q3 FY26 | ₹179 (9M FY26 total ₹601, above ~₹600 FY guidance) | Sovrenn Q3 FY26 summary (search) |
| Q4 FY26 | ₹216 (FY26 "₹679" in one source; quarters imply more: inconsistent) | search summary |
| Q1 FY27 | ₹103 | Multibagg Q1 FY27 |
| Q2 FY27 | ₹82 (labelled "Bad Debt/Provision recovery", wording unclear) | Sovrenn Q2 FY27 |

- **TTM total ≈ ₹580 Cr pre-tax → ~₹435 Cr post-tax at 25% (est.) = ~15% of TTM PAT.** Booked mainly in other income, partly in interest income (Q2 FY26 split).
- **Underlying TTM EPS (ex all recoveries) = ₹26.11 (est.) → PE 12.7x.** Conservative: some recovery flow recurs for an old bank with a large written-off pool, but it is clearly fading (216 → 103 → 82).
- Q2 FY27 NIM 4.26% reported; 4.34% including one-off interest recovery (Sovrenn). Floating provision of ~₹25 Cr built in Q2 (cumulative ~₹125 Cr) partly offsets.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** ₹1.28 lakh Cr deposits, ₹1.12 lakh Cr advances, 929 branches. ~86% of loans are RAM (retail, agri, MSME/commercial); corporate ~14%. Earns a ~4.2% NIM plus fees.
- **Gold-loan share:** jewel loans (retail + agri) ₹31,368 Cr (undated, Share.Market) ≈ **28% of Sep-26 advances (est.)**; Elara says ~29%. Retail-only jewel loans were ₹6,252 Cr at Jun-26 (+47% YoY).
- **Key variables:** gold prices (collateral value and margin calls), Tamil Nadu MSME/textile cycle (textiles 5.05% of book), deposit costs (5.45% in Q1 FY27, rising), recoveries fading.
- **Why not 5 stars:** a ~28–30% gold book ties earnings to a commodity price and RBI's evolving gold-loan rules.

## Gate 2 — Is it a good business? (lender metrics) ★★★★☆

| Metric (latest available) | KVB | Standard | Pass? |
|---|---|---|---|
| ROE (Screener, FY) | FY26 19% · FY25 18% · FY24 17% · FY23 14% · **FY18–21 3–6%** | >15% | ✅ recent; ❌ through-cycle |
| ROE TTM (PAT ÷ avg equity) | 20.1% | — | ✅ |
| ROA | 2.11% Q1 FY27; 1.93% FY26; guide 1.7–1.8% FY27 | ≥1% | ✅ strong |
| GNPA / NNPA | 0.69% / 0.18% (Sep-26) | <3% / <1% | ✅ |
| PCR | 96.2% (Q1 FY27); ~96.1% Q2 | >70% | ✅ |
| Credit cost / slippage | 42 bp / 44 bp (Q2 FY27, Elara) | <1% | ✅ cycle-low |
| NIM | 4.26% (Q1 & Q2 FY27); 3.86% a year earlier | >3.5% | ✅ but guided lower |
| CASA | 27.5% (Q2 FY27) | >35% strong | ❌ weak |
| CRAR | 18.76% (Mar-26); CET1 not found | >14% | ✅ (CET1 Grey) |
| Loan vs deposit growth | +18% vs +16% YoY | balanced | ⚠️ slight gap; LCR 129% |

Data shows a bank at its best-ever asset quality and profitability. **On the other hand:** CASA of 27.5% is low, deposit cost is rising, management guides NIM and ROA down, and part of the jump in ROA (1.73% → 2.11% YoY) is recoveries. The FY18–FY20 corporate-NPA cycle cut profit from ₹606 Cr (FY17) to ₹211 Cr (FY19).

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Local franchise / trust | Yes | 100+ yr Karur bank; dense Tamil Nadu network, trader/MSME relationships | Stable |
| Low-cost funding | Weak | CASA 27.5% | Flat |
| Gold-loan underwriting | Partial | ~29% jewel book, low losses | Contested (NBFCs, PSU banks, fintech) |
| Switching costs | Moderate | MSME working-capital relationships (utilisation 76–79%) | Stable |
| Scale | No | ~1.1 lakh Cr book, small vs national banks | — |

**Geographic concentration:** ~492 of ~840 branches were in Tamil Nadu at FY25 (ValuePickr forum, unverified) → **~59% (est.)**. No official state-wise advances split found: Grey. A TN-specific shock (textiles, floods, state policy) would hit hard.
**If a rival got ₹1 lakh Cr:** it could not quickly copy KVB's TN trader relationships, but could match its products and pricing in gold and MSME loans.

## Gate 4 — Management ★★★★☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Since B. Ramesh Babu took over (Jul 2020): GNPA from high single digits to 0.69%, ROE from 5% to 20%. FY26 recoveries beat the ~₹600 Cr guide. NIM beat a 3.75–3.8% guide |
| Continuity | RBI approved third term, 29 Jul 2026–28 Jul 2028 (letter 24 Apr 2026). Succession after 2028 is open |
| Capital allocation | No equity raise; 1:5 bonus 2025; payout only ~10% (FY26), so capital is retained for 18–20% loan growth |
| Shareholder alignment | Promoters hold only 1.95% (diluted family bank, professionally run). DII 42.1%, FII 18.1% |
| Governance | No RBI penalty found in a limited search. **Auditor's report not read: Grey** |
| Conservatism | Retained ₹163 Cr extra provision (Q1 FY27); building floating provisions |

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | History |
|---|---|---|
| PE, reported TTM | 10.8x (EPS ₹30.61) | band 21st percentile |
| **PE, underlying TTM (ex recoveries)** | **12.7x** (EPS ₹26.11 est.) | band FY22–26 EPS: min 6.0x · p25 11.1x · median 12.5x · p75 13.6x · max 17.3x → ~median |
| PE on FY26 EPS (band basis) | 12.8x | 54th percentile |
| Forward PE | 10.0x (stockanalysis) | — |
| P/B | 2.08x (Sep-26 BV ₹159.24) | FY-end: FY23 1.17x · FY24 1.76x · FY25 1.69x · FY26 1.98x |
| Dividend yield | 0.78% | — |

PE band: `tools/india_data.py pe-band`, NSE prices (bonus-adjusted) ÷ Screener FY EPS (bonus-adjusted). Pre-FY22 excluded (NPA-cycle EPS).

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹26.11 underlying):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹331.40 |
|---|---|---|---|---|---|
| Bull | 18% | 13.5x | ₹42.9 | ₹579 | +75% |
| Base | 13% | 11.5x | ₹37.7 | ₹433 | **+31% (~9.3%/yr + ~0.8% dividend)** |
| Bear | 0% | 8.0x | ₹26.1 | ₹209 | **−37%** |

- **Ceiling check (bull):** 18% EPS growth = loan-growth guidance with flat ROA; 13.5x = band p75. Needs NIM to hold above 4%.
- **Base:** 13% growth = 18% loans less NIM compression to ~4% and fading recoveries; exit 11.5x, between p25 and median.
- **Floor check (bear):** a gold-price fall or TN MSME stress lifts credit cost and flattens EPS for 3 years; 8x ≈ band p10 (8.9x) and ~1.0x of FY29 book (est.). Not a wipe-out scenario: FY19-style losses would be worse.
- **Sensitivity (price only, per year):** growth 10% / 13% / 16% at 11.5x → 6.4% / 9.3% / 12.2%; at 13% growth, exit 10x / 13x → 4.4% / 13.9%. Adding the 0.8% dividend, the 12% hurdle needs ~16% growth or a re-rating.
- **Entry for ~12%/yr to the base case:** ₹433.3 ÷ 1.12³ = **₹308 (est.)** = 11.8x underlying / 10.1x reported TTM EPS, 1.94x book.
- **Would you add if it halved?** At ~₹165 (≈1.0x book, ~6x underlying EPS), yes, unless the fall came from a gold-loan or TN credit event.

## Gate 6 — Discipline

Not scored. 5-yr price CAGR +48%/yr, 1-yr +34%, now −17% from the 52-week high (₹397.85). The re-rating from 0.6x book (FY22) to 2.1x is done; returns from here depend on earnings, not multiple expansion.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge >25% or rising | ✅ Clear in substance: promoters hold only 1.95%; pledge data not shown | Screener shareholding, 12 quarters |
| Auditor resigned / qualified opinion | ⚪ Grey: not verified (FY26 annual report not read) | — |
| Cash conversion (OCF/PAT) | n/a for banks | brief: financial track |
| Material related-party / group lending | ⚪ Grey: not verified | — |
| SEBI / ED / SFIO action | ✅ None found in limited search | web search 20 Dec 2026 |
| GSM list | ✅ Not plausible: F&O stock, ₹197 Cr daily turnover | NSE bhavcopy |
| Dilution >25% in 3 yrs | ✅ Clear: equity 161 → 193 Cr is the 1:5 bonus (no cash raised) + small ESOS | Screener |
| ⚠️ Promoter holding down >10 pp | ✅ Clear: 2.22% → 1.95% over 12 quarters | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: contingent liabilities not analysed; no material subsidiaries, so no gap | Screener |
| ⚠️ ASM / free float | ✅ Clear: ~98% non-promoter, 48% delivery | NSE bhavcopy |

---

## Key risks

1. **Earnings normalisation:** recoveries fading (₹216 → 103 → 82 Cr/qtr); NIM guided 3.75–4% vs 4.26%; ROA guided 1.7–1.8% vs 2.1%. Reported EPS growth could stall even with 18% loan growth.
2. **Gold-loan concentration (~28–29% of book):** a sharp gold-price fall raises LTV breaches; RBI gold-loan rules (2025) tighten LTV and process. Management cites tighter margin-call monitoring.
3. **Geographic concentration:** ~59% of branches in Tamil Nadu (est., unverified); textiles 5.05% of book.
4. **Funding:** CASA 27.5%, cost of deposits 5.45% and rising; loans outgrowing deposits.
5. **Credit cycle:** credit cost 33–42 bp is near a cycle low; RWA rising from NBFC (150% RW) and personal loans (125% RW). ECL impact "limited" per management, unquantified.
6. **Key-person:** CEO term ends Jul 2028; the turnaround is closely tied to him.

---

## Mirror test

> "I'm buying Karur Vysya Bank at ₹331.40 because:
> 1. The business is taking Tamil Nadu deposits and lending against gold and to traders/MSMEs; I understand it.
> 2. Its moat is local relationships and gold-loan underwriting: real but regional and contestable.
> 3. Management turned a 5%-ROE bank into a 20%-ROE bank and has a term to 2028; good.
> 4. The current price is **~1.0x of a base-case value (est.)**: 12.7x ex-recovery earnings at the band median. Entry for 12%/yr is ~₹308.
> 5. If I'm wrong, the downside is ~37% in a credit/gold bear case."

**Line 4 is not a discount. Quality passes; price is only fair: Grey zone.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Karur Vysya Bank | ❓ Grey (no veto) | ★★★★☆ | ★★★★☆ | ★★★☆☆ | ★★★★☆ | ★★★☆☆ | ROA 2%, GNPA 0.69%, but ~15% of profit is recoveries and NIM/ROA guided down; 12.7x underlying PE is fair. Watch list at ~₹308. |

**Gaps to close before acting:**
- Q2 FY27 investor presentation: official recoveries, NIM ex-one-offs, CET1, state-wise advances, gold-loan share and LTV.
- Reconcile FY26 recoveries (₹679 Cr vs quarters implying more).
- FY26 annual report: auditor's report, contingent liabilities, related parties.

> "Only when the tide goes out do you discover who's been swimming naked." — Warren Buffett. KVB's last low tide (FY18–FY20) left ROE at 3–6%.

---

## Sources

- Screener.in, KARURVYSYA: https://www.screener.in/company/KARURVYSYA/consolidated/ (fetched 20 Dec 2026; quarterly, annual, balance sheet, shareholding)
- stockanalysis.com, NSE:KARURVYSYA: https://stockanalysis.com/quote/nse/KARURVYSYA/
- NSE bhavcopy via `tools/india_data.py` (quote, history, pe-band, marketcap; data to 18 Dec 2026)
- Sovrenn, Q2 FY27 concall: https://www.sovrenn.com/knowledge/karur-vysya-bank-concall-q2-fy27-results-18-20-credit-growth-guidance-4-nim-outlook-branch-expansion
- EquityBulls (Elara note), Q2 FY27: https://www.equitybulls.com/news/377281
- Multibagg, Q1 FY27: https://www.multibagg.ai/market-pulse/articles/kvb-q1fy27-96313
- Quartr, Q4 FY26 summary (CRAR 18.76%, FY27 guidance): https://quartr.com/events/the-karur-vysya-bank-limited-karurvysya-q4-25-26_F4LFYWSG
- Search summaries (not fetched): DT Next Q2 FY27 (CASA 27.52%, NIM 4.34%); Q2/Q3/Q4 FY26 recovery figures (Sovrenn, ScanX, Multibagg); Share.Market jewel loans ₹31,368 Cr; ValuePickr TN 492 branches; Angel One 929 branches; RBI approval of CEO re-appointment (kvb.bank.in, ScanX)
- kvb.bank.in transcripts: HTTP 403 (not read)
