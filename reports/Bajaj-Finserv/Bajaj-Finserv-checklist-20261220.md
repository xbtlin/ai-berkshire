# Bajaj Finserv — Buffett Pre-Purchase Checklist

**Ticker:** NSE: BAJAJFINSV · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, filed 3 Nov 2026; Q3 FY27 not due until mid-Feb 2027) · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, **profit attributable to owners** unless stated. FY = April–March. Track: financial (holding company; FCF, gross margin and the OCF/PAT veto do not apply).

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY — no veto; price sits ~2% above the 12%/yr entry level

- **No veto fired.** Promoter encumbrance is **0.01%** of promoter shares (1,00,360 of 93.96 Cr; 30 Sep 2026 shareholding filed in the insurer's IRDAI disclosure).
- **Valuation:** 27.9x TTM EPS (₹66.59), 3.55x book. On the band's own basis (price ÷ FY26 EPS) **30.4x = 13th percentile** of its 10-year range.
- **Why not a pass:** the base case (14% EPS growth, 26x exit) gives **11.3%/yr**, just under the 12% hurdle. This base is the conservative end: the other variants give 12.3%–17.1%/yr, so the range (11.3%–17.1%) straddles the hurdle and it is not a clean pass. Three red-flag items are also unread. Entry for 12%/yr: **₹1,826 (est.)**, vs ₹1,860.10 today (+1.9%).
- **SOTP cross-check:** the 51.3% Bajaj Finance stake (pre-QIP share count) alone is worth **₹3,47,470 Cr at market, 117% of Bajaj Finserv's ₹2,97,999 Cr market cap**. After also netting the ₹1,450 Cr of warrant money already paid, the market values the insurers and the other businesses at roughly **−₹50,900 Cr**. Cheap against SOTP, but that only helps if Bajaj Finance itself is fairly priced. Its own checklist gives it a thin cushion (entry ₹1,162 vs ₹1,088).

---

## Information richness: Grade A (with a holdco caveat)

Listed for decades and covered by every broker. The caveat: value is spread across one listed subsidiary (Bajaj Finance), two unlisted insurers (statutory-basis accounts, moving to Ind AS from April 2027) and loss-making start-ups. Consolidated profit is mostly minority-owned Bajaj Finance, so headline numbers mislead (see the profit note).

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis / other | Check |
|---|---|---|---|---|
| Share price (18 Dec 2026) | ₹1,860.10 | ₹1,846 (21 Dec intraday) | ₹1,860.10 | ✅ NSE local store = stockanalysis |
| Shares outstanding | 160.21 Cr | — | 1.60B; 1,60,20,61,346 (Sep-26 SHP in Bajaj General NL-9A) | ✅ |
| Market cap | ₹2,97,999 Cr | ₹2,95,668 Cr | ₹2.97T | ✅ price × shares, 0.79% gap (`india_data.py marketcap`) |
| FY26 revenue (total income) | ₹1,50,530 Cr | 150,530 | Quartr Q4 summary 1,50,530 | ✅ (Yahoo 1,37,148: different definition) |
| FY26 PAT, attributable | ₹9,801 Cr (+10%) | EPS 61.24 × 160 Cr | Quartr 9,801; Yahoo 9,801 | ✅ |
| TTM PAT, attributable | ₹10,658 Cr | EPS 66.59 | stockanalysis 10,658 (₹106.58B) | ✅ 0.0% |
| TTM EPS | ₹66.59 | 66.59 | 66.36 | ✅ 0.3% |
| Book value / share | ₹524 | 524 | — | single source |
| ROE | 13.0% FY26 (computed on avg equity); 14% 3/5/10-yr | 13.2% | Yahoo 15.2% | ⚠️ definitions differ |
| Dividend (FY26) | ₹1.30–1.50 / share | yield 0.08% | stockanalysis ₹1.30; Quartr ₹1.50 incl. centenary special | ⚠️ unresolved, immaterial (0.07–0.08% yield) |
| Borrowings (Mar 2026) | ₹4,29,914 Cr | 4,29,914 | Yahoo 3,61,379 | ❌ 19% gap (likely deposits/debt classification). Not used in scoring. |
| Promoter holding | 58.65% (Sep 2026) | 60.64 → 58.65 over 8 qtrs | NL-9A 58.65% | ✅ |

**Profit note:** Screener's "Net Profit" row (₹19,669 Cr FY26, ₹21,843 Cr TTM) includes the ~49% of Bajaj Finance owned by minorities. Owners' share is ₹9,801 Cr / ₹10,658 Cr. Q2 FY27: total PAT ₹5,952 Cr (+25%), owners ₹2,758 Cr (+23%), company-adjusted ₹2,978 Cr (+22%), after a ₹1,384 Cr fair-value loss on insurance investments.

**Stage-1 numbers re-checked:** avg ROE 13% ✅. Profit CAGR 15% ✅ (3-yr EPS CAGR 15.0%, 5-yr 16.9%). PE last FY 30.4x ✅. Market cap ₹2,97,662 Cr ✅. OCF/NI −6.68 is a lender's loan growth running through operating cash flow and does not apply on the financial track.

**Bonus/split:** the local store applies a combined factor of 0.1 on 2022-09-13 (`quote`). That this was a ₹5 → ₹1 split plus a 1:1 bonus is inferred from the factor and from equity capital going from ₹80 Cr to ₹159 Cr; the corporate-action filing was not read. Screener's EPS history is on the post-action basis (FY22 ₹28.63; equity capital ₹80 → ₹159 Cr). The PE band and CAGRs below are on one consistent basis.

---

## Gate 1 — Circle of competence ★★★☆☆

- **How it makes money:** a holding company. Value sits in (1) **51.3% of Bajaj Finance** (pre-QIP count; consumer/SME/mortgage lender that also controls the listed Bajaj Housing Finance, stake not verified). (2) **77.33% of Bajaj General Insurance** (primary: NL-9A, 30 Sep 2026). (3) **~77.3% (est.) of Bajaj Life Insurance**, the same structure after Allianz's exit. (4) Small loss-making units: Health, AMC, Bajaj Markets, Ventures (H1 FY27 combined loss ~₹271 Cr).
- **In 10 years:** very likely still lending to Indian consumers and selling life and general insurance.
- **Key variables:** Bajaj Finance's credit cost and growth; insurer underwriting (combined ratio) and VNB margin; the holdco discount.
- **Why 3 stars:** three regulated businesses with different accounting (Ind AS lender; IRDAI statutory insurers until Ind AS in FY28), plus mark-to-market noise in reported profit.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Standard | Pass? |
|---|---|---|---|
| Group ROE (owners) | 13.0% FY26; 14% 5-yr (Screener) | >15% | ❌ diluted by holdco structure and insurers |
| Bajaj Finance ROE / asset quality | ROE ~20%; GNPA 1.06% / NNPA 0.42%; CRAR 20.33% (Sep 2026) | GNPA <3%, CRAR >15% | ✅ |
| Bajaj Life | VNB FY26 ₹1,626 Cr (+41%), Q2 FY27 ₹512 Cr (+40%); EV ₹25,299 Cr (FY26); ROEV 14.1% FY26; solvency 266% | Solvency >150% | ✅ growth; ROEV middling |
| Bajaj General | GWP FY26 ₹23,326 Cr; PBT ₹2,578 Cr; solvency 302%; combined ratio **104.5%** Q2 FY27 (102.0% ex-catastrophe), 104.7% Q1 | CR <100% | ❌ underwriting loss; profit is investment income |
| Capital | ₹45,083 Cr surplus capital across BFL, BHFL and the insurers (company, FY26 AR) | — | ✅ |

The subsidiaries are good to very good. The listed entity's ROE is mediocre because of a 13% blended ROE and capital that sits idle at the holdco.

**On the other hand:** group EPS compounded 16.9%/yr over FY21–26 despite the low ROE. Retained earnings are reinvested in subsidiaries that earn more than 13%.

## Gate 3 — Moat ★★★★☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / trust | Yes | "Bajaj" across lending and insurance; Bajaj Finance has a ~₹5.85 lakh Cr AUM consumer franchise | Stable |
| Distribution / cross-sell | Yes | Bajaj Finance customer base feeds insurance, AMC and Markets | Widening (intent; evidence partial) |
| Cost / scale | Yes | Bajaj Finance underwriting at ~1% GNPA at scale; insurers' solvency headroom lets them grow | Stable |
| Switching costs / network | Weak | — | — |

**If a competitor got ₹10,000 Cr:** HDFC/ICICI groups already run the same lend-plus-insure model with cheaper deposit funding. The edge is execution, not structure.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Strong long record; 9-yr EPS CAGR 17.6% (₹14.21 FY17 → ₹61.24 FY26, `calc`) |
| Capital allocation | Put ₹5,800 Cr into Bajaj Finance warrants at ₹1,010 (Nov 2026; 25% paid, ~₹4,350 Cr still payable); group bought out Allianz (₹21,390 Cr for the 23% tranche, Jan 2026, paid mostly by promoter entities; Bajaj Finserv's own outlay not fetched; last 3% by buyback, Mar 2026) |
| ⚠️ **Promoter co-investment** | Bajaj Finserv bought only ~1.01% of the 26% Allianz stake. **Bajaj Holdings (18.10%) and Jamnalal Sons (4.57%) own 22.67% of Bajaj General directly** (NL-9A). Public shareholders of Bajaj Finserv did not get that 22.67% of the insurers. Terms and pricing **not verified**. Not a veto as the rule is written. Costs one star. |
| Promoter alignment | 58.65% promoter, 0.01% encumbered. Promoters sold ~1.8–1.9% in a June 2025 block deal (~₹5,500 Cr; headlines only, stated purpose not read) |
| Governance | Standalone FY26 auditor KKC & Associates LLP: **unmodified**, no KAMs (IIFL transcript of the report, 30 Apr 2026). Consolidated opinion **not read** (annual report PDF blocked, 403) |
| Runs without the CEO? | Yes. Institutional group with professional subsidiary CEOs |

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | History |
|---|---|---|
| PE, TTM reported | **27.9x** (₹66.59) | ~5th pct of band using TTM EPS (not like-for-like) |
| PE on FY26 EPS (band basis) | **30.4x** | **13th percentile**; 10-yr min 19.4x, p10 29.7x, median 36.8x, max 67.9x |
| Forward PE | 21.6x (stockanalysis consensus) | — |
| P/B | 3.55x | no history fetched |
| Dividend yield | 0.07–0.08% | — |

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹66.59, reported):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹1,860 | Per year |
|---|---|---|---|---|---|---|
| Bull | 18% | 32x | ₹109.4 | ₹3,501 | +88% | 23.5% |
| Base | 14% | 26x | ₹98.7 | ₹2,565 | +38% | **11.3%** |
| Bear | 7% | 19x | ₹81.6 | ₹1,550 | −17% | −5.9% |

- **Anchors:** base growth of 14% is just below the 3-yr EPS CAGR (15.0%) and Bajaj Finance's own base case (17%). That allows for insurers that underwrite at a loss and holdco drag. The base exit of 26x is below the 10-yr band's p10 (29.7x) and below this fiscal year's lowest multiple (26.8x on FY26 EPS). It equals the same proportional de-rating as the Bajaj Finance base case (29.9x → 28x = ×0.936; 27.93x × 0.936 = 26.2x, `calc`). That allows for a holdco discount that stays put or widens.
- **Ceiling check (bull):** 18%/yr takes owners' PAT to ~₹17,500 Cr (est.) by FY30. That is below management's 2030 aspiration of ₹21,000–24,000 Cr, which management says is not a forecast. Bull is not above the ceiling.
- **Floor check (bear):** 7% growth is a credit-cycle year (FY20 EPS +4.6%). 19x is the **all-time band minimum** (COVID, FY21 window). A true worst case.
- **Base-case sensitivity (tool runs):** 15% growth at 26x gives 12.3%/yr. 14% at a flat 27.9x gives 14.0%. 15% flat gives 15.0%. 17% at 28x gives 17.1%. Look-through to Bajaj Finance's own base case (₹1,088 → ₹1,632) with the holdco discount held constant gives ~14.5%/yr (est.). **Range 11.3%–17.1%: it straddles the 12% hurdle.**
- **Entry price for 12%/yr to the base case:** ₹2,565 ÷ 1.12³ = **₹1,826 (est.)**, 1.9% below today.

**SOTP cross-check (today's values, not the targets):**

| Part | Basis | Value (₹ Cr) |
|---|---|---|
| Bajaj Finance, 319.37 Cr shares × ₹1,088 | market | 3,47,470 |
| BFL warrant money paid in | 25% of ₹5,800 Cr | 1,450 |
| Bajaj Life, 77.33% (est.) × EV ₹25,299 Cr | 1.5x / 2.0x / 2.5x EV (est.) | 29,346 / 39,127 / 48,909 |
| Bajaj General, 77.33% × PAT ~₹1,934 Cr (est., PBT × 0.75) | 20x / 28x / 35x (est.) | 29,904 / 41,866 / 52,333 |
| Health, AMC, Markets, Ventures | loss-making; valued at **zero** | 0 |
| Holdco net cash/debt | **not fetched**; ~₹4,350 Cr of warrant money still payable | Grey |
| **Gross SOTP** | low / base / high | 4,08,170 / 4,29,913 / 4,50,161 |

Market cap ₹2,97,999 Cr is a **~31% discount** to the base gross SOTP and a 14% discount to the Bajaj Finance stake alone. No history of the discount was fetched, so this report does not say whether 31% is wide or normal for this stock. At a 25% discount on the low multiples, value is ~₹1,911/share (est.); at 20% on base, ~₹2,147 (est.). The insurer multiples are assumptions, not peer data fetched this session.

**On the other hand:** the SOTP rests on Bajaj Finance's market price, which its own checklist treats as roughly fair (0.94x its entry). A Bajaj Finance de-rating (bear ₹835, −23%) would wipe out the SOTP cushion.

**Would you add if it halved?** At ~₹930 it would be ~14x TTM EPS and ~1.8x book. That is well below the 10-year band minimum, and less than half the Bajaj Finance stake's market value per share. Yes, unless the fall came from a Bajaj Finance credit blow-up.

## Gate 6 — Discipline

Not scored. The stock is −8% over 1 year and +2.8%/yr over 5 years while EPS compounded ~17%. The multiple has compressed from 50x+ (FY22) to ~30x. This is not a FOMO moment.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% | ✅ Clear: 1,00,360 shares = **0.01%** of promoter holding, held by individuals; bodies corporate nil (30 Sep 2026). 8-quarter trend **not checked** | Bajaj General NL-9A (IRDAI public disclosure, Q2 FY27), which reproduces BFS's shareholding |
| Auditor resigned / qualified opinion | ⚪ Grey: standalone FY26 **unmodified** (KKC & Associates LLP, no KAMs). Consolidated opinion and prior 2 years not read | IIFL transcript of the auditor's report |
| Cash conversion | n/a (financial track) | — |
| Material related-party / group lending | ⚪ Grey: related-party note not read. ⚠️ Promoter entities co-own 22.67% of the insurers | NL-9A |
| SEBI / ED / SFIO action | ✅ None found (one limited search) | web search |
| GSM / ASM | ✅ Nifty 50, F&O stock, ₹243 Cr daily turnover; lists not checked directly | local NSE store |
| Dilution | ✅ Clear: shares 159.1 → 160.2 Cr over FY23–26 (ESOPs) | Yahoo, Screener |
| ⚠️ Promoter holding −10 pp in 3 yrs | ✅ Clear: −2.0 pp over 8 quarters (60.64 → 58.65); June 2025 block deal | Screener; Business Standard |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: consolidated contingents not read. Standalone CARO disputed dues ~₹8 Cr | IIFL |

---

## Key risks

1. **Bajaj Finance is ~117% of the market cap.** Any credit-cycle hit (unsecured consumer loans) flows straight through.
2. **General insurance underwriting:** combined ratio above 100% for two quarters; profit depends on investment yield and catastrophe luck.
3. **Accounting transition:** the insurers move to Ind AS in April 2027, which could restate reported profit and book value; mark-to-market already swings quarterly profit by ±₹1,400–2,000 Cr.
4. **Value leakage to promoter entities:** promoters own 22.67% of the insurers directly. Future capital calls or transactions at that level are related-party dealings.
5. **Holdco discount:** could persist or widen. Bajaj Finserv also has to pay ~₹4,350 Cr more on the Bajaj Finance warrants.

---

## Mirror test

> "I'm buying Bajaj Finserv at ₹1,860 because:
> 1. It's a holding company for India's leading consumer lender plus two insurers; I understand the parts, less so the insurers' accounting.
> 2. Its moat is Bajaj Finance's underwriting scale and the group's cross-sell, stable to widening.
> 3. Management has a long compounding record, though promoters co-own the insurers alongside public shareholders.
> 4. The price is ~1.02x the ₹1,826 entry level for the 12%/yr base case: **no margin of safety on earnings**, only on SOTP (~31% below gross SOTP at assumed insurer multiples).
> 5. If I'm wrong, the bear case is −17% (19x, the 10-yr floor)."

**Line 4 is borderline. Grey, not pass.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Bajaj Finserv | ❓ Grey | ★★★☆☆ | ★★★☆☆ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | A cheaper way to own Bajaj Finance (14% below its stake value) with insurers thrown in, near a 10-yr low PE, but the base case returns 11.3%/yr. Pass below ~₹1,826 (est.). |

**Gaps to close before acting:** read the FY26 consolidated auditor's report, related-party note and contingent liabilities. Confirm Bajaj Life's shareholding (L-9A) and the terms of the promoter co-investment. Fetch holdco standalone cash/debt. Get Bajaj General's FY26 PAT and combined ratio, and listed insurer peer multiples for the SOTP.

> "Price is what you pay; value is what you get." — Warren Buffett

---

## Sources

- Screener.in, BAJAJFINSV consolidated: https://www.screener.in/company/BAJAJFINSV/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:BAJAJFINSV: https://stockanalysis.com/quote/nse/BAJAJFINSV/ (price 18 Dec 2026)
- Local NSE price store: `tools/india_data.py quote / history / pe-band / marketcap BAJAJFINSV` (data to 18 Dec 2026)
- Q2 FY27 analysis: https://compoundingai.in/market-news/bajajfinsv-q2-fy27-results-analysis ; https://www.multibagg.ai/market-pulse/articles/bajaj-finserv-q2-profit-drivers-ppt-cmw1lurxw00cp31qlwyugsfdl ; https://www.multibagg.ai/market-pulse/articles/bajaj-general-q2-combined-ratio-ppt-cmw1lpzkq00cn31ql55wd454r
- Q4 FY26 summary (Quartr): https://quartr.com/events/bajaj-finserv-ltd-bajajfinsv-q4-25-26_3gLJDRMg
- Bajaj General NL-9A shareholding, 30 Sep 2026 (primary): https://www.bajajgeneralinsurance.com/download-documents/financialinformation_general/2026-27q2/NL-9A.pdf
- Allianz exit: https://www.theweek.in/wire-updates/business/2026/01/08/bajaj-group-completes-23-pc-stake-acquisition-from-jv-partner-allianz-for-rs-21-390-cr.html ; https://www.psuconnect.in/Financial/bajaj-finserv-acquires-full-ownership-of-insurance-subsidiaries-after-allianz-se-exit/56879 ; https://www.tipranks.com/news/company-announcements/bajaj-holdings-increases-stake-as-allianz-exits-bajaj-insurance-jvs
- Bajaj Life EV / VNB / solvency, Bajaj General GWP / PBT / solvency (FY26 AR, via search snippets): https://www.bajajfinserv.in/finserv-digital-annual-report-fy26/chairmans-letter.html
- Bajaj Finance stake 51.30% and warrants: https://www.kotakneo.com/news/stocks/bajaj-finance-allots-5800-crore-warrants-to-bajaj-finserv/ ; https://www.angelone.in/news/stocks/bajaj-finance-share-price-in-focus-after-allotment-of-5-74-crore-warrants-to-bajaj-finserv
- Standalone auditor's report FY26: https://www.indiainfoline.com/company/bajaj-finserv-ltd/reports/auditors-report
- Promoter block deal, June 2025: https://www.business-standard.com/amp/companies/news/bajaj-finserv-promoters-divest-1-79-percent-stake-125060601172_1.html
- Bajaj Finance checklist (this repo): reports/Bajaj-Finance/Bajaj-Finance-checklist-20261220.md
