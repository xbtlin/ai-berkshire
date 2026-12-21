# HDB Financial Services — Buffett Pre-Purchase Checklist

**Ticker:** NSE: HDBFS (BSE 544429) · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, filed 14 Oct 2026; Q3 FY27 not due until mid-Feb 2027) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr) unless stated. Figures are **standalone**: Screener's consolidated page stops at Mar 2025 (and shows a stale 19.5x PE); the standalone page is current to Sep 2026, so every current number here is standalone. FY = April–March. Track: **financial (diversified NBFC, RBI upper layer, HDFC Bank subsidiary)**. FCF, gross margin and the OCF/PAT veto do not apply.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY — price is cheap, but ROE ~14% is below the 15% bar and the encumbrance check is contested

- **Base case:** 14% EPS growth, 20x exit → ₹1,056 in 3 years = **26.8%/yr price CAGR + 0.77% dividend yield = 27.6%/yr**. That figure is mostly re-rating (14.5x → 20x). **At a flat 14.5x multiple the return is 14.0% + 0.77% = 14.8%/yr**, and the verdict is argued on that row. Price for ~12%/yr to the base target: **₹752 (est.)**.
- **Why not PASS:** (1) ROE is **13.8% TTM (TTM PAT ÷ avg of Mar-26/Sep-26 equity, computed) / 14.4% Q2 FY27 annualised / 14% FY26**, below the 15% "good business" bar; L&T Finance and Bajaj Housing Finance (both 21 Dec) were held at GREY for the same reason. (2) Credit cost runs at **~2.3–2.5%** in a normal year and hit **~5% in FY21** (CRISIL), when ROE fell to 5%; the business is cyclical. (3) Trendlyne shows **100% of promoter shares "locked"** (Sep 2026, same count as Sep 2025, so possibly stale). This is read as a lock-in (inferred; Trendlyne does not define it), with no evidence it secures borrowing (pledge 0%). The official SHP was not read, so the encumbrance check is **contested** (GREY at most). Precedent is split: ABCAPITAL/APLAPOLLO used contested, ABSLAMC/ANTHEM treated IPO lock-ins as no veto.
- **Why not FAIL:** no veto fires (encumbrance contested, not fired). Pledge is 0% for all six quarters since listing, the FY26 audit opinion is unmodified, and the share count rose 5% in 3 years. The price is 14.5x TTM / 1.94x book, the 6th percentile of a short band and **30% below the ₹740 IPO price**. If EPS growth falls to 10% at a flat multiple, the return is 10.0% + 0.77%, which is still the GREY band.

---

## Information richness: Grade B

