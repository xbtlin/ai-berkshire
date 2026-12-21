# Bandhan Bank — Buffett Pre-Purchase Checklist

**Ticker:** NSE: BANDHANBNK · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, results filed 28 Oct 2026) · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr) unless stated. FY = April–March. Track: financial (private bank, microfinance origin). Screener's tables are taken from its `/consolidated/` URL but the fetch labelled the quarterly table "standalone"; FY26 profit (₹1,224 Cr) matches the bank's own release, so the gap is treated as immaterial (not verified).

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY ZONE (no veto; the base case returns ~11.8%/yr, below the 12% hurdle, and the business is weak)

- **No red flag fires.** FY26 audit opinion is clean (joint auditors V. Sankar Aiyar & Co. and V. Singhi & Associates, no emphasis of matter). Promoter pledge shows nothing, but encumbrance/NDU is **not verified**.
- **Earnings are recovering from a trough.** TTM PAT is ₹1,864 Cr (EPS ₹11.57), against ₹2,745 Cr in FY25 and ₹1,224 Cr in FY26. Q2 FY27 PAT was ₹622 Cr, 5.5x a year earlier, because provisions fell 38%.
- **Valuation:** 13.3x TTM, 10.0x Q2-annualised, 20.3x FY26 EPS. **P/B is 0.95x** (book ₹162.3). The dividend yield is 0.97%.
- **Base case:** ₹210 in 3 years, which is **10.8%/yr in price plus a 0.97% dividend = ~11.8%/yr**. Under the brief's rule that caps the verdict at GREY. The **price-only entry for 12%/yr is ~₹150 (est.)**, about 3% below ₹154.38.
- **Why not better:** the 5-yr average ROE is ~8%. The microfinance book has had four stress episodes in ten years. GNPA fell from 5.0% to 3.3% in Q3 FY26 mainly through a ₹6,800 Cr+ sale to ARCs, not through organic healing. A promoter sell-down to 26% by 2030 is an overhang.

---

## Information richness: Grade A−

Listed in 2018, with quarterly filings and broker coverage. NIM, ROA guidance and ECL impact come from concall summaries (Sovrenn), not the investor presentation (not read). Consensus-trap warning: "cheap at book, ROA heading back to 1.6%" is the bull narrative, and management has missed recovery guidance before (FY25 to FY26 profit fell 55%).

---

## Core data (two sources, cross-checked)

| Metric (₹ Cr unless stated) | Value | Screener.in | stockanalysis / Zerodha | Check |
|---|---|---|---|---|
| Price (18 Dec 2026) | ₹154.38 | top ratios blank in fetch | ₹154 (Zerodha) · ₹152.40 (stockanalysis, 21 Dec intraday) | ✅ NSE bhavcopy (local store) |
| Shares outstanding | 161.1 Cr | equity capital ₹1,611 Cr ÷ FV ₹10 (FY26 PAT ÷ EPS ≈ 161.1 Cr) | 1.61B | ✅ |
| Market cap | ₹24,871 Cr | — | ₹24,553 Cr (at ₹152.40) · ₹24,812 Cr (Zerodha) | ✅ 1.29% gap is the 21 Dec intraday price (`india_data.py marketcap`) |
| TTM net profit | ₹1,864 | sum of 4 qtrs: 206+534+502+622 | 1,863 | ✅ 0.03% gap (`cross-validate`) |
| TTM EPS | ₹11.57 | 1.28+3.32+3.11+3.86 | 11.56 | ✅ |
| FY26 / FY25 net profit | ₹1,224 / ₹2,745 (EPS 7.60 / 17.04) | ✓ | FY26 ₹1,224 (bank release via Investywise) | ✅ |
| Book value / share | ₹162.3 (Sep-26: equity ₹1,611 + reserves ₹24,531) | ✓ | P/B 0.94 (Zerodha) | ✅ |
| Dividend (FY26) | ₹1.50 · yield 0.97% | — | ₹1.50, ex-date 17 Aug 2026 | ✅ |
| Stage-1 (Yahoo) | avg ROE 9%, PE last FY 20.3x, mcap ₹24,873 Cr | — | — | ✅ consistent; profit CAGR −18% reflects the FY25→FY26 fall |

