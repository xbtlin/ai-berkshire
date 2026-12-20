# Nifty 50: consolidated value screen (20 Dec 2026)

> For research and learning only. Not investment advice.

Every Nifty 50 member, in two stages:

1. **Numbers screen (all members):** the repo's 7 `/quality-screen` rules plus the India cash-conversion veto on ~4 fiscal years of Yahoo Finance data (FY23–FY26). Lenders, insurers, brokers, AMCs and holding companies are judged only on ROE, net margin and dilution.
2. **Full `/investment-checklist` (selected members):** run on screen-passers with ROE ≥ 20% (≥ 15% for financials), cash conversion ≥ 0.9 and profit growth ≥ 10%/yr. Each is a separate report with web-verified numbers, India governance checks and a margin-of-safety test.

Source data: `reports/India-screens/nifty500-screen-20261220.csv` and `local/stage2_results/`. Live prices: NSE close 18 Dec 2026 (each checklist report uses the prices of its own date).

## Summary

| Stage | Result | Stocks |
|---|---|---|
| 1. Numbers screen | Pass | 38 |
| 1. Numbers screen | Review | 2 |
| 1. Numbers screen | Fail | 10 |
| 2. Full checklist | ✅ Pass | 1 |
| 2. Full checklist | ❓ Grey | 3 |
| 2. Full checklist | ❌ Fail | 5 |
| 2. Full checklist | not run | 41 |

## Full checklist results

Stars: competence · business · moat · management · margin of safety (★1–5). Entry = price for ~12%/yr in the base case (est.), with its basis (price-only or incl. dividends). Price vs entry: negative = trading below the estimated entry. 3-yr targets are the report's bear / base / bull share-price scenarios (est., ex-dividends); 'to base · to bear' = move from today's price. 🔍 = verdict independently audited.

| Symbol | Verdict | Veto | Stars | PE used | Entry | Price 18 Dec | Price vs entry | 3-yr target bear / base / bull | To base · to bear | Why | Report |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BAJFINANCE | ✅ Pass 🔍 | none | 4 4 4 4 3 | 29.9x underlying | ₹1,162 · price-only | ₹1,088.00 | -6% | ₹835 / **₹1,632** / ₹2,379 | +50% · -23% | Top-tier NBFC: ~20% ROE, ~1% GNPA, CRAR 20%; base case ~14.5%/yr but thin cushion; succession and unsecured-credit cycle are the risks. | [report](../Bajaj-Finance/Bajaj-Finance-checklist-20261220.md) |
| ICICIBANK | ❓ Grey | none | 4 4 4 4 3 | 19.9x reported | ₹1,523 · price-only | ₹1,636.30 | +7% | ₹1,336 / **₹2,140** / ₹2,701 | +31% · -18% | Strong lender at cycle-best asset quality (GNPA 1.20%, CET1 16%, ROA 2.1%), but ~20x/3x book gives ~9.4%/yr base case; no margin of safety. | [report](../ICICI-Bank/ICICI-Bank-checklist-20261220.md) |
| HINDUNILVR | ❓ Grey | none | 5 4 4 4 3 | 46.3x underlying | ₹1,993 · price-only | ₹2,177.60 | +9% | ₹2,009 / **₹2,800** / ₹3,632 | +29% · -8% | Strong cash machine (OCF/PAT 104%) at 10-yr-low multiple, but underlying profit flat FY23–26; base case ~9%/yr, no discount. | [report](../Hindustan-Unilever/Hindustan-Unilever-checklist-20261220.md) |
| SHRIRAMFIN | ❓ Grey | none | 4 3 4 4 3 | 16.5x reported | ₹817 · price-only | ₹889.00 | +9% | ₹539 / **₹1,148** / ₹1,677 | +29% · -39% | Dominant used-vehicle lender, CRAR 33%, ROA ~3.9%, but MUFG equity cuts ROE to ~13%, GS3 rising 4.65%; base case ~8.9%/yr, no margin. | [report](../Shriram-Finance/Shriram-Finance-checklist-20261220.md) |
| SBIN | ❌ Fail | none | 4 3 4 3 2 | 12.1x underlying | ₹872 · price-only | ₹1,112.00 | +28% | ₹644 / **₹1,225** / ₹1,773 | +10% · -42% | Cycle-best asset quality (GNPA 1.39%, credit cost 0.22%) but ~1.1% ROA at record 1.7x book; base case ~3%/yr plus dividend. | [report](../State-Bank-of-India/State-Bank-of-India-checklist-20261220.md) |
| NESTLEIND | ❌ Fail | none | 5 4 4 3 2 | 62.3x reported | ₹1,162 · price-only | ₹1,318.10 | +13% | ₹1,175 / **₹1,633** / ₹2,193 | +24% · -11% | Excellent cash-generative brand franchise (OCF/PAT 113%), but ~10%/yr grower at 62x with 4.5% parent royalty; base case ~7-8%/yr, below 12% hurdle. | [report](../Nestle-India/Nestle-India-checklist-20261220.md) |
| BSE | ❌ Fail | none | 4 4 4 3 2 | 57.1x reported | ₹3,026 · price-only | ₹4,317.10 | +43% | ₹1,654 / **₹4,251** / ₹8,125 | -2% · -62% | Superb debt-free exchange economics, but a 3-year F&O-driven profit surge, SEBI-dependent, priced at 57x; base case -1.5% over 3 years. | [report](../BSE/BSE-checklist-20261220.md) |
| TRENT | ❌ Fail | none | 4 3 3 4 2 | 89.9x reported | ₹2,287 · price-only | ₹3,195.90 | +40% | ₹1,657 / **₹3,213** / ₹4,862 | +1% · -48% | High-ROE Zudio growth machine, but lease-adjusted FCF ≈ zero, LFL growth low single digit, 90x TTM; base case ~0% over 3 years. | [report](../Trent/Trent-checklist-20261220.md) |
| TMPV | ❌ Fail | none | 3 1 3 3 2 | 31.5x underlying | ₹127 · price-only | ₹257.10 | +102% | ₹82 / **₹179** / ₹361 | -30% · -68% | FY26 profit was a ₹82,616 Cr demerger gain; underlying earnings near zero, JLR EBIT 1.1% and burning cash, net debt rising to ₹50,800 Cr. | [report](../Tata-Motors-Passenger-Vehicles/Tata-Motors-Passenger-Vehicles-checklist-20261220.md) |