Listed 2 Jul 2025, so there are only 364 trading sessions. Quarterly decks and transcripts are on NSE. Asset-quality, NIM and CRAR figures come from secondary summaries of the Q2 FY27 call (compoundingai.in), not from the deck itself. The FY21–FY23 history comes from a CRISIL rating rationale (Dec 2023) via a search summary.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in (standalone) | stockanalysis.com | Check |
|---|---|---|---|---|
| Share price | ₹517.85 (18 Dec, NSE bhavcopy) | ₹512 (21 Dec) | ₹512.00 (21 Dec) | ✅ date difference |
| Shares outstanding | 83.09 Cr | equity capital ₹831 Cr / FV ₹10 = 83.1 Cr | 830.92M | ✅ Trendlyne: 615,461,535 ÷ 74.08% = 830.8M |
| Market cap | ₹43,029 Cr (at ₹517.85) | ₹42,519 Cr (at ₹512) | ₹42,543 Cr | ✅ 1.2% = price date (`india_data.py marketcap`) |
| TTM PAT (Q3 FY26–Q2 FY27) | ₹2,960 Cr (644+751+785+780) | ₹2,960 Cr | ₹2,960 Cr | ✅ 0.0% |
| TTM EPS | ₹35.65 | sum of quarters | ₹35.59 | ✅ 0.2% |
| FY26 revenue / PAT | ₹18,431 / ₹2,544 Cr | ✅ | — | FPJ ₹25,438M, Whalesbook ₹2,544 Cr ✅ |
| Net worth (Sep 2026) | ₹22,153 Cr; BVPS ₹266.6 | 831 + 21,322; page shows ₹267 | — | ✅ computed |
| Revenue (definition) | Screener TTM ₹19,362 Cr gross | — | ₹9,626 Cr (net of interest) | definitional gap, not an error |
| Dividend | ₹4.00 TTM (FY26 final ₹2 + FY27 interim ₹2); yield 0.77% | yield 0.78%; payout 13% FY26 | ₹4.00, 0.78% | ✅ |
| Promoter (HDFC Bank) | 74.08%; **0% pledged**; Trendlyne "locked" 100% of promoter shares | 74.08% | — | Trendlyne Sep-26 |

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** it borrows at **~7.04%** (Q2 FY27; ~43% bank loans, the rest market borrowings (mix not verified); AAA via HDFC Bank parentage, rating not re-verified this session) and lends at high yields across three books: enterprise lending (LAP, business loans, gold), asset finance (CV, CE, tractors, used vehicles) and consumer finance (durables, auto, personal loans). **NIM 8.23%**, cost/income 39.3%, credit cost ~2.3%. **73.9% of the book is secured** (Q2 FY27).
- **BPO segment:** it also runs a collections and sales-support BPO (understood to serve mainly HDFC Bank, not verified this session). Q2 FY27 BPO revenue was ₹297 Cr (−7.2% YoY) and PBT ₹17.9 Cr (vs ₹28.8 Cr), about 5.9% of revenue and ~1.7% of PBT (`calc`). The segment is immaterial to value and shrinking (Trendlyne results post).
- **In 10 years:** almost certainly still a mass-market secured and unsecured lender to India's self-employed and lower-middle-income borrowers. It has 24.8M customers and 1.65 lakh dealer touchpoints.
- **Key variables:** credit cost through the cycle (CV and unsecured), spread vs rising rates (25 bp repo hike on 7 Oct 2026; management sees 50–100 bp more as possible), the IRDAI consultation on insurance-commission fee income (₹455 Cr baseline, ~0.3% of assets, ~12% of a 2.42% ROA, `calc`), and HDFC Bank's funding and brand support.
- **Why not 5:** this is a cyclical, multi-product lender to riskier borrowers, and the FY21 losses show how fast earnings can collapse.

## Gate 2 — Is it a good business? (lender metrics) ★★★☆☆

| Metric | HDBFS | Standard | Pass? | Source |
|---|---|---|---|---|
| ROE | FY21 5% · FY22 11% · FY23 19% · FY24 20% · FY25 15% · FY26 14%; TTM **13.8%** (TTM PAT ÷ avg Mar-26/Sep-26 equity, computed); Q2 FY27 14.4% | >15% | ❌ currently; 5-yr avg 16% | Screener; compoundingai |
| ROA | 2.42% annualised Q2 FY27; guide "2.5%+" | >2% NBFC | ✅ | compoundingai (secondary) |
| GNPA / NNPA | **2.43%** (Sep 2026) vs 2.81% (Sep 2025); NNPA 1.04% (Jun 2026) | <3% / <1.5% | ✅ improving | compoundingai; Screener |
| Provision coverage | 55% | >50% | ✅ thin | compoundingai |
| Credit cost | Q2 FY27 2.37%; FY27 guide ~2.3%; FY26 2.50%; FY25 2.14% | <2% for this mix | ⚠️ high | search summaries of Q4 FY26 deck (secondary) |
| NIM | 8.23% (Q2 FY27) vs 7.95% a year ago; guide 8.2%+ | stable | ✅ | compoundingai |
| CRAR | **21.37%** (Sep 2026) | >15% | ✅ | compoundingai |
| Leverage (assets/equity) | 5.9x (Sep 2026, computed) | — | moderate | Screener |
| Growth | AUM ₹1,24,638 Cr, **+11.6% YoY**; disbursements +18.7%; guided 17–18% by Q4 FY27 | — | ⚠️ below guidance so far | Upstox; compoundingai |