**Share history:** NSE's action list shows no split or bonus since the March 2018 listing, so the PE band needs no adjustment. Equity capital went from ₹1,193 Cr to ₹1,610 Cr in FY20 through a share issue and has been flat since; FY19 EPS sits on a smaller share base.

---

## Gate 1 — Circle of competence ★★★☆☆

- **How it makes money:** it takes ₹1.73 lakh Cr of deposits (72.7% retail) and lends ₹1.58 lakh Cr, of which 57.3% is now secured (housing, wholesale, retail). The rest is mainly unsecured group micro-loans (EEB) in East and North-East India. NIM is ~6.1%.
- **In 10 years:** very likely still a mass-market bank, with a smaller microfinance share.
- **Key variables:** microfinance credit cycles (floods, state MFI laws, loan-waiver politics, over-leverage), how fast secured lending scales, and deposit cost.
- **Why only 3 stars:** microfinance losses are lumpy and political. Profit has swung from ₹3,024 Cr (FY20) to ₹126 Cr (FY22) and from ₹2,745 Cr (FY25) to ₹1,224 Cr (FY26). That is hard to forecast.

## Gate 2 — Is it a good business? (lender metrics) ★★☆☆☆

| Metric (Q2 FY27 unless stated) | Bandhan Bank | Standard | Pass? |
|---|---|---|---|
| ROE (Screener) | FY22 1% · FY23 12% · FY24 11% · FY25 12% · FY26 5% → **5-yr avg ~8%** · TTM 7.2% (calc) | >15% good | ❌ |
| ROA | TTM 0.88% · Q2 annualised 1.17% (calc on total assets); guidance 1.6% for Q4 FY27 (Sovrenn) | ≥1% ok | ⚠️ recovering, unproven |
| GNPA / NNPA | 3.11% / 0.92% (5.02% / ~1.4% a year ago) | <3% / <1% | ⚠️ but the drop came via an ARC sale (below) |
| Provision coverage | 71.2% · 74.3% incl. SRs · 86.7% incl. write-offs | >70% | ✅ |
| Credit cost | **1.8%** (3.4% a year ago) (BusinessToday); provisions ₹718 Cr in the quarter | <1% | ❌ still high |
| Slippages vs recoveries | ₹1,130 Cr fresh (Q1 ₹1,080 Cr) vs ₹480 Cr recoveries/upgrades | falling | ❌ not falling |
| NIM | ~6.1% (Q1 6.2%; guidance 6.1–6.2%) | high | ✅ (the reward for unsecured risk) |
| CASA | 26.7%, down 125 bp YoY | >35% strong | ❌ |
| CRAR / Tier 1 | 18.3% / 17.7% | Tier 1 >13% | ✅ |
| Loans vs deposits growth | 13.1% vs 9.2% | balanced | ⚠️ |

**GNPA check:** in Q3 FY26 the bank sold ₹6,800 Cr+ of NPAs and written-off unsecured EEB/ABG loans to ARCIL and Phoenix ARC, retaining ~47–62% of the security receipts (Business Standard, Angel One, Q3 call). GNPA fell from 5.0% to 3.3% in that quarter. Since then it has been flat at 3.1–3.3%, and slippages (₹1,130 Cr) are still more than twice recoveries.

**On the other hand:** capital is ample (Tier 1 17.7%), NIM is among the highest of any Indian bank, and the secured share keeps rising (+237 bp YoY). If credit cost normalises to ~1.2–1.5%, ROA of 1.3–1.6% is arithmetically possible. That is an outcome to observe, not to assume.

