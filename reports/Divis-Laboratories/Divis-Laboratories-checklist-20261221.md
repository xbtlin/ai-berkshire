# Divi's Laboratories — Buffett Pre-Purchase Checklist

**Ticker:** NSE: DIVISLAB · BSE: 532488 · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, filed Nov 2026; Q3 FY27 not due until mid-Feb 2027) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March.

> For research and learning only. Not investment advice.

---

## Verdict: ❌ FAIL (price) — no veto; 4 of 6 gates pass, Gate 5 fails

- **No India red flag fires.** No promoter pledge, clean FY26 audit opinion (Price Waterhouse), 5-yr cumulative OCF/PAT **90%**, debt-free.
- **Price fails the return rule.** At ₹12,655 the stock trades at **99.9x TTM EPS** and **130.8x FY26 EPS** (the 100th percentile of its 10-year band). Base case (20%/yr EPS growth, 60x exit): **₹13,134 in 3 years = +1.2%/yr price CAGR + 0.24% dividend yield ≈ 1.5%/yr**, far below the 8% floor.
- **What a pass needs:** a price near **₹9,349** (est.) for ~12%/yr to the base-case target, or 3 more years of ~20%+ EPS growth without the multiple rising.

---

## Information richness: Grade A

Long-listed Nifty Next 50 and F&O stock (`local/niftynext50.csv`), 28 analysts on stockanalysis, quarterly filings on NSE/BSE. **Consensus trap:** the 2026 rally (+98% in a year, +113% in FY27 to date) prices in the GLP-1/peptide custom-synthesis story. Management gave no formal guidance on the Q2 FY27 results (no transcript found), so much of the "visibility" comes from broker notes.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in (21 Dec) | stockanalysis (21 Dec) | Check |
|---|---|---|---|---|
| Share price | ₹12,655 (NSE close 18 Dec) | ₹12,625 intraday | ₹12,626 intraday | ✅ local store vs both <0.3% |
| Shares outstanding | 26.547 Cr | 3,35,154 ÷ 12,625 = 26.547 Cr | 265.47M | ✅ two sources agree; no ESOP trust issue found |
| Market cap | ₹3,35,952 Cr (₹12,655 × 26.547 Cr) | ₹3,35,154 Cr | ₹3.35T | ✅ 0.24% gap (`india_data.py marketcap`) |
| TTM revenue | ₹12,191 Cr (+22%) | 12,191 | 121.91B | ✅ 0.00% |
| TTM net profit | ₹3,363 Cr (+38%) | 3,363 | 33.63B | ✅ 0.00% |
| TTM EPS | ₹126.68 | 126.68 | 126.72 | ✅ |
| FY26 revenue / PAT | ₹10,560 / ₹2,568 Cr | ✓ | — | single source for FY |
| Book value / share | ₹678 | 678 | PB 18.67x ⇒ ₹676 | ✅ |
| Dividend (FY26) | ₹30 / share (yield 0.24%) | yield 0.24% | ₹30 | ✅ |
| Borrowings (Sep 2026) | ₹6 Cr | 6 | total debt ₹6 Cr (60M) | ✅ effectively debt-free |
| Cash | ₹2,236 Cr | — | 22.36B | single source |
| TTM OCF / FCF | ₹1,477 Cr / −₹371 Cr | — | 14.77B / −3.71B | single source |
| Promoter holding | 51.87% (Sep 2026), flat for 8 quarters | 51.89% → 51.87% | — | ✅ |
| Promoter pledge | Nil | — | — | Arthneeti, Marketsmojo (secondary) + promoter Reg 31(4) "no encumbrance" declaration for FY26 (NSE, Apr 2026) |

**Share-count / bonus check:** equity capital doubled from ₹27 Cr (FY15) to ₹53 Cr (FY16), implying a bonus in 2015 (inferred, ratio not checked against a filing). ₹53 Cr ÷ ₹2 face value ≈ 26.5 Cr shares, consistent with 26.547 Cr. Face value unchanged since; no split or bonus since FY16, so Screener's EPS series (FY17 onward) and the NSE price store are on the same share basis. `india_data.py quote` lists no corporate actions in the last 5 years.