**Credit cost history (COVID and after):** CRISIL (Dec 2023 rationale, via search summary) puts credit cost at **~5% FY21, 4.0% FY22, 2.0% FY23, 1.5% H1 FY24**, and GS3 at **4.5% (Mar 2021) → 4.99% (Mar 2022) → 2.73% (Mar 2023) → 2.38% (Sep 2023)**. PAT fell to ₹391 Cr in FY21 (Screener). After the FY23–24 trough, credit cost rose again to 2.14% (FY25) and 2.50% (FY26). Q1 FY26 credit cost was +62% YoY (Business Standard), with stress attributed (task premise plus the Q2 FY27 call summary's Stage 2 and used-vehicle comments) to **CV/used vehicles and unsecured**. FY24 full-year credit cost was not found. Since then credit cost has eased (2.35% Q4 FY26 → 2.32% Q1 → 2.37% Q2 FY27), and that drove the +34% YoY PAT. **On the other hand:** Q2 FY27 Stage 2 built up more than in Q2 of either of the previous two years, mainly in CV and CE. Management expects it to revert in Q3. Unsecured growth was flat QoQ, a deliberate slowdown.

**Track record (Screener EPS):** ₹24.62 (FY23) → ₹30.92 (FY24) → ₹27.34 (FY25) → ₹30.64 (FY26) → ₹35.65 TTM. FY24-to-TTM growth is only ~6%/yr, because FY25–26 absorbed the credit-cost upswing. Operating cash flow is negative most years, which is normal for a growing lender.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Cost of funds / parentage | **Yes** | CoF 7.04% vs NIM 8.23%; HDFC brand and AAA access | Stable |
| Distribution / scale | Yes | 1.65 lakh dealer points (+10%), 24.8M customers, phygital branch network | Widening slowly |
| Underwriting / collections | Partial | GS3 back to 2.4% after 5% in FY22; AI bot handles >1 in 5 early-bucket calls; >95% of collections through bank channels | Untested since COVID |
| Switching costs | Weak | Small-ticket loans; customers re-shop | — |
| Network effects | No | — | — |

**If a competitor got ₹10,000 Cr:** it could not quickly copy 1.65 lakh dealer relationships plus HDFC-grade funding. But Bajaj Finance, Shriram, Chola, TVS Credit, Tata Capital and HDFC Bank itself compete in each product line. **On the other hand:** the RBI dropped its proposed bank/NBFC "overlap" restriction (final guidelines, Oct 2025, per Business Standard; one copy is restamped Mar 2026), which removed the risk that HDB would be forced out of products HDFC Bank also sells.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Mixed: AUM +11.6% vs a 17–18% exit-rate aim; NIM and credit cost are inside guidance (8.2%+ / ~2.3%) |
| Capital allocation | 8–13% dividend payout; the rest is retained. The IPO (Jun 2025, ₹740/share) was mostly an HDFC Bank OFS (~₹10,000 Cr) plus a fresh issue. Share count +5% in 3 years (79.1 → 83.1 Cr) |
| Auditor | **FY26 opinion unmodified** (joint statutory auditors; board outcome 15 Apr 2026, via search summary). Auditor names, FY24/FY25 opinions and the full report not read: Grey. A same-day revision corrected a **clerical error in the FY25 cash-flow comparatives** (FPJ). Minor, but noted |
| Alignment | Professional managers under a bank parent; HDFC Bank's interest (a well-run subsidiary) broadly matches minorities'. BPO and funding arrangements with HDFC Bank are related-party flows; amounts not read (Grey) |
| HDFC Bank stake | Fell from 94.36% to 74.19% at the IPO. **No plan to cut it further was found.** 74.08% already meets the 25% minimum-public-shareholding rule, and the RBI's dropped overlap rule removes the forced-divestment risk. The RBI upper-layer listing requirement that drove the IPO is not verified this session |
| Runs without the CEO? | Yes; process-driven bank-subsidiary model. CEO tenure and succession not verified this session |

## Gate 5 — Margin of safety ★★★★☆

| Metric | Value | History |
|---|---|---|
| PE, TTM reported | **14.5x** (₹517.85 ÷ ₹35.65); stockanalysis 14.39x | — |
| PE, band basis (FY26 EPS ₹30.64) | 16.9x | **6th percentile** of the 364-session band (min 16.3x · p25 21.8x · median **24.2x** · max 31.6x). FY25-EPS window (IPO year) median 27.3x; FY26-EPS window median 21.8x (`india_data.py pe-band`, Screener EPS). The band is too short for a robust percentile |
| Forward PE | 12.6x (stockanalysis) | — |
| P/B | **1.94x** (BVPS ₹266.6) | IPO at ₹740 ≈ 27.1x FY25 EPS; today is 30.0% below the IPO price |
| Dividend yield | 0.77% | — |

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹35.65 TTM):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹517.85 | Per year (price) |
|---|---|---|---|---|---|---|
| Bull | 18% | 24x | ₹58.57 | ₹1,405.8 | +171% | +39.5% |
| Base | 14% | 20x | ₹52.82 | ₹1,056.3 | +104% | **+26.8%** (+0.77% div = 27.6%) |
| Bear | 3% | 11x | ₹38.96 | ₹428.5 | −17% | −6.1% |

