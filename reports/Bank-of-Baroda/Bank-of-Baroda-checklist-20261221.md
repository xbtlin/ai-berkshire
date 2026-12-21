# Bank of Baroda — Buffett Pre-Purchase Checklist

**Ticker:** NSE: BANKBARODA · **Data cut-off:** price at NSE close 18 Dec 2026 (₹303.00); financials to Q2 FY27 (quarter ended 30 Sep 2026; Q3 FY27 not due until mid-Feb 2027) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated unless stated. FY = April–March. Track: financial (public-sector bank).

> For research and learning only. Not investment advice.

---

## Verdict: ❌ FAIL (no veto; the price ceiling rule fails it)

- **No India red flag fires.** GNPA 1.78% / NNPA 0.37% (standalone, Sep-26), PCR 94.65% incl. technical write-offs, CRAR 16.61% / CET1 14.20%. The Government of India holds 63.97% with no pledge reported.
- **Reported TTM profit hides two large one-offs that roughly cancel:** a ₹5,680 Cr NMC Health litigation settlement (Q1 FY27, exceptional) and a ~₹3,681 Cr pre-tax NSE stake sale/revaluation gain (Q2 FY27). Q4 FY26 also carried an unusually low 7% tax rate. **Underlying TTM EPS ≈ ₹37.85 (est.) → PE 8.0x**, vs ₹38.22 reported (stockanalysis).
- **The stock is not cheap against its own history.** On the band's basis (FY26 EPS ₹38.38) it trades at 7.9x, the **81st percentile** of the FY22–FY26 PE band (median 7.0x). P/B is 0.90x, above the FY25 (0.81x) and FY26 (0.77x) year-end levels, while ROE has fallen from 17% (FY24) to 13% (FY26).
- **Base case: ~3.3%/yr price gain plus a ~2.8% dividend = ~6.1%/yr**, below the 8% floor. Even at the 21 Dec intraday price (~₹292) the base is ~7.5%/yr. **Price-only entry for 12%/yr ≈ ₹238 (est.)**, ~22% below ₹303.
- **Management is a concern too:** the bank paid $600M to settle NMC fraud-facilitation claims weeks after its FY26 annual report reportedly said it had a strong defence; a July 2026 cyber incident is under investigation.

---

## Information richness: Grade A

Second-largest PSU bank, quarterly filings, heavy broker/concall coverage. Weak spots: the Q2 FY27 investor presentation and results PDF were not read; NIM, CASA, recoveries and the NSE gain come from concall summaries and news. Consensus-trap warning: "PSU bank below book with clean NPAs" is a crowded thesis after a 5-yr price CAGR of +29.0%.

---

## Core data (two sources, cross-checked)

| Metric (₹ Cr unless stated) | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Price | ₹303.00 (NSE close 18 Dec) | ₹292 (21 Dec, 1:32 pm) | ₹291.45 (21 Dec, 1:40 pm) | ⚠️ ~3.7% intraday fall on 21 Dec; ₹303 used per brief, ₹292 run as sensitivity |
| Shares outstanding | 517.15 Cr | equity capital ₹1,036 Cr ÷ FV ₹2 ≈ 518 Cr; cap ÷ price = 517.15 Cr | 5.17B | ✅ two sources agree |
| Market cap at ₹303 | ₹1,56,696 Cr | ₹1,51,004 Cr at ₹292 | 1.51T | ✅ 3.77% gap is price timing only (`india_data.py marketcap`); stage-1 ₹1,56,692 Cr matches |
| TTM net profit | ₹20,004 (before minority) · ₹19,764 attributable | 20,004 | 19,764 | ✅ 1.2% gap = minority interest |
| TTM EPS (reported) | ₹38.22 | 38.23 | 38.22 | ✅ |
| FY26 net profit / EPS | ₹20,070 / ₹38.38 | 20,070 | — | single source for the annual row |
| Q2 FY27 profit | ₹6,532 standalone · ₹6,792 consolidated (Screener) · ₹6,737 (Sovrenn) | 6,792 | — | ⚠️ consolidated figures differ by 0.8% |
| Q1 FY27 profit | ₹1,278 standalone · ₹1,839 consolidated | 1,839 | — | ✅ gap = subsidiaries/associates |
| Book value / share | ₹338 (Sep-26, equity + reserves ÷ 517.15 Cr) | 338 | not shown | single source; P/B 0.90x |
| Dividend (FY26, ex 5 Jun 2026) | ₹8.50 · yield 2.81% at ₹303 | 2.90% at ₹292 | 8.50 | ✅ |
| Stage-1 numbers (Yahoo) | ROE 14% avg, PE 7.9x, profit CAGR 10% | 5-yr avg ROE 14%, 3-yr profit CAGR 10% | — | ✅ consistent |