### Data issues the checklist agents flagged

- **BAJFINANCE:** AUDITED 20 Dec: price/mcap/profit/GNPA/CRAR confirmed; ECL ₹1,406 Cr add-back not called one-time by mgmt; Nov-26 QIP allotment not found (proposal only); base case 12.2–14.5%/yr depending on add-backs. Asset-quality/CRAR from secondary aggregators (CRAR pre-QIP); MD&A PDF, FY26 highlights, finology, ThePrint blocked (403/captcha); pledge, auditor, related parties, contingents Grey; revenue definitions differ 45% between sources; RBI eCOM/Insta EMI restriction date unverified
- **ICICIBANK:** Screener net profit ~6% above attributable (minority interest); Mar-2026 shareholding reclass unexplained; CET1/CASA single-source; auditor/RPT/credit cost not verified
- **HINDUNILVR:** Stage-1 PE/profit CAGR inflated by ~₹4,611 Cr Kwality Wall's demerger gain (sources differ 4,485–4,611); gross margin, FY26 audit opinion, pledge not verified; hul.co.in 403
- **SHRIRAMFIN:** stockanalysis EPS 33.35/PE 26.66 uses wrong share count and net-revenue basis; GS3/NS3/PCR/CRAR/ROA from third-party summaries, presentation not read; promoter 20.30% 'encumbered' = MUFG transfer restriction, Sep-26 SHP not read (Grey); FY25 underlying EPS est. (standalone gain vs consolidated profit); auditor/RPT/contingent liabilities not verified; PE band only from Dec 2022
- **SBIN:** SBIFML gain tax/consolidated amount not disclosed (25.17% tax assumed); Screener profit ~4% above attributable (minority interest); Screener BV ₹728 vs ₹646 Mar-26 unexplained; CASA/CET1/PCR single-source; auditor/RPT not verified
- **NESTLEIND:** 15-month Jan23-Mar24 period excluded from growth (stage-1 23% CAGR inflated; true 5-yr EPS CAGR ~10%); stockanalysis FY24 NI differs 1.6% between pages; H1 FY27 exceptional items inconsistent in press; AR (RPT note, contingent liabilities) not read; finology/kotakneo 403
- **BSE:** Options market-share figures conflict (35% vs 2-2.3%); TTM other income ₹491 Cr unexplained; OCF distorted by clearing-member money; ticker.finology 403; annual report not read
- **TRENT:** Lease-adjusted OCF/PAT 62-85% depending on interest treatment (clears 50%); FY24 lease-reassessment gain ₹543-576 Cr; FY23 PAT Screener vs stockanalysis 12% gap; debt 2,561 vs 2,328; annual report (RPT, contingent liabilities) not read
- **TMPV:** Pre-FY26 Screener history includes demerged CV; TTM PAT gap 12% (Screener -2,197 vs stockanalysis -2,460 Cr); Q2 loss 5,451 vs 5,531 Cr; pledge, auditor opinion, contingent liabilities not verified; PE band unusable (listing history from Oct 2025)

