# Nifty Smallcap 100: consolidated value screen (20 Dec 2026)

> For research and learning only. Not investment advice.

Every Nifty Smallcap 100 member, in two stages:

1. **Numbers screen (all members):** the repo's 7 `/quality-screen` rules plus the India cash-conversion veto on ~4 fiscal years of Yahoo Finance data (FY23–FY26). Lenders, insurers, brokers, AMCs and holding companies are judged only on ROE, net margin and dilution.
2. **Full `/investment-checklist` (selected members):** run on screen-passers with ROE ≥ 20% (≥ 15% for financials), cash conversion ≥ 0.9 and profit growth ≥ 10%/yr. Each is a separate report with web-verified numbers, India governance checks and a margin-of-safety test.

Source data: `reports/India-screens/nifty500-screen-20261220.csv` and `local/stage2_results/`. Live prices: NSE close 18 Dec 2026 (each checklist report uses the prices of its own date).

## Summary

| Stage | Result | Stocks |
|---|---|---|
| 1. Numbers screen | Pass | 47 |
| 1. Numbers screen | Review | 1 |
| 1. Numbers screen | Fail | 52 |
| 2. Full checklist | ❓ Grey | 4 |
| 2. Full checklist | ❌ Fail | 4 |
| 2. Full checklist | not run | 92 |

## Full checklist results

Stars: competence · business · moat · management · margin of safety (★1–5). Entry = price for ~12%/yr in the base case (est.), with its basis (price-only or incl. dividends). Price vs entry: negative = trading below the estimated entry. 3-yr targets are the report's bear / base / bull share-price scenarios (est., ex-dividends); 'to base · to bear' = move from today's price. 🔍 = verdict independently audited.

| Symbol | Verdict | Veto | Stars | PE used | Entry | Price 18 Dec | Price vs entry | 3-yr target bear / base / bull | To base · to bear | Why | Report |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KARURVYSYA | ❓ Grey | none | 4 4 3 4 3 | 12.7x underlying | ₹308 · price-only | ₹331.40 | +8% | ₹209 / **₹433** / ₹579 | +31% · -37% | ROA ~2%, GNPA 0.69%, but ~15% of profit is fading recoveries and NIM/ROA guided down; 12.7x underlying PE is fair, base ~10%/yr. | [report](../Karur-Vysya-Bank/Karur-Vysya-Bank-checklist-20261220.md) |
| TENNIND | ❓ Grey | none | 4 4 4 3 3 | 31.6x reported | ₹502 · price-only | ₹488.65 | -3% | ₹405 / **₹705** / ₹934 | +44% · -17% | Debt-free 40%+ ROE market leader near fair price; royalty/related-party terms with US parent unverified and parent cut stake ~75%→59.8%. | [report](../Tenneco-Clean-Air-India/Tenneco-Clean-Air-India-checklist-20261220.md) |
| CAMS | ❓ Grey | none | 4 5 4 3 3 | 36.2x reported | ₹703 · price-only | ₹745.90 | +6% | ₹660 / **₹988** / ₹1,448 | +32% · -12% | Debt-free 67%-share MF RTA, 41% ROE, 113% cash conversion, but yield erosion caps growth ~10%; price ≈ fair value, no margin of safety. | [report](../Computer-Age-Management-Services/Computer-Age-Management-Services-checklist-20261220.md) |
| KPITTECH | ❓ Grey | none | 3 3 3 4 3 | 29.1x reported | ₹545 · price-only | ₹567.60 | +4% | ₹312 / **₹766** / ₹1,178 | +35% · -45% | Net-cash auto-software niche, OCF/PAT 165%, low multiple; but profit down 37% vs FY25, OEM cancellations, price only at fair entry. | [report](../KPIT-Technologies/KPIT-Technologies-checklist-20261220.md) |
| CDSL | ❌ Fail | none | 4 4 4 3 2 | 58.6x reported | ₹993 · price-only | ₹1,416.30 | +43% | ₹677 / **₹1,394** / ₹2,296 | -2% · -52% | Debt-free depository duopoly with 97% cash conversion, but cyclical profits (FY26 -13%) priced at 58.6x; base case -1.5% over 3 years. | [report](../Central-Depository-Services-India/Central-Depository-Services-India-checklist-20261220.md) |
| HBLENGINE | ❌ Fail | none | 3 3 2 3 2 | 34.3x reported | ₹418 · price-only | ₹724.30 | +73% | ₹216 / **₹587** / ₹1,029 | -19% · -70% | Clean balance sheet, 92% cash conversion, but Kavach-peak earnings already down 28% with FY29 cliff risk; base case −19% at 34x. | [report](../HBL-Engineering/HBL-Engineering-checklist-20261220.md) |
| KFINTECH | ❌ Fail | none | 4 4 4 3 2 | 50.3x reported | ₹894 · price-only | ₹1,015.00 | +14% | ₹742 / **₹1,256** / ₹1,918 | +24% · -27% | Cash-rich MF-RTA duopolist (33% share, OCF/PAT 121%) at 50x; Ascent goodwill ≈ book equity, General Atlantic exiting; base case ~7%/yr. | [report](../Kfin-Technologies/Kfin-Technologies-checklist-20261220.md) |
| CMPDI | ❌ Fail | none | 4 4 3 3 2 | 23.7x reported | ₹169 · price-only | ₹222.72 | +32% | ₹165 / **₹237** / ₹330 | +6% · -26% | Debt-free 30% ROE captive Coal India consultant, 94% cash conversion, but 23.7x gives ~2%/yr base case; 29% above IPO. | [report](../Central-Mine-Planning-and-Design-Institute/Central-Mine-Planning-and-Design-Institute-checklist-20261220.md) |