## Gate 3 — Moat ★★☆☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Cost/reach in micro-lending | Yes | 6,415 outlets in 35 states/UTs; deep East/North-East presence; NIM ~6.1% | Stable, but the reach is concentrated where the stress keeps recurring |
| Low-cost funding | Weak | CASA 26.7%, falling | Narrowing |
| Brand/trust | Moderate | 72.7% retail deposits | Stable |
| Switching costs / network | Weak | group loans are a commodity; MFIs and SFBs compete for the same borrower | — |
| Technology | No | — | — |

**If a rival got ₹1 lakh Cr:** it could not quickly copy the rural field network. **On the other hand:** that network has not protected returns. Four stress episodes (demonetisation, Assam 2020–21, COVID, 2024–25 MFI over-leverage) took ROE to 1–5% twice in five years.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Q2 FY27 PAT ₹622 Cr is the best since Q2 FY25 (₹937 Cr). The ROA target of 1.6% by Q4 FY27 is not yet met (1.17% in Q2, calc) |
| Capital allocation | No equity raise since FY20; payout ~20% (FY26). Diversification into housing and wholesale is under way; home-loan growth was disrupted by the HSC-to-branch transition (CEO on the Q2 call) |
| Leadership | MD&CEO Partha Pratim Sengupta (Business Standard, 2026). Founder C.S. Ghosh chairs the promoter entity BFSL |
| Promoter alignment | Promoter (Bandhan Financial Holdings) is 37.00%, down from 40.92% (Jun-25). RBI licensing requires 26% by 2030 (search snippet; source page 403). BFSL is exploring a 25–32% stake sale at its own level (Jefferies mandate; IHC/FAB talks reported Oct 2026, no deal). Ghosh: "no plans for a bulk offloading in one go" (22 Sep 2026) |
| Governance | RBI penalties of ₹41.8 lakh (Apr 2026) and ₹44.7 lakh (Aug 2025), both small. A history of RBI action on the 2018–19 promoter-dilution breach (₹1 Cr fine, CEO pay frozen). FY26 audit opinion unmodified; KAMs: NPA identification/provisioning and IT controls |
| Runs without the CEO? | Mostly; the field model is process-driven |

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | History |
|---|---|---|
| PE, TTM | 13.3x (EPS ₹11.57) | band (FY19–26 EPS, FY22 excluded): min 8.0x · p10 9.9x · p25 13.2x · median 17.6x · p75 22.8x → **26th percentile** |
| PE, FY26 EPS (band basis) | 20.3x | 62nd percentile (FY26 EPS depressed) |
| PE, Q2 FY27 annualised | 10.0x | — |
| Forward PE | 8.6x (stockanalysis) | — |
| P/B | **0.95x** (₹162.3) · 1.04x after the ₹2,200 Cr ECL capital hit (est.) | FY-end: FY23 1.61x · FY24 1.34x · FY25 0.96x · FY26 0.89x |
| Dividend yield | 0.97% | — |

The PE band runs `tools/india_data.py pe-band` on NSE prices against Screener FY EPS. The early years (FY19–21, 17–31x medians) were priced as a high-ROE growth franchise that no longer exists. The relevant band is FY24–25: medians of 9.6–13.3x and P/B of 0.9–1.3x.

**ECL (single source, Sovrenn):** about ₹2,200 Cr goes against capital with no P&L charge, phased at 15–20 bp a quarter. That is ₹13.7/share, or 8.4% of book (calc).

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹11.57 TTM):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹154.38 | Implied exit P/B |
|---|---|---|---|---|---|---|
| Bull | 30% | 12x | ₹25.4 | ₹305 | +98% | 1.40x |
| Base | 22% | 10x | ₹21.0 | ₹210 | **+36% (10.8%/yr + 0.97% dividend ≈ 11.8%/yr)** | 1.00x |
| Bear | 5% | 8x | ₹13.4 | ₹107 | **−31%** | 0.55x |

