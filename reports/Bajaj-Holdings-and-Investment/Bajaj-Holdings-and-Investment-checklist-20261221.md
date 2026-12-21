# Bajaj Holdings & Investment — Buffett Pre-Purchase Checklist

**Ticker:** NSE: BAJAJHLDNG · BSE: 500490 · **Data cut-off:** price at close 18 Dec 2026 (local NSE store); financials to Q2 FY27 (quarter ended 30 Sep 2026, filed 3 Nov 2026; Q3 FY27 not due until mid-Feb 2027); FY26 audited results (7 May 2026) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, **profit attributable to owners** unless stated. FY = April–March. **Track:** financial (Yahoo: Asset Management). BHIL is a holding company: FCF, gross margin and the OCF/PAT veto do not apply.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY — auditor item contested; base case ~12.1%/yr sits on the hurdle

- **Veto: contested, not fired.** The joint auditors gave a **modified conclusion** on BHIL's consolidated limited review for Q1 FY26 (report dated 6 Aug 2025, cited in the Q1 FY27 review report, para 10). Every later report read this session was clean. The Q1 FY27 and Q2 FY27 reviews are "not modified". The FY26 standalone audit opinion is unmodified with no KAMs. The FY26 consolidated iXBRL filing declares an "unmodified opinion". Under the 21 Dec rules, a limited-review modification with clean annual opinions is `contested`, which caps the verdict at GREY. **Caveat:** the FY26 consolidated auditor's report itself was not read. The Bajaj Auto filing showed that this kind of declaration can contradict the report attached to it.
- **Price:** ₹11,838 = **14.2x TTM owners' EPS** (₹834.82), about 15.1x underlying (est.), 1.79x consolidated book. Market cap ₹1,31,745 Cr is **0.54x NAV (est.)**: BHIL reported NAV at ₹21,578/share on 30 Sep 2026, and today's estimate is ₹21,836.
- **Base case (SOTP, 3 yrs):** ₹16,133 → **10.9%/yr price CAGR + 1.22% regular dividend yield = 12.1%/yr**. That is just over the 12% line. The EPS × PE cross-check gives 10.1% + 1.2% = 11.3%. At the median historical discount the return is 6.5%. **The base straddles the hurdle; it does not clear it with room.** Entry for 12%/yr price-only: **₹11,483 (est.)**, and today's price is 3.1% above it.
- **What turns it into a pass:** reading a clean FY26 consolidated auditor's report, plus a price at or below ~₹11,000–11,500, where the base clears 12% even with today's narrower-than-median discount.

---

## Information richness: Grade A (holdco caveat)

BHIL has been listed for decades and publishes NAV every quarter. Both large holdings (Bajaj Auto, Bajaj Finserv) are Nifty 50 companies. The caveat: consolidated profit is ~95% equity-accounted associate profit (₹4,626 Cr of H1 FY27 PBT), not cash. Cash arrives only as dividends: ₹1,665.80 Cr standalone dividend income in Q2 FY27.

---

## Core data (two sources, cross-checked)

| Metric | Value | Source 1 | Source 2 | Check |
|---|---|---|---|---|
| Share price (18 Dec 2026) | ₹11,838 | NSE local store | Screener ₹11,676 / stockanalysis ₹11,675 (21 Dec, intraday) | Store used; sources are on a later day |
| Shares outstanding | 11.129 Cr | Paid-up ₹111.29 Cr at FV ₹10 (Q2 FY27 filing) | stockanalysis 111.29M; Trendlyne 5,72,73,575 promoter shares = 51.46% | ✅ |
| Market cap | ₹1,31,745 Cr | price × shares (`india_data.py marketcap`) | Stage-1 ₹1,31,749 Cr; Screener ₹1,29,942 Cr at ₹11,676 | ✅ 0.00% |
| TTM owners' PAT | ₹9,291 Cr | Screener EPS 834.82 × shares | stockanalysis NI ₹9,291 Cr, EPS 834.83 | ✅ |
| TTM PAT incl. minorities | ₹9,440 Cr | Screener | — | Not used |
| FY26 owners' PAT | ₹9,636.75 Cr (EPS ₹865.89) | Q1 FY27 filing annexure | NSE iXBRL ₹9,63,675 lakh | ✅. Includes ₹1,521.88 Cr exceptional BFS-sale gain |
| TTM revenue | ₹924 Cr | Screener | stockanalysis ₹979 Cr | ⚠️ 6.0% gap, definitional (fair-value gains and other income). Not used in scoring |
| Book value / share (consolidated) | ₹6,630 | Screener | P/B 1.79x stockanalysis | ✅ |
| NAV / share (company) | ₹21,578 (30 Sep 2026); ₹21,062 (30 Jun) | Q2/Q1 FY27 press releases | Cofacto ₹21,578 | ✅ |
| Dividend | FY26: ₹65 interim + ₹130 final (incl. ₹50 centenary special) = ₹195; FY27 interim ₹65 | Q2 FY27 filing note 7; Business Today | stockanalysis ₹195 TTM | ✅. **Regular ₹145 → 1.22% yield**; 1.65% incl. special |
| Borrowings | ₹0 (Sep 2026) | Screener | stockanalysis "zero debt" | ✅ |
| Promoter holding | 51.46% flat for 8 quarters | Screener | Trendlyne (Sep 2026) | ✅ |