**Profit quality:** Q2 FY27 PAT ₹1,127 Cr (+64% YoY) on revenue ₹3,676 Cr (+35%); EBITDA margin ~42.6% vs 32.7% a year earlier (Lakshmishree, secondary). Driver cited: custom synthesis up ~50% (secondary sources). Other income is ₹327 Cr TTM (~10% of PAT), down from ₹433 Cr in FY26: the jump is operating, not treasury income.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** makes active pharmaceutical ingredients (APIs) and intermediates. Two halves: **generic APIs** (plus nutraceuticals) sold to generic drugmakers, and **custom synthesis (CDMO)**, i.e. making advanced intermediates/APIs for patented drugs of big innovator companies under long-term contracts. Most revenue is exported (export share not sourced this session).
- **In 10 years:** very likely still a chemistry manufacturer for global pharma; the open question is how big the peptide/GLP-1 work becomes.
- **Key variables:** custom-synthesis contract wins and their lifecycle (molecules go off-patent), USFDA inspection outcomes (Vizag import alert in 2017), China +1 sourcing, US tariffs on Indian pharma, rupee.
- **Why not 5 stars:** individual CDMO contracts are confidential; outsiders cannot see the pipeline, so revenue lumpiness (FY23 sales −13%) is hard to predict.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Divi's | Standard | Pass? |
|---|---|---|---|
| ROE (5-yr) | 17% (Screener 5-yr); 15% 3-yr; 18.7% on TTM EPS / book | >15% good, >25% top | ⚠️ passes >15%, misses the 25% bar for ★5 |
| Gross margin | **not fetched**; OPM 38% TTM, 28–43% over 10 years | >40% | ⚪ Grey: operating margin alone suggests pricing power |
| FCF ≈ net profit | 5-yr (FY22–26) OCF ₹10,024 Cr vs PAT ₹11,142 Cr = **90%**; but TTM OCF ₹1,477 Cr = **44%** of TTM PAT and TTM FCF **−₹371 Cr** | ≈100% | ⚠️ long run fine, latest 12 months weak |
| Capex intensity | FY26 capex ₹2,635 Cr (standalone, auditor KAM) = ~25% of sales; CWIP ₹2,113 Cr (FY26) | asset-light | ❌ heavy build-out phase |
| Debt / net profit | ₹6 Cr borrowings vs ₹3,363 Cr PAT ≈ 0 years | <3 years | ✅ |

Inventory days ~346 (FY26) and debtor days ~103 are structurally high for an API maker: a lot of capital sits in working capital, which is why ROE is high-teens, not 30%.

**On the other hand:** the current capex is for capacity already contracted (per broker notes, not verified against filings), and OPM has risen from 28% (FY24) to 38% (TTM). If utilisation rises, ROE and FCF should improve. The weak TTM cash flow is consistent with inventory build for fast-growing orders, but that is an inference, not a disclosed fact.

## Gate 3 — Moat ★★★★☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | Partial | Trusted supplier to innovators; OPM 38% TTM, 28–43% over 10 years (peer margins not sourced this session) | Stable to widening |
| Switching costs | Yes | Once an API source is filed in a drug's regulatory dossier, changing supplier needs re-validation and regulatory filings | Stable |
| Network effects | No | — | — |
| Scale / cost | Yes | Large-scale API maker (global volume rankings not sourced this session); capex ₹2,635 Cr in FY26 | Widening (capacity build-out, CWIP ₹2,113 Cr) |
| Technology / patents | Partial | Process-chemistry know-how; clean USFDA record recently (Unit-I inspection Nov 2025, zero 483 observations, ScanX) | Stable |

**If a competitor got ₹10,000 Cr:** they could build plants, but not a decades-long regulatory track record and innovator trust. Chinese CDMOs (WuXi etc.) and Indian peers (Laurus, Neuland, Syngene) are trying.
**On the other hand:** a CDMO contract lasts only as long as the molecule; GLP-1 peptide supply is being contested globally, and US BIOSECURE-type shifts help India today but can reverse.

## Gate 4 — Management ★★★★☆