- **Base bridge (lender logic):** 22%/yr off a depressed TTM equals ~10.8%/yr off the Q2 FY27 run-rate (₹15.44). FY29E PAT is ₹3,385 Cr (est.). With assets growing 10%/yr to ₹2.84 lakh Cr, that is ROA ~1.19%, below the 1.6% guidance. ROE is ~10.5% on a ₹210 book (est., before ECL). An exit at 10x = 1.0x book, in line with the FY25–26 P/B of 0.89–0.96x.
- **Bull ceiling:** ROA reaches ~1.5% and the market pays 1.4x book (below the FY24 1.34x–FY23 1.61x range). Plausible only if microfinance stays clean for three years.
- **Bear floor (absolute):** one more microfinance stress year (as in FY22 or FY26) keeps FY29 EPS near ₹13.4, about the FY23–24 level. The stock trades at the band minimum of 8x (FY25 low), or 0.55x book, below the FY26 trough of 0.89x. It is a severe but historically familiar outcome.
- **Sensitivity (price only, %/yr):**

| | Exit 9x | Exit 10x | Exit 11x |
|---|---|---|---|
| 18% growth | 3.5% | 7.2% | 10.6% |
| 22% growth | 7.0% | 10.8% | 14.4% |
| 26% growth | 10.5% | 14.5% | 18.1% |

  Adding ~1% dividend gives a range of ~4.5–19%/yr. The base sits just under the 12% hurdle, and one notch down on growth or exit PE gives ~8%.
- **Entry for 12%/yr on price alone:** ₹210.1 ÷ 1.12³ = **₹149.5 (est.)**, about 0.92x current book.
- **Would you add if it halved?** At ~₹77 the stock would trade at ~0.5x book. That is buyable only if the fall was market-wide and not another microfinance blow-up.

## Gate 6 — Discipline

Not scored. The stock is −10.4%/yr over 5 years and −15.2%/yr over 3, down 30% from its 52-week high (₹220.76). It has moved 7–12% in a day on promoter stake-sale headlines (Mar and Oct 2026), so the price trades on deal rumours. The buy case must stand without a takeover premium.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% or rising | ⚪ **Grey: not verified.** Zerodha shows "--" (no pledge entry) for Dec-25 to Sep-26, but non-disposal undertakings/encumbrance were not read from the NSE SHP | Zerodha, Screener (fetched 21 Dec 2026) |
| Auditor resigned / qualified opinion | ✅ Clear: FY26 opinion unmodified, no EoM (V. Sankar Aiyar & Co. + V. Singhi & Associates, 28 Apr 2026). The prior joint auditor Singhi & Co. was rotated, not a mid-term resignation (est. from the Other Matters note) | IIFL auditor's-report page |
| Cash conversion (OCF/PAT) | n/a for banks | brief: financial track |
| Material related-party / group lending | ⚪ Grey: not verified (NOFHC structure limits this by regulation; RPT note not read) | — |
| SEBI / ED / SFIO / CBI action | ✅ None found; RBI penalties small (₹41.8 lakh, ₹44.7 lakh) | web search 21 Dec 2026 (limited) |
| GSM list | ✅ Not plausible for an F&O stock with ₹134.5 Cr daily turnover; not checked directly | NSE bhavcopy |
| Dilution >25% in 3 yrs | ✅ Clear: equity capital flat at ₹1,611 Cr since FY20 | Screener |
| ⚠️ Promoter holding down >10 pp in 3 yrs | ✅ Clear: 39.98% (Dec-23) → 37.00% (Sep-26), −3 pp, with a stated reason (RBI licence dilution) | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: not verified | — |
| ⚠️ ASM / free float | ✅ Clear: ₹134.5 Cr daily turnover, 39.7% delivery | NSE bhavcopy |

---

## Key risks