## Every member: numbers screen

| Symbol | Industry | Screen | ROE avg | OCF/NI | Profit CAGR | PE (last FY) | Mcap ₹ Cr | Checklist | Fail / review reason |
|---|---|---|---|---|---|---|---|---|---|
| RELIANCE | Oil Gas & Consumable Fuels | PASS | 9% | 2.25 | 7% | 21x | 1,686,154 |  |  |
| HDFCBANK | Financial Services | PASS | 11% | n/a (financial) | 12% | 19x | 1,352,906 |  |  |
| BHARTIARTL | Telecommunication | PASS | 17% | 4.80 | 47% | 47x | 1,249,295 |  |  |
| ICICIBANK | Financial Services | PASS | 16% | n/a (financial) | 17% | 22x | 1,176,048 | ❓ Grey |  |
| SBIN | Financial Services | PASS | 15% | n/a (financial) | 14% | 12x | 1,026,445 | ❌ Fail |  |
| TCS | Information Technology | PASS | 49% | 1.01 | 5% | 19x | 918,994 |  |  |
| BAJFINANCE | Financial Services | PASS | 18% | n/a (financial) | 18% | 36x | 689,580 | ✅ Pass |  |
| LT | Construction | PASS | 14% | 1.22 | 15% | 37x | 595,044 |  |  |
| SUNPHARMA | Healthcare | PASS | 15% | 1.08 | 11% | 45x | 520,848 |  |  |
| KOTAKBANK | Financial Services | PASS | 13% | n/a (financial) | 9% | 27x | 518,256 |  |  |
| HINDUNILVR | Fast Moving Consumer Goods | PASS | 23% | 1.05 | 14% | 34x | 511,647 | ❓ Grey |  |
| INFY | Information Technology | PASS | 31% | 1.14 | 4% | 15x | 445,127 |  |  |
| AXISBANK | Financial Services | PASS | 13% | n/a (financial) | 35% | 17x | 437,949 |  |  |
| MARUTI | Automobile and Auto Components | PASS | 14% | 1.23 | 21% | 29x | 426,833 |  |  |
| ADANIPORTS | Services | PASS | 15% | 1.73 | 34% | 33x | 420,565 |  |  |
| M&M | Automobile and Auto Components | REVIEW | 18% | 0.04 | 18% | 24x | 415,704 |  | consolidates Mahindra Finance: R2 FCF -34,119 Cr; R5 OCF/NI 0.04 (India veto <0.5) -> check standalone cash flow |
| TITAN | Consumer Durables | FAIL | 31% | 0.54 | 16% | 82x | 413,718 |  | R5 OCF/NI 0.54 |
| HCLTECH | Information Technology | PASS | 23% | 1.28 | 4% | 24x | 391,405 |  |  |
| ITC | Fast Moving Consumer Goods | PASS | 33% | 0.76 | 3% | 18x | 382,256 |  |  |
| ETERNAL | Consumer Services | FAIL | -0% | 2.72 | n/a | 1033x | 377,954 |  | R2 FCF -2,263 Cr; R3 cover 1.9x; R6 NM -1.9% |
| ULTRACEMCO | Construction Materials | PASS | 10% | 1.75 | 17% | 44x | 356,377 |  |  |
| JSWSTEEL | Metals & Mining | PASS | 11% | 2.10 | 75% | 15x | 323,647 |  |  |
| ADANIENT | Metals & Mining | FAIL | 10% | 1.60 | 55% | 35x | 322,787 |  | R2 FCF -65,530 Cr |
| NTPC | Power | PASS | 13% | 2.14 | 17% | 12x | 312,766 |  |  |
| BEL | Capital Goods | FAIL | 24% | 0.43 | 27% | 51x | 306,426 |  | R5 OCF/NI 0.43 (India veto <0.5) |
| BAJAJFINSV | Financial Services | PASS | 13% | n/a (financial) | 15% | 30x | 297,662 |  |  |
| BAJAJ-AUTO | Automobile and Auto Components | REVIEW | 24% | 0.41 | 21% | 26x | 284,215 |  | consolidates Bajaj Auto Credit: R5 OCF/NI 0.41 (India veto <0.5) -> check standalone cash flow |
| ONGC | Oil Gas & Consumable Fuels | PASS | 12% | 2.38 | 4% | 7x | 272,992 |  |  |
| NESTLEIND | Fast Moving Consumer Goods | PASS | 95% | 1.02 | 23% | 79x | 254,171 | ❌ Fail |  |
| POWERGRID | Power | PASS | 17% | 2.48 | 1% | 16x | 247,768 |  |  |
| ASIANPAINT | Consumer Durables | PASS | 23% | 1.24 | 2% | 56x | 243,134 |  |  |
| COALINDIA | Oil Gas & Consumable Fuels | PASS | 39% | 0.94 | -1% | 8x | 239,206 |  |  |
| EICHERMOT | Automobile and Auto Components | PASS | 21% | 0.89 | 24% | 42x | 230,922 |  |  |
| INDIGO | Services | FAIL | 114% | 6.41 | n/a | n/a | 215,838 |  | R3 cover 1.7x |
| GRASIM | Construction Materials | FAIL | 6% | -2.76 | -10% | 43x | 212,749 |  | R1 ROE 6%; R2 FCF -122,713 Cr; R5 OCF/NI -2.76 (India veto <0.5) |
| SHRIRAMFIN | Financial Services | PASS | 15% | n/a (financial) | 19% | 21x | 209,196 | ❓ Grey |  |
| HINDALCO | Metals & Mining | PASS | 11% | 1.57 | 10% | 15x | 205,468 |  |  |
| TATASTEEL | Metals & Mining | FAIL | 4% | 5.40 | 7% | 19x | 203,341 |  | R1 ROE 4% |
| SBILIFE | Financial Services | FAIL | 13% | n/a (financial) | 13% | 74x | 181,596 |  | R6 NM 2.0% |
| TECHM | Information Technology | PASS | 14% | 1.47 | -0% | 37x | 179,389 |  |  |
| BSE | Financial Services | PASS | 25% | 1.25 | 125% | 70x | 175,330 | ❌ Fail |  |
| TRENT | Consumer Services | PASS | 27% | 1.21 | 57% | 99x | 170,416 | ❌ Fail |  |
| JIOFIN | Financial Services | FAIL | 1% | n/a (financial) | 268% | 92x | 143,998 |  | R1 ROE 1% |
| APOLLOHOSP | Healthcare | PASS | 16% | 1.62 | 33% | 71x | 138,436 |  |  |
| HDFCLIFE | Financial Services | FAIL | 11% | n/a (financial) | 12% | 68x | 129,624 |  | R6 NM 1.9% |
| CIPLA | Healthcare | PASS | 14% | 1.02 | 11% | 33x | 128,414 |  |  |
| DRREDDY | Healthcare | PASS | 17% | 1.04 | -2% | 27x | 115,525 |  |  |
| TATACONSUM | Fast Moving Consumer Goods | PASS | 7% | 1.52 | 9% | 75x | 115,420 |  |  |
| MAXHEALTH | Healthcare | PASS | 13% | 1.17 | 9% | 77x | 111,286 |  |  |
| TMPV | Automobile and Auto Components | PASS | 35% | 1.25 | 224% | 1x | 94,691 | ❌ Fail |  |

## Caveats

- Stage 1 uses ~4 years of Yahoo data, not the 5–10 years the rules ask for; one-off gains (demergers, stake sales) inflate some PEs and growth rates. The checklist reports correct these where they ran.
- Checklist verdicts come from independent agents: star ratings are not calibrated across companies.
- Not checked in bulk: promoter pledges, auditor opinions, related-party dealings. Only the full checklists cover them.