### Data issues the checklist agents flagged

- **KARURVYSYA:** kvb.bank.in transcripts 403; recoveries/NIM/CASA from third-party concall summaries (FY26 recovery total inconsistent 679 vs quarters); gold share 28-29% from undated/broker figures; TN concentration ~59% from forum (unverified); CET1, auditor, RPT not verified
- **TENNIND:** Royalty rate, auditor opinion, contingent liabilities not found (AR/RHP not read); promoter holding conflicts (Screener 59.79% vs news 51.84%); PE band only 9 months; consolidated history starts FY23
- **CAMS:** NSE transcript and Q2 FY27 filing timed out (auditor, RPT, contingent liabilities Grey); no CAMS-specific TER impact found; Q2 yield figure conflicts (<1 bp vs <1%); KFin share from sector note; shares derived from mcap/price
- **KPITTECH:** Stage-1 mcap/PE correct (stock -54%). Screener PE 27.0x vs computed 29.1x unexplained. Top-client %, auditor opinion, profit-decline split, Jun-26 promoter drop not verified
- **CDSL:** Revenue line-item mix only from third-party source; stockanalysis TTM revenue includes other income (8% gap); NSDL custody value figures conflict; second SEBI order and MD/CEO unverified; annual report not read
- **HBLENGINE:** FY26 annual report PDF timed out (RPT, contingent liabilities, consolidated audit Grey); no order book disclosed; PE band only from Dec 2024; Q2 PAT 193 vs 185.5 Cr across sources
- **KFINTECH:** Ascent PPA/put liability inferred from balance-sheet deltas (not verified); Q2 FY27 segment/organic growth only from inconsistent concall summary; CAMS share implied; pledge, auditor, related parties not verified; annual report not read; short PE band (listed Dec 2022)
- **CMPDI:** Local quote worked (history from 30 Mar 2026); Screener consolidated stops at FY25, used standalone; dividend 0.94% vs 1.91% unresolved; PE band only 179 sessions; auditor/contingent/pledge Grey; Groww FY25 PAT 600 vs 667

## Every member: numbers screen