- **Growth anchor (absolute):** book compounds ~12.6%/yr (ROE ~14.4% × ~87% retention). Lifting ROE from 14.4% to ~15.5% (ROA toward the guided 2.5%+ as credit cost eases) gives **15.4%/yr** EPS (`calc`). The base is shaded to **14%** for three reasons: AUM is growing only 11.6%, the IRDAI fee-income risk is open, and FY24-to-TTM EPS growth was just ~6%/yr. The bull case (18%) needs the guided 17–18% AUM growth plus ROE ~16%; CRAR of 21.4% at 5.9x leverage can fund that without new equity (est.).
- **Exit multiple: base 20x, departing from the 24.2x band median, for stated reasons.** (1) The band has only 364 sessions and opens with the IPO year (FY25-EPS window median 27.3x); the multiple has fallen in every window. (2) Both band denominators (FY25 ₹27.34, FY26 ₹30.64) sit below FY24's ₹30.92, so band PEs are inflated by depressed earnings. (3) The latest window's median (21.8x on FY26 EPS ₹30.64) restated to the mid-window TTM EPS (₹33.27, Q2 FY26–Q1 FY27 Screener quarters) is **20.1x** (`calc`). (4) Peer lender checklists used L&T Finance 20x (ROE ~13%, 21 Dec), Bajaj Housing 22x (ROE ~13%, 21 Dec), Sundaram 23.5x (ROE ~17%, 21 Dec) and Bajaj Finance 28x (ROE ~20%, report dated 20 Dec). 20x is in line for a ~14–15% ROE lender. **But 20x is not conservative:** it is a ~38% re-rating from 14.5x and implies **~2.78x year-3 book** vs 1.94x today (`calc`).
- **Return split:** at 14% growth, EPS alone gives 14.0%/yr and the move from 14.5x to 20x adds the rest of the 26.8%. The verdict is argued on the **flat-multiple row: 14.0% + 0.77% = 14.8%/yr**.
- **Bear anchor (absolute):** credit cost back to ~3–3.5% (a CV/unsecured downturn, still milder than FY21's ~5%). EPS grows 3%/yr, book ~8%/yr (ROE ~10% × retention, est.), and the exit is 11x ≈ **1.28x year-3 book** (`calc`), near the FY21–22 trough area for retail NBFCs (not verified for HDB, which was unlisted). A full FY21 repeat (ROE 5%) would be worse for a year or two.

**Sensitivity (3-yr price CAGR, `calc`; add 0.77% dividend yield):**

| EPS growth \ exit PE | 12x | 14.5x (flat) | 16x | 20x (base) | 24.2x (band median) |
|---|---|---|---|---|---|
| 10% | 3.2% | 10.0% | — | 22.4% | — |
| 14% (base) | 7.0% | **14.0%** | 17.7% | 26.8% | 35.1% |
| 17% | 9.8% | 17.0% | — | 30.2% | — |

- **Break-even exit PE at 14% growth:** 13.8x for 12%/yr, 12.4x for 8%/yr (`calc`). Today's 14.5x is above both, so a de-rating of ~5–15% still clears 8–12%.
- **Entry for ~12%/yr to the base target:** ₹1,056.3 ÷ 1.12³ = **₹752 (est.)**, 45% above today.
- **Would you add if it halved?** At ~₹260 it would trade at ~1x book. Yes, unless the fall came with a FY21-style credit event.

## Gate 6 — Discipline

Not scored. `report_audit.py` not run. The stock is −35% from its 52-week high and −30.7% over 1 year, even though PAT is +34% YoY. The cause of the de-rating (post-IPO supply, sector multiples, HDFC Bank's own slide) was not established this session. This is not a FOMO setup. The risk is the opposite: anchoring on the ₹740 IPO price.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge / encumbrance >25% (incl. NDU) or rising | ⚠️ **Contested**: 0% pledged in all 6 quarters since listing (not 8). Trendlyne shows 615,461,535 shares (100% of promoter holding) "locked" in Sep 2025 and Sep 2026. Trendlyne does not define it; read as a lock-in (inferred), no evidence it secures borrowing, so contested, not fired (brief ruling; ABCAPITAL/APLAPOLLO contested vs ABSLAMC/ANTHEM null for IPO lock-ins). Official Sep-26 SHP encumbrance/NDU columns not read | Trendlyne (aggregator) |
| Auditor resigned / qualified opinion | ✅ FY26 annual opinion unmodified (board outcome 15 Apr 2026). FY24–FY25 opinions and auditor names not read: Grey | search summary of NSE filing |
| Cash conversion (OCF/PAT) | N/A for lenders (brief rule) | — |
| Material related-party / group lending | ⚪ Grey: HDFC Bank funding lines, BPO revenue and distribution arrangements are related-party; amounts not read | — |
| SEBI / ED / SFIO / CBI action | ⚪ Grey: no dedicated search; none surfaced in this run | — |
| GSM list | ⚪ Grey: not checked directly (₹43,000 Cr cap, EQ series, ₹26.9 Cr daily turnover make it unlikely) | `india_data.py quote` |
| Dilution (>25% in 3 years) | ✅ Clear: 79.1 Cr (FY23) → 83.1 Cr shares (+5%), from the IPO fresh issue and ESOPs | Screener |
| ⚠️ Promoter holding down >10 pp in 3 years | Fell from 94.36% to 74.19% at the IPO (an OFS by the parent at listing: a stated reason; RBI upper-layer listing rule not verified this session). Flat at ~74.1% since | Business Standard; Screener |
| ⚠️ Standalone vs consolidated gap | Screener's consolidated series stops at FY25; FY25 PAT is identical (₹2,176 Cr) in both. No material subsidiaries found | Screener |

---

## Key risks

1. **Credit cycle:** a ~2.3–2.5% normal credit cost leaves little room. FY21 showed ~5% credit cost and 5% ROE. The Q2 FY27 Stage 2 build-up in CV/CE comes as rates are rising.
2. **ROE stuck at ~14%:** without ROA reaching 2.5%+, the business compounds near its cost of equity and the re-rating in the base case will not come.
3. **Fee-income regulation:** the IRDAI consultation threatens ~₹455 Cr of insurance fee income (~0.3% of ROA, roughly a tenth of ROA).
4. **Growth below guidance:** AUM +11.6% vs the 17–18% aim; disbursements must keep accelerating.
5. **Parent dependence:** funding cost, brand and BPO revenue all lean on HDFC Bank. Any change in HDFC Bank's strategy toward HDB would affect all three.

## Mirror test — ❌ Not passed (as a PASS)

> "I buy HDB Financial at ₹518 because: (1) it is a secured-heavy, high-NIM retail lender I understand; (2) its moat is HDFC funding plus 1.65 lakh dealer points, stable, not widening; (3) management delivers on margins and credit cost but not yet on growth; (4) at 14.5x / 1.94x book it is ~30% below the IPO price and needs no re-rating for ~14.8%/yr; (5) if I am wrong, the bear case is −6%/yr. A FY21 repeat would be worse, and ROE of 14% does not cushion it."

Sentence 2 is weak and sentence 5 depends on the credit cycle. The price is attractive; the business quality is merely adequate.

> Buffett: "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." HDB today looks like a fair company at a good price.

## Conclusion

**❓ GREY.** No veto fires: pledge is 0%, and the 100% promoter "locked" row (read as a lock-in, inferred; no evidence it secures borrowing) makes that check contested. The price is low: 14.5x TTM and 1.94x book give **14.8%/yr at a flat multiple** and **27.6%/yr in the base case (26.8% price + 0.77% dividend)**. The verdict is held below PASS by ROE of ~14% (under 15%), a demonstrated FY21 credit-cost spike to ~5%, and unread primary filings (SHP encumbrance columns, related parties, earlier audit opinions). To move to PASS: ROA sustained at ≥2.5% (ROE ≥15.5%) through a Stage 2 normalisation in Q3–Q4 FY27, and an official SHP confirming no encumbrance beyond a statutory lock-in.

*Sources (fetched 21 Dec 2026): Screener.in standalone and consolidated pages; stockanalysis.com HDBFS quote; Trendlyne shareholding (Sep 2026); compoundingai.in Q2 FY27 earnings-call summary; search summaries of Business Today, Upstox, Business Standard, CRISIL (Dec 2023), FPJ, Trendlyne results post; local NSE bhavcopy store (`india_data.py`).*