**One-offs in the TTM window (Q3 FY26–Q2 FY27) and the underlying EPS:**
- **NMC settlement (Q1 FY27):** exceptional charge of ₹5,680.23 Cr (USD 600M, paid 1 Jul 2026). Tax treatment not disclosed; added back after an assumed 25.17% tax = **+₹4,251 Cr (est.)**. If it was not tax-deductible, the add-back is the full ₹5,680 Cr and underlying EPS would be ~₹40.6 (est.).
- **NSE stake sale and revaluation (Q2 FY27):** reported operating profit ₹11,430 Cr vs ₹7,749 Cr ex-NSE (management, two summaries) = **₹3,681 Cr pre-tax**, of which ₹1,349 Cr was cash profit. Management's FAQ put the net-profit effect at ~₹3,100 Cr (single garbled source); a 25.17% tax gives ₹2,754 Cr. The larger **₹3,100 Cr** is removed (conservative).
- **Q4 FY26 tax rate of 7%** (PBT ₹6,057 Cr, profit ₹5,872 Cr): reason not verified. Normalised to 25.17% = **−₹1,340 Cr (est.)**.
- **Not added back:** ~₹1,300 Cr prudential (ECL-related) and ~₹300 Cr contingency provisions taken in Q2 FY27 out of the NSE windfall (conservative; sources disagree on whether the ₹1,300 Cr is an ECL provision).
- **Underlying TTM profit = 19,764 + 4,251 − 3,100 − 1,340 = ₹19,575 Cr (est.) → EPS ₹37.85 (est.), PE 8.0x at ₹303** (`financial_rigor.py calc`).

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** it gathers ~₹17.75 lakh Cr of consolidated deposits (domestic CASA 36.37%) and lends them to corporates, retail, agri and MSME borrowers at a 2.74% NIM, plus fees and treasury income; it also has international branches (international advances +39.7% YoY) and subsidiaries/associates.
- **In 10 years:** very likely still a large, government-majority bank.
- **Key variables:** NIM under repo-rate cuts, credit cost through the cycle, ECL transition from 1 Apr 2027, government direction, and overseas-branch risk (NMC showed it).
- **Why not 5 stars:** a 2.7% NIM and ~0.9–1.0% ROA leave little margin for error at ~12x leverage; FY16 and FY18 were loss years and FY19–FY21 earned ~1–2% ROE (Screener).

## Gate 2 — Is it a good business? (lender metrics) ★★★☆☆

| Metric (Q2 FY27, standalone unless stated) | Bank of Baroda | Standard | Pass? |
|---|---|---|---|
| ROE, consolidated (Screener) | 13% FY26 · 15% 3-yr · 14% 5-yr · **10% 10-yr** | >15% good | ⚠️ falling from 17% (FY24) |
| ROA | 1.26% Q2 (flattered by NSE gain) · **0.92% TTM consolidated** (reported profit ÷ avg assets) | ≥1% ok | ⚠️ |
| GNPA / NNPA | 1.78% / 0.37% (2.16% / 0.57% a year ago); concall summary 1.81% | <3% / <1% | ✅ |
| PCR | 94.65% incl. TWO (93.63% in one summary) · 79.48% excl. TWO | >70% | ✅ |
| Credit cost / slippage | 0.55% (0.18% ex-prudential) / 0.69%; SMA-1+2 0.06% | <1% | ✅ near cycle low |
| NIM | 2.74% Q2, below 2.75–2.95% guidance | private peers higher | ❌ thin, slipping |
| CASA (domestic) | 36.37% (38.42% a year ago); CASA +10.4% vs deposits +16.6% | >35% | ⚠️ falling |
| CRAR / CET1 | 16.61% / 14.20% standalone · 17.01% / 14.65% consolidated | CET1 >11% | ✅ |
| Loans vs deposits growth | +18.3% / +16.4% reported (+13.5% / +11.2% ex-FCNR(B)) | balanced | ⚠️ FCNR-funded |