**Stage-1 re-check.** Avg ROE 12%: ✅ (Screener 3/5/10-yr all 12%). OCF/NI 0.23: N/A for a holdco whose profit is equity pick-up. Profit CAGR 26%: ⚠️ overstated. Owners' EPS grew 24.2%/yr from FY23 to TTM, 21.4%/yr reported FY21–26 (which includes the BFS gain) and **17.3%/yr underlying FY21–26** (`calc`). PE last FY 13.7x: ✅ on reported FY26 EPS, but that EPS includes the BFS-sale gain, so the underlying FY26 PE is ~16.2x (est.). Market cap ✅.

**Bonus/split:** none. Equity capital has been flat at ₹111 Cr since FY15 (Screener), and stockanalysis lists no splits. The PE band below needs no adjustment.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** it is a holding company, being re-categorised as an unregistered CIC (application filed 12 Nov 2025 and still pending with the RBI). It owns:
  - **37.29% of Bajaj Auto**: 34.77% direct plus 2.52% via Bajaj Nivesh (formerly Maharashtra Scooters).
  - **40.75% of Bajaj Finserv**: 38.38% direct plus 2.37% via BNL.
  - **51% of Bajaj Nivesh**.
  - **18.10% each of Bajaj General and Bajaj Life**, bought from Allianz in FY26 and part-funded by selling 1.04 Cr BFS shares.
  - About ₹1,368 Cr of debt securities.

  All of these are from the Q2 FY27 press release. Income is the dividends from these holdings.
- **In 10 years:** very likely the same: the Bajaj family's listed wrapper over its two-wheeler and financial-services companies.
- **Key variables:** Bajaj Auto's export, EV and KTM performance; Bajaj Finance's credit cost; insurer growth; the holdco discount.
- **Why not 5:** underneath sit a two-wheeler maker with a KTM turnaround, an NBFC and two insurers. The discount is set by the market, not the business.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Pass? |
|---|---|---|---|
| Holdco ROE (owners) | 12.6% TTM on consolidated book; 12% avg over 3/5/10 yrs (Screener) | >15% | ❌ Book is equity-method, and 1.79x book understates the stake values |
| Look-through: Bajaj Auto | standalone OCF/PAT 93%, net cash, EBITDA margin 20.9% Q1 FY27 (BAL checklist; Q1 FY27 release) | — | ✅ |
| Look-through: Bajaj Finserv | owns 51.3% of Bajaj Finance + 77.33% of two insurers; BFS checklist ★3 business | — | ⚠️ |
| Holdco leverage | **zero debt** (Sep 2026) | — | ✅ |
| Cash income | FY26 standalone dividends ₹2,205 Cr; Q2 FY27 ₹1,665.80 Cr. Lower post-BAL buyback (company) | — | ✅ |
| Associate profit | H1 FY27 share of associates ₹4,625.53 Cr; Q2 +40% YoY | — | ✅ |

**On the other hand:** a 12% ROE is the arithmetic of a holdco that keeps ~77% of earnings inside the associates. The underlying businesses earn more: Bajaj Finance ~19–20% and Bajaj Auto ~25%+ (their checklists). What BHIL's owners actually receive is dividends plus the change in the discount.

## Gate 3 — Moat ★★★☆☆