| Symbol | Industry | Screen | ROE avg | OCF/NI | Profit CAGR | PE (last FY) | Mcap ₹ Cr | Checklist | Fail / review reason |
|---|---|---|---|---|---|---|---|---|---|
| ATHERENERG | Automobile and Auto Components | FAIL | -130% | n/a | n/a | n/a | 87,426 |  | R1 ROE -130%; R2 FCF -2,920 Cr; R3 cover -9.0x; R4 GM 12%; R6 NM -39.8% |
| IDBI | Financial Services | PASS | 11% | n/a (financial) | 35% | 9x | 80,460 |  |  |
| RBLBANK | Financial Services | FAIL | 6% | n/a (financial) | -1% | 74x | 64,977 |  | R1 ROE 6% |
| NAVINFLUOR | Chemicals | FAIL | 14% | 1.35 | 21% | 94x | 62,050 |  | R2 FCF -395 Cr |
| SONACOMS | Automobile and Auto Components | PASS | 15% | 1.24 | 17% | 96x | 61,597 |  |  |
| WELCORP | Capital Goods | PASS | 17% | 1.20 | 98% | 38x | 61,530 |  |  |
| CUPID | Fast Moving Consumer Goods | FAIL | 17% | 0.34 | 51% | 550x | 59,548 |  | R5 OCF/NI 0.34 (India veto <0.5) |
| AEGISLOG | Oil Gas & Consumable Fuels | PASS | 14% | 1.39 | 25% | 62x | 55,796 |  |  |
| GLAND | Healthcare | PASS | 9% | 1.01 | 10% | 54x | 55,272 |  |  |
| POONAWALLA | Financial Services | PASS | 9% | n/a (financial) | -7% | 94x | 51,140 |  |  |
| SAILIFE | Healthcare | PASS | 8% | 2.13 | 227% | 129x | 44,904 |  |  |
| ANANDRATHI | Financial Services | PASS | 39% | n/a (financial) | 33% | 107x | 42,174 |  |  |
| PWL | Consumer Services | FAIL | 28% | n/a | n/a | n/a | 42,098 |  | R3 cover -5.2x |
| WOCKPHARMA | Healthcare | FAIL | -7% | n/a | n/a | 181x | 38,522 |  | R1 ROE -7%; R2 FCF -414 Cr; R3 cover 0.2x |
| ANGELONE | Financial Services | PASS | 29% | n/a (financial) | 1% | 40x | 36,861 |  |  |
| PPLPHARMA | Healthcare | FAIL | -1% | n/a | n/a | n/a | 36,304 |  | R3 cover 1.2x; R6 NM -1.3% |
| DELHIVERY | Services | FAIL | -3% | n/a | n/a | 232x | 35,454 |  | R1 ROE -3%; R2 FCF -149 Cr; R3 cover -1.2x; R4 GM 4%; R6 NM -3.4% |
| ACUTAAS | Healthcare | FAIL | 14% | 0.94 | 62% | 98x | 34,825 |  | R2 FCF -332 Cr |
| URBANCO | Consumer Services | FAIL | -7% | n/a | n/a | n/a | 33,888 |  | R1 ROE -7%; R2 FCF -444 Cr; R3 cover -13.2x; R6 NM -13.6% |
| FORCEMOT | Automobile and Auto Components | PASS | 20% | 1.73 | 109% | 28x | 33,343 |  |  |
| LALPATHLAB | Healthcare | PASS | 19% | 1.38 | 28% | 66x | 33,206 |  |  |
| SYRMA | Capital Goods | FAIL | 9% | 0.40 | 39% | 104x | 32,910 |  | R2 FCF -606 Cr; R5 OCF/NI 0.40 (India veto <0.5) |
| NUVAMA | Financial Services | PASS | 22% | n/a (financial) | 51% | 32x | 32,875 |  |  |
| KARURVYSYA | Financial Services | PASS | 16% | n/a (financial) | 31% | 13x | 32,035 | ❓ Grey |  |
| CDSL | Financial Services | PASS | 26% | n/a (financial) | 18% | 65x | 29,601 | ❌ Fail |  |
| NEULANDLAB | Healthcare | PASS | 19% | 1.07 | 31% | 81x | 29,566 |  |  |
| CGCL | Financial Services | PASS | 9% | n/a (financial) | 67% | 30x | 28,925 |  |  |
| PNBHOUSING | Financial Services | FAIL | 11% | n/a (financial) | 30% | 13x | 28,838 |  | R7 shares +28% (check if M&A) |
| HSCL | Chemicals | FAIL | 13% | 0.67 | 52% | 38x | 28,829 |  | R5 OCF/NI 0.67 |
| DATAPATTNS | Capital Goods | FAIL | 14% | 0.14 | 30% | 105x | 28,524 |  | R2 FCF -193 Cr; R5 OCF/NI 0.14 (India veto <0.5) |
| APOLLOTYRE | Automobile and Auto Components | PASS | 9% | 2.10 | 9% | 20x | 27,777 |  |  |
| HFCL | Telecommunication | FAIL | 7% | 0.19 | 1% | 88x | 27,557 |  | R1 ROE 7%; R2 FCF -1,298 Cr; R5 OCF/NI 0.19 (India veto <0.5) |
| TATATECH | Information Technology | PASS | 19% | 0.86 | -4% | 50x | 27,467 |  |  |
| NETWEB | Information Technology | FAIL | 30% | 0.46 | 64% | 130x | 26,818 |  | R5 OCF/NI 0.46 (India veto <0.5) |
| JYOTICNC | Capital Goods | FAIL | 10% | -0.07 | n/a | 80x | 26,818 |  | R2 FCF -839 Cr; R5 OCF/NI -0.07 (India veto <0.5) |
| CHOLAHLDNG | Financial Services | PASS | 15% | n/a (financial) | 24% | 11x | 26,805 |  |  |
| MRPL | Oil Gas & Consumable Fuels | FAIL | 17% | 2.16 | -10% | 14x | 26,724 |  | R4 GM 7%; R6 NM 2.2% |
| CEMPRO | Construction | FAIL | 18% | 1.36 | 69% | 43x | 25,686 |  | R6 NM 4.0% |
| IKS | Information Technology | PASS | 30% | 0.79 | 33% | 34x | 24,883 |  |  |
| BANDHANBNK | Financial Services | PASS | 9% | n/a (financial) | -18% | 20x | 24,873 |  |  |
| GRSE | Capital Goods | FAIL | 23% | 0.25 | 49% | 33x | 24,748 |  | R5 OCF/NI 0.25 (India veto <0.5) |
| REDINGTON | Services | FAIL | 17% | -0.29 | 2% | 16x | 24,219 |  | R2 FCF -2,260 Cr; R5 OCF/NI -0.29 (India veto <0.5); R4 GM 4%; R6 NM 1.5% |
| MANAPPURAM | Financial Services | PASS | 13% | n/a (financial) | -12% | 24x | 23,953 |  |  |
| KIRLOSENG | Capital Goods | FAIL | 16% | -0.65 | 20% | 42x | 23,943 |  | R2 FCF -2,401 Cr; R5 OCF/NI -0.65 (India veto <0.5) |
| ITI | Telecommunication | FAIL | -11% | n/a | n/a | 81x | 23,782 |  | R1 ROE -11%; R3 cover -0.2x; R4 GM 6%; R6 NM -15.8% |
| TATAELXSI | Information Technology | PASS | 29% | 0.90 | -6% | 37x | 23,428 |  |  |
| BELRISE | Automobile and Auto Components | FAIL | 13% | 1.99 | 17% | 47x | 23,427 |  | R6 NM 4.7% |
| AMBER | Consumer Durables | FAIL | 7% | 3.14 | 4% | 129x | 22,995 |  | R1 ROE 7%; R2 FCF -707 Cr; R4 GM 15%; R6 NM 2.1% |
| IIFL | Financial Services | PASS | 12% | n/a (financial) | 3% | 13x | 22,339 |  |  |
| MTARTECH | Capital Goods | FAIL | 11% | 1.18 | -3% | 235x | 22,078 |  | R2 FCF -74 Cr |
| COHANCE | Healthcare | PASS | 14% | 1.37 | -24% | 121x | 21,620 |  |  |
| STLTECH | Telecommunication | FAIL | 0% | 82.04 | -26% | 372x | 20,837 |  | R3 cover 1.3x; R7 shares +22% (check if M&A) |
| AFFLE | Information Technology | PASS | 14% | 1.05 | 23% | 46x | 20,759 |  |  |
| CUB | Financial Services | PASS | 12% | n/a (financial) | 12% | 16x | 20,707 |  |  |
| GESHIP | Services | PASS | 20% | 1.08 | 5% | 7x | 20,511 |  |  |
| FSL | Services | PASS | 15% | 1.46 | 9% | 30x | 20,476 |  |  |
| IGL | Oil Gas & Consumable Fuels | PASS | 18% | 1.14 | -2% | 13x | 20,390 |  |  |
| TDPOWERSYS | Capital Goods | FAIL | 19% | 0.54 | 35% | 85x | 20,192 |  | R5 OCF/NI 0.54 |
| SAGILITY | Information Technology | PASS | 5% | 2.31 | 86% | 22x | 20,153 |  |  |
| BEML | Capital Goods | PASS | 8% | 1.41 | -4% | 142x | 20,135 |  |  |
| HBLENGINE | Capital Goods | PASS | 22% | 0.94 | 102% | 25x | 20,077 | ❌ Fail |  |
| TENNIND | Automobile and Auto Components | PASS | 40% | 1.54 | 17% | 33x | 19,722 | ❓ Grey |  |
| NBCC | Construction | FAIL | 19% | 0.37 | 39% | 27x | 19,518 |  | R5 OCF/NI 0.37 (India veto <0.5); R4 GM 8%; R6 NM 4.3% |
| BRIGADE | Realty | FAIL | 11% | 1.04 | 30% | 29x | 18,896 |  | R2 FCF -811 Cr |
| PINELABS | Financial Services | FAIL | -5% | n/a | n/a | 168x | 18,875 |  | R2 FCF -958 Cr; R3 cover -1.7x |
| CAMS | Financial Services | PASS | 38% | 1.12 | 19% | 39x | 18,547 | ❓ Grey |  |
| RRKABEL | Capital Goods | FAIL | 16% | 1.22 | 37% | 37x | 18,202 |  | R6 NM 4.3% |
| DEEPAKFERT | Chemicals | FAIL | 14% | 0.99 | -15% | 24x | 17,935 |  | R2 FCF -1,489 Cr; R4 GM 15% |
| SYNGENE | Healthcare | PASS | 10% | 2.21 | -12% | 56x | 17,829 |  |  |
| KAYNES | Capital Goods | FAIL | 9% | -0.68 | 56% | 48x | 17,645 |  | R2 FCF -3,266 Cr; R5 OCF/NI -0.68 (India veto <0.5) |
| CESC | Power | PASS | 12% | 1.95 | 5% | 11x | 17,643 |  |  |
| KFINTECH | Financial Services | PASS | 22% | 1.15 | 21% | 51x | 17,552 | ❌ Fail |  |
| NATCOPHARM | Healthcare | PASS | 20% | 1.02 | 26% | 12x | 17,295 |  |  |
| CHENNPETRO | Oil Gas & Consumable Fuels | REVIEW | 29% | 1.33 | -4% | 6x | 17,202 |  | R4 GM 8% -> exemption C?; R6 NM 3.5% -> exemption C? |
| TATACHEM | Chemicals | FAIL | 1% | 9.76 | n/a | n/a | 17,118 |  | R1 ROE 1%; R6 NM 1.0% |
| JSWCEMENT | Construction Materials | FAIL | -2% | n/a | n/a | n/a | 16,682 |  | R2 FCF -1,711 Cr; R3 cover 0.7x; R6 NM -2.4% |
| AARTIIND | Chemicals | FAIL | 8% | 2.66 | -8% | 39x | 16,481 |  | R1 ROE 8%; R2 FCF -614 Cr |
| PGEL | Consumer Durables | FAIL | 12% | 0.32 | 36% | 83x | 16,230 |  | R2 FCF -1,431 Cr; R5 OCF/NI 0.32 (India veto <0.5); R6 NM 4.6%; R7 shares +25% (check if M&A) |
| ONESOURCE | Healthcare | FAIL | -51% | n/a | n/a | n/a | 15,794 |  | R1 ROE -51%; R2 FCF -1,134 Cr; R3 cover -1.4x; R6 NM -575.0% |
| DEVYANI | Consumer Services | FAIL | 8% | 10.78 | n/a | n/a | 15,772 |  | R3 cover 1.2x; R6 NM 2.4% |
| EMMVEE | Capital Goods | FAIL | 30% | 0.75 | 395% | 15x | 15,765 |  | R2 FCF -1,642 Cr |
| SAMMAANCAP | Financial Services | FAIL | -8% | n/a (financial) | n/a | n/a | 15,657 |  | R1 ROE -8%; R6 NM -25.4%; R7 shares +128% (check if M&A) |
| KPITTECH | Information Technology | PASS | 24% | 1.65 | 19% | 24x | 15,452 | ❓ Grey |  |
| TRITURBINE | Capital Goods | FAIL | 27% | 0.65 | 22% | 44x | 15,431 |  | R5 OCF/NI 0.65 |
| CREDITACC | Financial Services | PASS | 14% | n/a (financial) | -2% | 19x | 14,889 |  |  |
| ANANTRAJ | Realty | FAIL | 8% | -0.12 | 54% | 27x | 14,796 |  | R2 FCF -540 Cr; R5 OCF/NI -0.12 (India veto <0.5) |
| IFCI | Financial Services | FAIL | 0% | n/a (financial) | n/a | 79x | 14,331 |  | R1 ROE 0%; R6 NM 2.8%; R7 shares +23% (check if M&A) |
| CROMPTON | Consumer Durables | FAIL | 10% | 2.36 | n/a | n/a | 13,994 |  | R6 NM 4.2% |
| GMDCLTD | Metals & Mining | PASS | 14% | 0.83 | -7% | 14x | 13,744 |  |  |
| GPIL | Capital Goods | PASS | 18% | 1.23 | 0% | 17x | 13,617 |  |  |
| OLAELEC | Automobile and Auto Components | FAIL | -60% | n/a | n/a | n/a | 13,247 |  | R1 ROE -60%; R2 FCF -9,058 Cr; R3 cover -6.0x; R4 GM 9%; R6 NM -58.9% |
| ARE&M | Automobile and Auto Components | PASS | 12% | 1.34 | 7% | 14x | 12,956 |  |  |
| GALLANTT | Capital Goods | PASS | 11% | 1.30 | 51% | 27x | 12,951 |  |  |
| VEDPOWER | Power | FAIL | -1% | n/a | n/a | n/a | 12,681 |  | R1 ROE -1%; R3 cover 0.2x; R6 NM -4.3% |
| AVANTIFEED | Fast Moving Consumer Goods | PASS | 16% | 1.02 | 30% | 18x | 10,821 |  |  |
| JBMA | Automobile and Auto Components | FAIL | 14% | 1.41 | 21% | 46x | 10,150 |  | R2 FCF -256 Cr; R6 NM 3.7% |
| INOXWIND | Capital Goods | FAIL | -6% | -12.78 | n/a | 21x | 8,468 |  | R1 ROE -6%; R2 FCF -4,123 Cr; R3 cover 1.7x; R5 OCF/NI -12.78 (India veto <0.5); R6 NM -17.8%; R7 shares +31% (check if M&A) |
| KEC | Construction | FAIL | 8% | 0.55 | 51% | 13x | 7,902 |  | R3 cover 1.8x; R5 OCF/NI 0.55; R6 NM 2.0% |
| BHARATCOAL | Oil Gas & Consumable Fuels | FAIL | 17% | 0.83 | -42% | n/a | n/a |  | R2 FCF -683 Cr |
| CMPDI | Services | PASS | 29% | 0.98 | 27% | n/a | n/a | ❌ Fail |  |

## Caveats

- Stage 1 uses ~4 years of Yahoo data, not the 5–10 years the rules ask for; one-off gains (demergers, stake sales) inflate some PEs and growth rates. The checklist reports correct these where they ran.
- Checklist verdicts come from independent agents: star ratings are not calibrated across companies.
- Not checked in bulk: promoter pledges, auditor opinions, related-party dealings. Only the full checklists cover them.