| Check | Assessment |
|---|---|
| Promises vs delivery | 10-yr sales CAGR 11%, profit CAGR 9% (Screener): solid, not spectacular; growth only accelerated in 2026 |
| Capital allocation | Conservative: no debt, no dilution since 2015 bonus, payout 27–50%, capex funded from internal cash; no large acquisitions |
| Shareholder alignment | Founder Dr. Murali K. Divi (MD) and family hold 51.87%, no pledge; promoter declared no encumbrance for FY26 (Reg 31(4), NSE, Apr 2026, seen via search result, PDF not opened) |
| Governance | Auditor Price Waterhouse Chartered Accountants LLP; FY26 opinion **unmodified**, no emphasis of matter; KAMs on revenue cut-off and capitalisation; other reporting points on audit-trail logging in two software packages and one 33-acre land title pending mutation (IIFL copy of auditor's report) |
| Succession | Family-run (next generation in executive roles, not verified this session); key-person risk exists |
| Runs without the CEO? | Probably, given the institutional customer base, but the founder is central to customer relationships |

## Gate 5 — Margin of safety ★☆☆☆☆

| Metric | Value | Historical position |
|---|---|---|
| PE, TTM | **99.9x** (₹12,655 ÷ ₹126.68) | 98th percentile of the 10-yr band on TTM EPS |
| PE, last FY (band basis) | **130.8x** (÷ FY26 EPS ₹96.73) | **100th percentile** (band: min 13.6x, p25 33.5x, median 52.6x, p90 84.2x, max 133.6x) |
| Forward PE | 82.7x (stockanalysis consensus) | — |
| PB | 18.7x | — |
| Dividend yield | 0.24% | — |
| FCF yield | −0.11% (TTM FCF −₹13.98/share) | — |
| Analyst consensus target | ₹11,346 (28 analysts), 10% below price | stockanalysis |

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹126.68 TTM):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹12,655 | Price CAGR |
|---|---|---|---|---|---|---|
| Bull | 30% | 80x | ₹278.3 | ₹22,265 | +75.9% | +20.7%/yr |
| Base | 20% | 60x | ₹218.9 | **₹13,134** | **+3.8%** | **+1.2%/yr** |
| Bear | 8% | 35x | ₹159.6 | ₹5,585 | −55.9% | −23.9%/yr |

- **Base-case return:** +1.2%/yr price CAGR + 0.24% dividend yield = **~1.5%/yr** → below 8% ⇒ **FAIL** under the verdict rule.
- **Why these multiples:** 60x base is above the 10-yr median (52.6x) and close to p75 (70.3x), i.e. it already assumes the market keeps paying a premium for the GLP-1 story. 35x bear is just above p25 (33.5x) and ~2.6x the band's floor (13.6x), anchored to the FY22–23 de-rating when custom-synthesis revenue fell; it is not the worst case.
- **Ceiling check (bull):** 30%/yr takes revenue to ~₹26,784 Cr (est.) by FY30. Large for an API/CDMO maker, comparable to the biggest global small-molecule CDMOs (est.); plausible only if GLP-1 peptide supply scales. Not capped, but it is the optimistic end.
- **Break-even for the 8% floor:** 8%/yr needs ₹15,942 in 3 years: ~28%/yr EPS growth at a 60x exit, or ~72.8x exit at 20% growth.
- **Annualised run-rate check:** H1 FY27 EPS was ₹76.43; doubling it gives ~₹153 (est.), so a forward PE of ~83x on run-rate earnings, matching consensus forward PE.
- **Entry price for ~12%/yr to the base case (price only):** ₹13,134 ÷ 1.12³ = **₹9,349** (est.), ~26% below today.
- **Would you add if it halved?** At ~₹6,300 it would be ~50x TTM EPS, roughly the 10-yr median: fair, not cheap.

## Gate 6 — Discipline

Not scored. The stock is up 98% in 12 months and sits 3% below its 52-week high; buying now would be buying the momentum. Daily turnover (₹733 Cr) and F&O open interest (₹9,011 Cr futures OI) are high, a sign of heavy trading interest.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% or rising 2+ quarters | ✅ Clear: nil pledge; promoter declared no encumbrance for FY26; holding flat 51.89% → 51.87% over 8 quarters | Screener SHP; Arthneeti, Marketsmojo (secondary); NSE Reg 31(4) filing Apr 2026 (via search snippet) |
| Auditor resigned / qualified opinion | ✅ FY26 standalone: Price Waterhouse, unmodified, no EoM. ⚪ Grey: FY24–FY25 opinions and consolidated report not read | IIFL copy of FY26 auditor's report |
| Cash conversion: 5-yr OCF < 50% of PAT | ✅ Clear: 90% (₹10,024 / ₹11,142 Cr, FY22–26). ⚠️ TTM 44% | Screener; stockanalysis TTM |
| Receivable days rising faster than revenue | ✅ Clear (current trend): debtor days 84 (FY23) → 100 (FY24) → 106 (FY25) → 103 (FY26). Up from FY23, but FY26 fell while revenue grew 13%, so receivables are not currently growing faster than revenue | Screener |
| Material related-party / group lending | ⚪ Grey: not verified (annual report RPT note not read) | — |
| SEBI / ED / SFIO / CBI action | ✅ None found (limited search) | web search |
| GSM list | ✅ Nifty Next 50 and F&O stock; GSM list not checked directly | `local/niftynext50.csv`; `india_data.py quote` |
| Dilution | ✅ Clear: equity capital ₹53 Cr since FY16 | Screener |
| ⚠️ Promoter holding down >10 pp in 3 years | ✅ Clear | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: contingents not read; standalone Q2 PAT ₹1,140 Cr vs consolidated ₹1,127 Cr, small gap | Sovrenn (secondary) |
| ⚠️ ASM / free float | ✅ Clear: ₹733 Cr avg daily turnover | `india_data.py quote` |