1. **Microfinance credit cycle:** credit cost is still 1.8% and slippages are 2.4x recoveries. A state law, flood or waiver campaign in the East/North-East can wipe out a year's profit, as it did in FY22 and FY26.
2. **Asset quality flattered by the ARC sale:** the GNPA drop was a transfer, and the bank keeps ~47–62% of the security receipts, so further SR write-downs are possible.
3. **Promoter overhang:** 11 pp (37% → 26%) must be sold by 2030, plus restructuring at BFSL. That means supply and rumour-driven volatility.
4. **Funding:** CASA is 26.7% and falling, and loans are growing 4 pp faster than deposits.
5. **ECL transition:** ~₹2,200 Cr (8.4% of book) goes against capital (single source).

---

## Mirror test

> "I'm buying Bandhan Bank at ₹154.38 because:
> 1. It earns a ~6% NIM by lending to under-banked borrowers, now 57% secured. I understand the model but **cannot forecast its credit cycle**.
> 2. Its moat is field reach in East India, which is **stable but has not protected returns** (5-yr ROE ~8%).
> 3. Management is credible on capital and is diversifying, but under a promoter sell-down overhang. Acceptable.
> 4. The price is ~1.0x of the base-case value (est.), **no margin of safety**. The 12%/yr entry is ~₹150.
> 5. If I'm wrong, the downside is ~31% to ~0.55x book; Tier 1 of 17.7% makes a wipe-out unlikely."

**Lines 1, 2 and 4 are weak. Not a pass: Grey zone.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Bandhan Bank | ❓ Grey (no veto) | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | ★★★☆☆ | ★★★☆☆ | A ~0.95x-book microfinance-origin bank in earnings recovery. The base case gives ~11.8%/yr (10.8% price + 1% dividend), just under the hurdle; the 5-yr ROE is ~8% and credit cost is still 1.8%. Watch list at ~₹150, and only once credit cost holds near 1.5%. |

**Gaps to close before acting:**
- Read the Sep-26 NSE shareholding pattern for encumbrance/NDU on the promoter's 37%.
- Read the Q2 FY27 investor presentation: official ROA/ROE, microfinance share, SMA/collection efficiency, ECL treatment, SR book value.
- Read the FY26 annual report: related parties, contingent liabilities, subsidiary contribution.

> "Rule No. 1: Never lose money. Rule No. 2: Never forget rule No. 1." — Warren Buffett. Munger's corollary fits here: when a lender's earnings depend on the credit cycle, the cycle is the business.

---

## Sources

- Screener.in, BANDHANBNK consolidated: https://www.screener.in/company/BANDHANBNK/consolidated/ (fetched 21 Dec 2026; top-ratio values blank)
- stockanalysis.com: https://stockanalysis.com/quote/nse/BANDHANBNK/ · Zerodha: https://www.zerodha.com/markets/stocks/NSE/BANDHANBNK/
- NSE bhavcopy via `tools/india_data.py` (quote, pe-band, marketcap, history; data to 18 Dec 2026)
- BusinessToday, Q2 FY27 results (credit cost 1.8%, PCR, slippages, CASA, secured share): https://www.businesstoday.in/markets/stocks/story/bandhan-bank-q2-earnings-net-profit-rises-five-times-npas-fall-564328-2026-10-28
- Sovrenn, Q2 FY27 concall (NIM 6.1%, ROA guidance, CRAR/Tier 1, ECL ₹2,200 Cr): https://www.sovrenn.com/knowledge/bandhan-bank-q2-fy27-concall-rs-622-cr-pat-credit-card-launch-outlook
- ARC sale: Business Standard https://www.business-standard.com/industry/banking/bandhan-bank-sells-rs-6800cr-stressed-assets-to-arcil-phoenix-125122901081_1.html ; Q3 FY26 press release (search summary)
- Auditor's report FY26: https://www.indiainfoline.com/company/bandhan-bank-ltd/auditors-report/68090
- Promoter/stake sale: BusinessToday (13 Oct 2026, IHC talks), Kotak Neo and LoansJagat (26% by 2030; search snippets), BusinessToday (16 Mar 2026 fall); RBI penalty press releases (search results)