The moat is borrowed from the holdings. Their own checklists rate **Bajaj Finserv ★4** (Bajaj Finance's distribution and data; insurer cross-sell) and **Bajaj Auto ★3** (export franchise, premium motorcycles via KTM; EV competition). At today's prices they are ~49% and ~42% of estimated NAV (`calc`). BHIL adds no moat of its own. Control through the family's 51.46% means the discount cannot be arbitraged away.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Owners' EPS ₹327.95 (FY21) → ₹729.16 underlying FY26: 17.3%/yr (`calc`). Delivery happens in the associates |
| Capital allocation | FY26: sold 1.04 Cr BFS shares (gain ₹1,521.88 Cr consolidated) to fund 18.10% stakes in both Allianz-exited insurers. Bought ~20.9 lakh BFS shares back via a block deal (₹370.53 Cr, Angel One, secondary). Payout ~23% (FY26, incl. special) |
| ⚠️ Promoter co-investment | The Allianz exit was split across BFS, BHIL and promoter-group entities (BFS checklist: BFS took only ~1.01%). Minority holders of BHIL now own the insurers partly directly and partly via BFS. No evidence of unfair pricing was found; the related-party note was not read |
| Alignment | Promoters 51.46%, unchanged for 8 quarters; pledge ~0% |
| Governance | Joint auditors PG Bhagwat LLP and Khandelwal Jain & Co. FY26 standalone opinion unmodified, no KAMs. **Q1 FY26 consolidated review modified** (predecessor joint auditor; reason not read, likely the Bajaj Auto KTM/BAIHAG pass-through (est.)). Cross-holding: Bajaj Auto owns 3.14% of BHIL |
| Runs without the CEO? | Yes. A small holdco staff (FY26 employee cost ₹38.89 Cr consolidated) |

Capped at ★3 by the modified review, the circular cross-holding and the promoter-group overlap in the insurer deal.

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | History |
|---|---|---|
| PE, TTM reported | **14.2x** (`verify-valuation`) | 59th percentile of the FY17–26 band |
| PE, TTM underlying (est.) | 15.1x (removes BHIL's ~₹52.7/share of Bajaj Auto's ₹1,598.81 Cr Q4 FY26 BAIHAG remeasurement gain) | — |
| PE on FY26 EPS (band basis) | 13.7x (57th percentile); band min 5.6x, p10 10.2x, median 13.2x, p90 18.9x, max 24.8x | FY26 EPS includes the BFS gain, which flatters it |
| P/B (consolidated) | 1.79x | — |
| Dividend yield | 1.22% regular (1.65% incl. ₹50 special) | — |
| Price ÷ NAV | **0.54x (est.)** | Company NAV: 0.45x (Mar 2026), 0.50x (Jun), 0.50x (Sep) |
| Mcap ÷ (Bajaj Auto + BFS look-through stakes) | **0.60x** | FY-end (`calc`): FY21 0.38 · FY22 0.39 · FY23 0.55 · FY24 0.47 · **FY25 0.68** · FY26 0.51. Median ~0.51. Holdings held constant at today's shares (est.) |

**SOTP today (18 Dec 2026 prices, look-through = direct + 51% of BNL's stakes):**

| Part | Basis | Value (₹ Cr) |
|---|---|---|
| Bajaj Auto: 9.908 Cr shares × ₹10,351 | market | 1,02,557 |
| Bajaj Finserv: 63.425 Cr shares × ₹1,860.10 | market | 1,17,977 |
| Insurers 18.10% ×2 + other group stakes | residual of the company's 30 Sep strategic MV (₹2,38,407 Cr) after BAL, BFS and BNL at market (est.) | 20,741 |
| Debt securities + investment property | company, 30 Sep 2026 | 1,739 |
| **Gross NAV** | | **2,43,014** (₹21,836/share) |

The market cap is a **46% discount** to gross NAV. The company-reported discount was 50% at 30 Sep. Part of that discount is rational: tax on dividends passing through, roughly 3% of BHIL is circular via Bajaj Auto, and there is no route to unlock value. No buyback or restructuring has been announced. BNL at market (51% = ₹7,363 Cr at the 7 Dec close) matches its look-through value (₹7,258 Cr) within 1.4%.

**Three scenarios (3 years). Primary: SOTP. Target = ratio × (9.908 × BAL target + 63.425 × BFS target) ÷ 11.129 Cr shares.** The BAL and BFS targets come from this repo's 20 Dec 2026 checklists. Insurers, debt and other assets sit inside the ratio, as they do in the history.

| Scenario | Bajaj Auto 3-yr | Bajaj Finserv 3-yr | Ratio | Target | vs ₹11,838 | Per year |
|---|---|---|---|---|---|---|
| Bull | ₹19,323 (16%, 30x) | ₹3,501 (18%, 32x) | 0.68 (FY25 high) | **₹25,117** | +112% | +28.5% |
| Base | ₹13,914 (12%, 24x) | ₹2,565 (14%, 26x) | 0.60 (today, held) | **₹16,133** | +36% | **+10.9%** (+1.22% div = **12.1%**) |
| Bear | ₹8,121 (5%, 17x) | ₹1,550 (7%, 19x) | 0.375 (FY21 low) | **₹6,024** | **−49%** | −20.2% |

- **Sensitivity (all `calc`):** base at the FY21–26 median ratio (0.51) gives ₹13,800 = 5.2%/yr + 1.2% = **6.5%** (FAIL band). Base at the 30 Sep ratio (0.55) gives 8.0% + 1.2% = 9.2%. Today's ratio is in the upper half of its 6-year range, so the base leans optimistic on the discount.
- **Cross-check, EPS × PE** (`three-scenario`, underlying TTM EPS ₹782.15 (est.)): bull 16%/17x → ₹20,755. Base 13%/14x → ₹15,800 (**10.1%/yr**). Bear 5%/10.2x (band p10) → ₹9,236 (−22%). The base growth of 13% is the value-weighted mix of the BAL (12%) and BFS (14%) bases. 14x is close to the band median of 13.2x.
- **Anchors:** the bear is absolute: both holdings at their own checklist bears plus the widest discount seen (FY21). The bull needs both holdings at their bull cases and the record-narrow FY25 discount at once. That is a ceiling, not a forecast.
- **Entry for 12%/yr:** ₹16,133 ÷ 1.12³ = **₹11,483 (est.)**, price-only. Today's price is 3.1% above it.
- **Would you add if it halved?** At ~₹5,900 the stock would be ~0.27x NAV, below the FY21 low ratio. Yes, unless the fall came from a Bajaj Finance credit event.

★3: on the hurdle, not below it. The discount is wide in absolute terms but narrower than its own median.

## Gate 6 — Discipline

Not scored. The stock is +8.2% over 1 year and −8.2% from its 52-week high (₹12,899). It rose 35% from the Mar 2026 low as the discount narrowed from 0.45x to 0.54x NAV. Part of the recent return is re-rating, not compounding; buying here assumes the re-rating holds.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% or rising | ✅ Clear on pledge: 0.00% in every quarter Dec 2023–Sep 2026 (334 shares of one individual). ⚪ **Grey: not verified for NDUs/other encumbrance.** Trendlyne shows no NDU field, and the Sep 2026 exchange SHP was not read | Trendlyne SHP Sep 2026; Arthneeti |
| Auditor resigned / qualified opinion | ⚪ **Contested:** Q1 FY26 consolidated limited review **modified** (6 Aug 2025). Q1 and Q2 FY27 reviews unmodified. FY26 standalone audit unmodified. FY26 consolidated declared "unmodified" in iXBRL; report text not read. Auditor rotation in FY26 (predecessor firm replaced), not a mid-term resignation as far as seen | Q1/Q2 FY27 review reports; NSE iXBRL 7 May 2026; IIFL (standalone report) |
| Cash conversion | N/A (holdco, financial track). 5-yr (FY22–26) consolidated OCF ₹8,102 Cr vs PAT ₹32,852 Cr (Screener, incl. minorities) reflects equity-method accounting, not weak cash | Screener |
| Related-party / group money | ⚪ Grey: related-party note not read. The insurer stake purchase alongside promoter entities was an arm's-length buy from Allianz (no pricing evidence read) | — |
| SEBI / ED / SFIO action | ✅ None found in searches (not a direct SEBI order search) | — |
| GSM / ASM | ✅ ₹88.2 Cr average daily turnover, EQ series, Nifty 100 member | `india_data.py quote` |
| Dilution | ✅ Clear: 11.129 Cr shares unchanged since FY15 | Screener; filings |
| ⚠️ Promoter −10 pp in 3 yrs | ✅ Clear: 51.46% flat for 8 quarters | Screener |
| ⚠️ Contingents / standalone vs consolidated gap | ✅ Disputed income tax ₹235.87 Cr (standalone AR), small against ~₹73,800 Cr owners' equity. The standalone vs consolidated gap is explained by equity accounting | IIFL auditor's report; Screener |

---

## Key risks

1. **Discount reversion:** today's 0.60x (vs the BAL + BFS stakes) is above the 0.51 median. Reverting to the median takes the base to 6.5%/yr, and the FY21 low takes the bear to −49%.
2. **Bajaj Finance credit cycle:** BFS is ~49% of NAV, and BFS's own base case is 11.3%/yr.
3. **Bajaj Auto/KTM:** the KTM consolidation produced qualified quarterly audit reports at Bajaj Auto. The same issue likely caused BHIL's Q1 FY26 modified review (est.).
4. **Insurer stakes unlisted:** ~₹20,700 Cr (est.) valued at the company's own fair value; no listed peer check was done.
5. **Regulatory:** the unregistered-CIC re-categorisation is pending with the RBI, and the company has already realigned its portfolio for it.

---

## Mirror test

> "I'm buying Bajaj Holdings & Investment at ₹11,838 because:
> 1. It's a debt-free holdco for 37% of Bajaj Auto, 41% of Bajaj Finserv and 18% of each Bajaj insurer; I understand it.
> 2. Its moat is borrowed: Bajaj Finance's franchise (widening) and Bajaj Auto's exports (contested by EV).
> 3. Management is a passive family holdco. One modified quarterly review in FY26; insurer stakes co-bought with promoter entities.
> 4. The price is 0.54x NAV but 3% above the ₹11,483 (est.) entry for 12%/yr, and the discount is narrower than its median.
> 5. If I'm wrong, the downside is ~49% (both holdings at bear and the FY21 discount)."

**Completable, but lines 3 and 4 carry open items. Grey.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Bajaj Holdings & Investment | ❓ Grey | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | Debt-free Bajaj holdco at 0.54x NAV and 14.2x EPS. Base 12.1%/yr sits on the hurdle and needs today's narrower discount to hold; auditor item contested (modified Q1 FY26 consolidated review). |

**Gaps to close before acting:** read the FY26 consolidated auditor's report and the Q1 FY26 modification basis; read the Sep 2026 SHP encumbrance columns (NDUs); check the related-party note on the insurer purchase; fair-value insurer stakes against listed peers.

> "Price is what you pay; value is what you get." — Warren Buffett. Here the value is ₹21,836 of NAV per share (est.) and the price is ₹11,838, but at that price the ~12%/yr base return depends on the discount staying where it is.

---

## Sources

- Screener.in, BAJAJHLDNG consolidated: https://www.screener.in/company/BAJAJHLDNG/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:BAJAJHLDNG statistics: https://stockanalysis.com/quote/nse/BAJAJHLDNG/statistics/ (updated 20 Dec 2026)
- Q1 FY27 results, review reports and press release (31 Jul 2026): https://nsearchives.nseindia.com/corporate/BAJAJHLDNG_31072026154326_BHILOUTCOMEBSENSE.pdf
- Q2 FY27 results, review reports and press release (3 Nov 2026): https://nsearchives.nseindia.com/corporate/BAJAJHLDNG_03112026165942_BM_intimation_signed_BHIL.pdf
- NSE iXBRL FY26 results (7 May 2026), consolidated and standalone: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_NBFC_INDAS_156070_07052026183935_iXBRL_WEB.html · https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_NBFC_INDAS_156069_07052026183927_iXBRL_WEB.html
- FY26 standalone auditor's report (IIFL): https://www.indiainfoline.com/company/bajaj-holdings-investment-ltd/reports/auditors-report
- Trendlyne shareholding, Sep 2026: https://trendlyne.com/equity/share-holding/149/BAJAJHLDNG/latest/bajaj-holdings-investment-ltd
- Cofacto Q2 FY27 analysis: https://compoundingai.in/market-news/bajajhldng-q2-fy27-results-analysis
- Dividend: https://www.businesstoday.in/markets/stocks/story/dividend-alert-rs-130-per-share-by-bajaj-group-company-in-q4-results-do-you-own-530680-2026-05-10
- BFS block-deal purchase: https://www.angelone.in/news/stocks/bajaj-holdings-share-price-in-focus-as-company-acquires-over-20-9-lakh-bajaj-finserv-shares-for-370-53-crore-via-block-deal
- Local NSE price store: `tools/india_data.py quote / history / pe-band / marketcap BAJAJHLDNG`; FY-end and 30 Sep closes for BAJAJ-AUTO, BAJAJFINSV, MAHSCOOTER via `tools/india_prices.py` (data to 18 Dec 2026; MAHSCOOTER to 7 Dec)
- This repo: reports/Bajaj-Auto/Bajaj-Auto-checklist-20261220.md, reports/Bajaj-Finserv/Bajaj-Finserv-checklist-20261220.md (base/bear/bull targets; Bajaj Auto 27.48 Cr and BFS 160.21 Cr share counts)