**Core vs non-core:** NII grew 9% YoY to ₹13,026 Cr. Q2 treasury income was ₹4,093 Cr (vs ₹1,086 Cr a year ago), mostly the NSE sale. Q2 recoveries of NPAs ₹1,240 Cr and upgrades ₹1,015 Cr vs write-offs ₹1,845 Cr (JM Financial); **recoveries from written-off accounts specifically were not found: Grey.** Data shows the cleanest book in a decade. **On the other hand:** returns are on a downtrend (ROE 17% → 13%) while credit cost is near a cycle low; normalisation plus ECL (~110 bps of CRAR, ~₹12,500 Cr per one summary) would compress ROE further.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / sovereign trust | Yes | GoI 63.97%; deposits treated as near risk-free | Stable |
| Scale / reach | Yes | ₹32.58 lakh Cr global business; large international franchise | Stable |
| Low-cost funding | Moderate | Domestic CASA 36.37%, better than Canara (26.4%) but falling 2 pp YoY | **Narrowing** |
| Switching costs / network | Weak | Commodity deposits and loans | — |
| Technology | No | Cyber incident Jul 2026; IT budget raised to 15% of operating profit | Catching up |

**If a rival got ₹1 lakh Cr:** it could not quickly copy the branch network or sovereign trust. **On the other hand:** that protects volume, not price; the 10-yr ROE of 10% shows the franchise earns around its cost of equity across a cycle.

## Gate 4 — Management ★★☆☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Q2 NIM 2.74% missed the 2.75–2.95% band; credit growth guidance raised to 13–15%; asset quality improved as guided |
| Capital allocation | Payout ~21–22%; monetised NSE stake; no equity raise since FY21 (equity capital flat at ₹1,036 Cr). Q2 windfall partly used for prudential provisions (positive) |
| **NMC Health settlement** | Paid **USD 600M (₹5,680 Cr)** in Jul 2026, without admitting liability, to end ADGM/London claims that the Abu Dhabi branch facilitated fictitious financing on fabricated invoices. The FY26 annual report reportedly said the bank had a strong chance of defending the case. A control failure (alleged) plus a disclosure gap: the main reason for 2 stars |
| Government influence | GoI owns 63.97%; board and MD/CEO appointed by government; dividends serve the owner's fiscal needs |
| Governance / regulators | RBI penalty ₹63.6 lakh (order 30 Jun 2026, KYC/fair-practices). Cyber incident (business email compromise; hacker claims 1TB leak) disclosed 27 Jul 2026, bank says no material impact; probe open. **Audit opinion text not read: Grey** |
| Runs without the CEO? | Yes, an institution; leadership rotates on government terms |

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value | History |
|---|---|---|
| PE, reported TTM | 7.9x (EPS ₹38.22) | — |
| **PE, underlying TTM** | **8.0x** (EPS ₹37.85, est.) | — |
| PE, band basis (FY26 EPS ₹38.38) | 7.9x | FY22–26 band: min 5.4x · p25 6.4x · **median 7.0x** · p75 7.6x · p90 9.5x · max 12.7x → **81st percentile** |
| Forward PE | 7.44x (stockanalysis) | — |
| P/B | 0.90x (BV ₹338) | FY-end: FY23 0.83x (ROE 15%) · FY24 1.14x (17%) · FY25 0.81x (16%) · FY26 0.77x (13%) |
| Dividend yield | 2.81% | — |

PE band: `tools/india_data.py pe-band`, NSE adjusted closes ÷ Screener consolidated FY EPS. Equity capital is flat at ₹1,036 Cr since Mar-21, so FY22–FY26 EPS needs no split/bonus adjustment; FV ₹2 since the 2014 split. The 10-yr series spans the FY18 QIP, the FY20 Vijaya/Dena merger (capital 530 → 925 → 1,036 Cr) and two loss years, so **10-yr profit CAGR (19%) and 5-yr (73%, from a depressed FY21 base) are not meaningful.**

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹37.85 underlying):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹303 |
|---|---|---|---|---|---|
| Bull | 12% | 8.5x | ₹53.2 | ₹452 | +49% (14.3%/yr) |
| Base | 8% | 7.0x | ₹47.7 | ₹334 | **+10% (3.3%/yr + 2.8% dividend = ~6.1%/yr)** |
| Bear | −5% | 5.4x | ₹32.5 | ₹175 | **−42%** |