---

## Key risks

1. **Valuation risk:** 130.8x last-FY earnings, the top of a 10-year band. A return to the median multiple (52.6x) on even 20%/yr EPS growth gives ~₹11,515 (est.) in 3 years, below today's price.
2. **Customer/contract concentration:** custom-synthesis growth rides on a handful of large innovator contracts (GLP-1 peptide fragments per broker notes); a loss or delay reverses the margin gain, as FY23 showed (PAT −38%).
3. **Cash flow during the build-out:** TTM FCF negative, OCF only 44% of PAT; if inventory keeps piling up, the 5-yr ratio will drift down.
4. **Regulatory:** one bad USFDA inspection (2017 Vizag import alert precedent) can halt US shipments.
5. **Trade policy:** US tariff proposals on Indian generic drugs/APIs; rupee moves on an export-heavy book.

---

## Mirror test

> "I'm buying Divi's Laboratories at ₹12,655 because:
> 1. The business is making complex drug ingredients for global pharma under long contracts; I understand it.
> 2. Its moat is regulatory track record, process chemistry and scale, and it is stable to widening.
> 3. Management is a founder family with no debt, no dilution and no pledge: trustworthy.
> 4. The current price is about ___ of intrinsic value — **cannot be completed.** Even a 20%/yr growth base case gives ~1.5%/yr; the price is above value.
> 5. If I'm wrong, the downside is ~56% in the bear case."

**Line 4 fails. Fail.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Divi's Laboratories | ❌ Fail (price) | ★★★★☆ | ★★★☆☆ | ★★★★☆ | ★★★★☆ | ★☆☆☆☆ | Clean, debt-free founder-run API/CDMO leader in a genuine growth phase, priced at the top of its history. Revisit near ₹9,350 or once earnings catch up with the price. |

**Gaps to close before acting:** FY26 annual report (related-party note, contingent liabilities, consolidated auditor's report, gross margin), Q2 FY27 cash-flow statement (why H1 OCF was weak), official Sep 2026 shareholding pattern PDF for the pledge column.

> "Price is what you pay; value is what you get." — Warren Buffett

---

## Sources

- Screener.in, Divi's consolidated: https://www.screener.in/company/DIVISLAB/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:DIVISLAB statistics: https://stockanalysis.com/quote/nse/DIVISLAB/statistics/ (fetched 21 Dec 2026)
- Local NSE price store: `python3 tools/india_data.py quote / history / pe-band / marketcap DIVISLAB` (data to 18 Dec 2026)
- Q2 FY27 results coverage: https://www.multibagg.ai/market-pulse/articles/divis-laboratories-q2-profit-growth-cmwekk5z3011n2dqpjx9eygn6 · https://lakshmishree.com/news/divis-laboratories-q2-results/ · https://www.sovrenn.com/financial-results/divi-s-laboratories
- FY26 auditor's report (Price Waterhouse, unmodified): https://indiainfoline.com/company/divis-laboratories-ltd-share-price/auditors-report/21188
- Pledge: https://www.arthneeti.com/stocks/divis-laboratories-ltd/shareholding · https://marketsmojo.motilaloswal.com//stocks-analysis/financial-shareholding/divis-laboratories-509760-0 · https://nsearchives.nseindia.com/corporate/team_bbodade_28042026161059_DIVISLAB.pdf (Reg 31(4) declaration, not opened)
- USFDA Unit-I inspection, zero observations: https://scanx.trade/stock-market-news/stocks/divi-s-laboratories-clears-us-fda-inspection-with-zero-observations/24883103
- GLP-1 / peptide contract context (broker notes, secondary): https://univest.in/blogs/api-maker-stock-rises-66-percent-in-1-year