- **Ceiling (bull):** 12% EPS growth matches the top of loan-growth guidance with no NIM loss or ECL drag; 8.5x is between the band's p75 and p90.
- **Floor (bear):** anchored on an absolute outcome: credit cost normalises above 1% and ECL is booked through the P&L, so EPS falls ~5%/yr; exit at the band minimum 5.4x (FY24/FY25 lows), ~0.44x of FY29 book (est.), close to the 2020 PSU de-rating.
- **P/B cross-check:** on the base case (8% growth, 78% retention), FY29 book ≈ ₹442 (est.) and ROE ≈ 10.8%. The base PE target implies 0.76x book, in line with FY26's 0.77x (at 13% ROE). Exiting at the FY23–FY26 P/B range of 0.77–0.83x gives ₹340–366, i.e. 3.9–6.5%/yr price + 2.8% = **6.7–9.3%/yr**. Those P/Bs were paid for 13–17% ROE, higher than the base implies, so the PE anchor governs.
- **Sensitivity (price only, %/yr):**

| | Exit 6.4x | Exit 7.0x | Exit 7.6x |
|---|---|---|---|
| 6% growth | −1.6 | 1.4 | 4.2 |
| 8% growth | 0.2 | **3.3** | 6.2 |
| 10% growth | 2.1 | 5.2 | 8.1 |

  Adding the 2.8% dividend gives ~1–11%/yr; **no cell reaches 12%**. At the 21 Dec intraday price (₹292) the base is 4.6% + 2.9% = ~7.5%/yr, still below 8%.
- **Entry for ~12%/yr on price alone to the base case:** ₹333.8 ÷ 1.12³ = **₹238 (est.)**, ~6.3x underlying EPS and ~0.70x current book.
- **Would you add if it halved?** At ~₹150 (~4x earnings, ~0.45x book), yes, provided the fall was not caused by an NPA or ECL shock.

## Gate 6 — Discipline

Not scored. The stock is up 22% in FY27 to date and within 7% of its 52-week high (₹325.50); 5-yr price CAGR +29.0%, 1-yr +5.2%. The "cheap PSU" label is doing the work; at the 81st percentile of its own PE band, it is not cheap.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% or rising | ✅ Clear: Government of India 63.97%, no pledge or NDU reported | Screener shareholding Dec-23 to Sep-26 (12 quarters) |
| Auditor resigned / qualified opinion | ⚪ Grey: not verified (RBI-appointed joint statutory auditors; FY26 AR not read) | — |
| Cash conversion (OCF/PAT) | n/a for banks | brief: financial track |
| Material related-party / group lending | ⚪ Grey: not verified | — |
| SEBI / ED / SFIO / CBI action against company | ✅ None found. NMC is a **settled civil claim**, not an agency fraud action; RBI penalty small; cyber probe open, no penalty | Web search 21 Dec 2026 |
| GSM list | ✅ Not plausible for an F&O stock with ₹371 Cr avg daily turnover; not checked directly | NSE bhavcopy |
| Dilution >25% in 3 yrs / below-market allotments | ✅ Clear: equity capital flat at ₹1,036 Cr since Mar-21 | Screener |
| ⚠️ Promoter holding down >10 pp in 3 yrs | ✅ Clear: flat at 63.97% for 12 quarters | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚠️ Contingent liabilities ₹8,63,069 Cr = **4.9x net worth**; mostly FX/derivative notionals and guarantees for a bank (not analysed), but NMC showed claims can crystallise. Standalone vs consolidated profit gaps (Q1 ₹1,278 vs ₹1,839 Cr; Q2 ₹6,532 vs ₹6,792 Cr) are explained by subsidiaries/associates | Screener, DSIJ |
| ⚠️ ASM / free float | ✅ Clear: ₹371 Cr avg daily turnover, 52.5% delivery | NSE bhavcopy |

---

## Key risks

1. **Valuation:** 81st percentile of its PE band with ROE falling; the base case does not clear 8%/yr.
2. **ECL transition (from 1 Apr 2027):** ~110 bps of CRAR (~₹12,500 Cr per one summary). Whether it goes through the P&L or reserves is unverified.
3. **Margin squeeze:** NIM 2.74% below guidance; domestic CASA down ~2 pp YoY; loan growth funded partly by FCNR(B) deposits (~USD 8.08B raised).
4. **Overseas and operational risk:** NMC ($600M) and the July 2026 cyber incident show control gaps outside the core domestic book.
5. **State control:** directed lending, government-appointed management, dividends sized for the owner.

---

## Mirror test

> "I'm buying Bank of Baroda at ₹303 because:
> 1. The business is gathering sovereign-trusted deposits and lending them across India and abroad; I understand it.
> 2. Its moat is scale and state backing, stable in volume but **narrowing in funding cost** (CASA falling).
> 3. Management is delivering on asset quality but just paid $600M to settle fraud-facilitation claims it said it could defend; **trust is impaired**.
> 4. The current price is **above** the base-case value for a 12% return (entry ~₹238); no margin of safety.
> 5. If I'm wrong, the downside is ~42% in a credit/ECL bear case; the 2.8% dividend cushions little."

**Lines 3 and 4 fail. Not a pass.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Bank of Baroda | ❌ Fail (no veto; base ~6.1%/yr < 8%) | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | Clean NPAs and strong capital, but ROE fading to 13%, NIM 2.74% and an NMC/cyber governance overhang; at 8.0x underlying PE (81st pct) and 0.90x book, the base case returns ~6%/yr. Watch list at ~₹238. |

**Gaps to close before acting:**
- Read the Q2 FY27 results PDF and investor presentation: official NIM, CASA, recoveries from written-off accounts, treasury breakdown, exact NSE gain and its tax.
- Confirm the NMC charge's tax treatment and the Q4 FY26 7% tax rate.
- Confirm whether the ₹1,300 Cr Q2 provision is ECL-related, and how the ECL transition will be booked.
- Read the FY26 annual report: auditor's report, contingent-liability breakdown, related parties.

> "Price is what you pay; value is what you get." — Warren Buffett

---

## Sources

- Screener.in, BANKBARODA consolidated: https://www.screener.in/company/BANKBARODA/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:BANKBARODA: https://stockanalysis.com/quote/nse/BANKBARODA/ (fetched 21 Dec 2026)
- NSE bhavcopy via `tools/india_data.py` (quote, pe-band, marketcap, history; data to 18 Dec 2026)
- Multibagg, Q2 FY27 concall (NSE gain, core operating profit ₹7,749 Cr, NIM, CASA, growth, guidance): https://www.multibagg.ai/market-pulse/articles/bank-of-baroda-core-profit-concall-cmw3e17oo007l2mphxy2ewxue
- Sovrenn, Q2 FY27 concall summary (ROE, ~₹3,100 Cr net NSE effect; internally inconsistent): https://www.sovrenn.com/knowledge/bank-of-baroda-q2-fy27-concall-13-15-credit-growth-guidance-outlook
- Search summaries, Q2 FY27 (CRAR/CET1, PCR, recoveries, treasury ₹4,093 Cr): JM Financial https://www.jmfinancialservices.in/market-news-and-insights/1742801 · PSU Connect https://www.psuconnect.in/financial/bank-of-baroda-q2-net-profit-jumps-36-to-6-532-cr · CompoundingAI https://compoundingai.in/market-news/bankbaroda-q2-fy27-results-analysis
- DSIJ, Q1 FY27 (NMC exceptional ₹5,680.23 Cr, GNPA, CRAR/CET1): https://insights.dsij.in/dsijarticledetail/bank-of-baroda-reports-72-yoy-decline-in-q1-fy27-standalone-profit-despite-improved-asset-quality-heres-why-58587
- NMC settlement: Bar & Bench https://www.barandbench.com/news/bank-of-baroda-pays-600-million-to-settle-nmc-health-fraud-litigation-in-abu-dhabi-london · Business Today https://www.businesstoday.in/latest/corporate/story/bt-explainer-why-bank-of-baroda-paid-600-mn-to-end-a-years-long-nmc-health-dispute-540808-2026-07-03 · Gulf News https://gulfnews.com/business/banking/bank-of-baroda-pays-600-million-to-settle-nmc-case-1.500594572
- RBI penalty (30 Jun 2026): https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=63082 · Cyber incident: Moneylife https://www.moneylife.in/article/bank-of-baroda-says-cyber-incident-stemmed-from-business-email-compromise-probe-underway-amid-claims-of-1tb-data-leak/81176.html
