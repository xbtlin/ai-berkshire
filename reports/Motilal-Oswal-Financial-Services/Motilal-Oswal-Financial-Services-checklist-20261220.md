# Motilal Oswal Financial Services (MOFSL) — Buffett Pre-Purchase Checklist

**Ticker:** NSE: MOTILALOFS · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, filed 29 Oct 2026; Q3 FY27 not due until mid-Feb 2027) · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March. Per-share figures on the post-bonus basis (3:1 bonus, ex-date 10 Jun 2024; ₹1 face value). Track: financial (broker / AMC / wealth / housing finance).

> For research and learning only. Not investment advice.

---

## Verdict: ❌ FAIL (no veto; Gate 5 fails, Gate 4 weak)

- **No India red-flag veto fired.** Promoter encumbrance 0% (FY26 annual declaration, secondary source); no open fraud-type SEBI action found. One SEBI adjudication (order placement, SCN May 2025) is shown as pending settlement on an undated company page; a 19 Mar 2026 settlement filing could not be read.
- **Margin of safety: none.** 29.4x reported TTM EPS, 30.6x operating EPS (est.), 5.1x book — the highest P/B at any fiscal year-end since FY20 (intra-year it peaked higher, ~5.8–7.3x in FY25, est.). Base case **+9.4% over 3 years (~3%/yr)**; bear case −66%.
- **Management drag:** a 2025 settled SEBI case alleged MOFSL was "attempting to create supporting documents after the execution of trades"; a 2026 settlement covered its AMC keeping investors' penal exit loads. Settled without admission, so no veto, but Gate 4 drops to ★2.
- **What a pass needs:** a price near **₹1,026 (est.)** (base case ~12%/yr), plus a clean run on regulatory conduct.

---

## Information richness: Grade A

Long listing history (NSE prices in the local store from FY2018), quarterly press releases with segment PAT, concall summaries. Consensus trap: "financialisation of savings" makes every Indian capital-markets stock look like a compounder; reported PAT here also carries a large treasury mark-to-market swing (Q4 FY26 reported loss of ₹219 Cr vs operating PAT ₹661 Cr).

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Share price (18 Dec 2026) | ₹1,316.70 | ₹1,308 (21 Dec intraday) | ₹1,307.90 (21 Dec intraday) | ✅ NSE bhavcopy, local tool |
| Shares outstanding | 60.35 Cr (Yahoo) | 60.47 Cr implied (mcap ÷ price) | 60.23 Cr | ✅ spread 0.4%; equity capital ₹60 Cr at ₹1 FV |
| Market cap | ₹79,468 Cr (Yahoo count) | ₹79,089 Cr | ₹78,778 Cr | ✅ `india_data.py marketcap`: 0.66–0.67% gap, explained by the 21 Dec intraday price |
| TTM revenue | ₹11,255 Cr | 11,255 | ₹9,653 Cr | ⚠️ 17% gap: definitional (gross vs net revenue not reconciled); not used in valuation |
| TTM reported PAT | ₹2,702 Cr | 2,702 | ₹2,699 Cr | ✅ |
| TTM reported EPS | ₹44.80 | 44.80 | ₹43.97 | ✅ 1.9% gap |
| TTM operating PAT (ex-treasury) | **₹2,599 Cr** | — | — | Company press releases: FY26 2,360 − H1 FY26 1,088 + H1 FY27 1,327 |
| Book value / share | ₹258 | 258 | — | Net worth ₹15,541 Cr (Sep 2026) |
| Borrowings (Sep 2026) | ₹26,842 Cr | 26,842 | — | 1.73x net worth (Mar 2025: 14,732) |
| Treasury book | ₹11,346 Cr | — | — | Press release; 73% of net worth |
| Dividend | ₹6/share, yield 0.46% | 0.46% | ₹6 | ✅ |
| Promoter holding | 66.70% (Sep 2026) | ✅ | — | pledge 0% (see red flags) |

**Stage-1 checks:** PE 42.5x = price ÷ FY26 EPS ₹31.06 (42.4x); FY26 EPS was depressed by treasury MTM. TTM PE is 29.4x. Profit CAGR 26% is Screener's 3-yr figure; the 5-yr is **7%** (FY21 base had large gains). Avg ROE 20% vs Screener 5-yr 22%, last year 16%. OCF/NI −1.07 is meaningless here (margin funding and client money).

**Q2 FY27 (press release, 29 Oct 2026):** operating PAT ₹718 Cr (+29% YoY, +18% QoQ); total PAT incl. OCI ₹1,070 Cr; H1 operating PAT ₹1,327 Cr (+22%). Asset management PAT ₹304 Cr (+69%), now 43% of operating PAT. ARR (recurring revenue) share 66%. AA+/Stable from CRISIL, ICRA, India Ratings.

---

## Gate 1 — Circle of competence ★★★☆☆

- **How it makes money:** five businesses under one balance sheet. (1) Asset management: MF/PMS/AIF fees on ~₹2.23 lakh Cr AUM. (2) Private wealth: fees on ~₹3 lakh Cr AUM, plus a ₹7,333 Cr lending book. (3) Retail broking/distribution: 7.9% ADTO share, ₹9,600+ Cr margin-trade funding book. (4) Capital markets: institutional equities and investment banking. (5) Housing finance: ₹6,476 Cr AUM. On top sits an ₹11,346 Cr treasury book, largely invested in its own funds, marked to market.
- **In 10 years:** very likely still a top-5 Indian wealth/asset manager and broker.
- **Key variables:** equity market levels and flows (AUM fees and broking volumes), fund performance (opinion: MO's funds have a concentrated, growth-heavy style), SEBI rules on F&O and fees, credit quality of margin/wealth lending, treasury MTM.
- **Why 3 stars:** each business is understandable, but the consolidated P&L mixes fee income, a lending spread and treasury MTM; reported PAT swings by ₹1,000+ Cr a quarter for reasons unrelated to operations.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | MOFSL | Standard | Pass? |
|---|---|---|---|
| ROE | 5-yr 22%, 3-yr 23%, FY26 16% (Screener); TTM operating ROE ~17% (est.: 2,599 / 15,541) | >20% | ✅ average; ⚠️ falling as treasury book grows |
| Operating margin | OPM 45% TTM (5,116 / 11,255), 41% FY26, 55% FY25 | >40% | ✅ |
| Earnings quality (OCF/PAT N/A) | Operating PAT ₹2,599 Cr vs reported ₹2,702 Cr TTM (+4%); FY26 reported 1,872 vs operating 2,360. 66% of revenue recurring (ARR). Payout 9–19% FY24–26 | recurring, cash-backed | ✅ fee core; ⚪ treasury MTM is volatile but cumulative |
| Capex intensity | Low (capex ₹89–284 Cr/yr, Yahoo) | asset-light | ✅ |
| Leverage | Borrowings ₹26,842 Cr = 1.73x net worth, up 82% in 18 months; debtor days 105 → 158 (FY25 → FY26) | moderate | ⚠️ funds MTF, wealth lending, HFC |

Fee businesses are excellent (asset management PAT +69%). **On the other hand:** the group is becoming more of a lender. Segment loan books in the press release (wealth management ₹10,197 Cr incl. MTF, private wealth ₹7,333 Cr, HFC ₹6,476 Cr) sum to ₹24,006 Cr (est.; group MTF ₹9,600+ Cr may overlap); they grew 24–90% YoY, far faster than fee income, funded by debt. Wealth management PAT +3% and capital markets PAT −5% YoY in Q2 FY27. HFC GNPA 1.5%, NNPA 0.9% (press release); concall summary says management expects 1.1–1.2% in H2. (A concall summary's "~₹18,000 Cr total lending book" does not reconcile with these segment figures: flagged.)

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / distribution | Yes | 7.9% overall ADTO share in retail broking; 2,400+ distributors with >₹1 Cr flows (concall summary) | Stable |
| Fund performance / flows | Partial | MF net-flow share 4.0% in Q2, 6.0% in Sep 2026 vs 2.7% AUM share; SIP share 4.3% | Widening now; performance-dependent |
| Switching costs | Medium | Wealth clients (443 RMs) and PMS/AIF lock-ins; broking clients switch easily to discount brokers | Mixed |
| Scale / full stack | Yes | Broking + AMC + PWM + IB + custodian licence (ops from Q4 FY27) | Widening |
| Cost advantage | No | Discount brokers undercut on price (opinion, not sourced this session) | — |

**If a competitor got ₹10,000 Cr:** a new AMC or broker can be built (opinion: several fintech brokers have done so in the last decade); MO's edge is brand, its private-wealth relationships and investment track record — real but replicable over a decade. **On the other hand:** active-fund flows follow recent performance, and a period of under-performance could reverse them (opinion).

## Gate 4 — Management ★★☆☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | 10-yr operating PAT CAGR 33%, EPS CAGR 26% (company claim, press release); FY26 operating PAT record ₹2,360 Cr |
| Capital allocation | Three buybacks, no equity dilution in a decade (company claim; share count +2% FY23→now, ESOPs). Treasury book compounded 41% since inception (company claim). Low payout (9–19%) and rising leverage |
| Alignment | Founder-led: Motilal Oswal is MD & CEO (press release); promoters 66.70%. Holding down 2.0 pp in 2 years (partly reclassification of promoter-group members to public, per ScanX) |
| Governance / conduct | **Front-running case (settled Sep 2025, ₹34.85 lakh):** SEBI's SCN alleged MOFSL did not keep proper records of client order instructions and was "attempting to create supporting documents after the execution of trades" (clients' alleged front-running, Chaturvedi group). **AIF/AMC settlement (approved Jan 2026, ₹38.76 lakh):** the investment manager kept penal exit loads (₹8.69 Cr from 109 investors) instead of crediting the scheme; no distributor action on mis-selling complaints. **Pending (per an undated company litigation page):** SCN 28 May 2025 on order placement (thematic inspection Jan–Sep 2024), settlement application filed; an NSE filing of 19 Mar 2026 titled "Intimation SEBI Settlement Order" may close it but could not be read (site timed out). Smaller fines: ₹7 lakh (complaints, Jan 2025), ₹3 lakh (terminals/APs, Jun 2025), ₹10 lakh (KYC, with KFin). Auditor opinion: **Grey, not verified** |
| Runs without the founders? | Partly: professional heads in each business, but culture and capital allocation are founder-driven |

Two stars: strong builders, but repeated conduct findings in client-facing businesses, including one (post-trade documents) that goes to integrity rather than process. Why no veto: it was an allegation about the broking entity's order records, settled without admission, with no finding against the promoters and no fraud or fund-diversion charge.

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value |
|---|---|
| PE, TTM reported | **29.4x** (`verify-valuation`; Screener 29.3x, stockanalysis 29.7x) |
| PE, TTM operating EPS ₹43.07 (est.) | 30.6x |
| PE on FY26 EPS (band basis) | 42.4x, 90th percentile — inflated by MTM-depressed FY26 EPS |
| Forward PE | 23.5x (stockanalysis consensus) |
| P/B | **5.1x** vs fiscal year-end 1.45x (FY23), 2.84x (FY24), 3.33x (FY25), 2.96x (FY26), 2.1–2.4x (FY20–22) (est., Screener net worth ÷ ~59–60 Cr shares) |
| Dividend yield | 0.46% |
| Earnings yield | 3.4% |

**PE band** (`india_data.py pe-band`, NSE prices Apr 2018–Dec 2026 ÷ Screener reported FY EPS): min 6.3x, p25 11.3x, **median 19.2x**, p75 30.3x, p90 43.2x. Reported EPS swings with treasury MTM (FY20 ₹3.10, FY23 ₹15.74), so the band is noisy; the P/B series above is the cleaner signal: today is above every fiscal year-end since FY20, though below the FY25 intra-year peak (₹1,064 high ÷ book: 5.75x on Mar-25 book, 7.26x on Mar-24 book, est.).

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base = TTM operating EPS ₹43.07 (est.), ex-treasury):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹1,316.70 |
|---|---|---|---|---|---|
| Bull | +22%/yr | 30x | ₹78.21 | ₹2,346 | +78.2% |
| Base | +15%/yr | 22x | ₹65.50 | ₹1,441 | **+9.4%** |
| Bear | −5%/yr | 12x | ₹36.93 | ₹443 | **−66.3%** |

- **Ceiling check (bull):** 22%/yr takes operating PAT to ~₹4,720 Cr (est.), below the 33% 10-yr CAGR; needs AUM +25%/yr and no SEBI fee cuts. Plausible, not conservative.
- **Floor check (bear):** a flat-market, outflow cycle like FY23 (reported EPS −28%) and a 12x multiple, just above the band's p25 (11.3x); treasury MTM would deepen the reported fall. ₹443 is 1.72x today's book (calc), near the FY23 year-end 1.45x.
- **Base exit 22x** sits slightly above the 19.2x median for a higher recurring share (opinion).
- **Entry for ~12%/yr to the base case:** ₹1,441 ÷ 1.12³ = **₹1,026 (est.)**.
- **Treasury sensitivity:** the multiples above apply to ex-treasury EPS and give the ₹11,346 Cr treasury book (₹188/share) no separate value. Adding it at book: (₹1,441 + ₹188) ÷ 1.12³ = **₹1,160 (est.)** — still 12% below today's price, so the verdict is unchanged.
- **Add if it halved?** At ~₹658 it would be ~15x operating EPS and ~2.55x book — reasonable, provided the regulatory record does not worsen.

## Gate 6 — Discipline

Not scored. Stock is 1% below its 52-week high, +51.7% in a year, 61.9% CAGR over 3 years (adjusted, local tool). Analyst consensus target ₹1,197 is 9% below the price. Classic FOMO conditions.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge / encumbrance >25% or rising | ✅ Clear: 0% — promoter group's FY26 annual declaration of no encumbrance; MarketsMojo 0% (Jun 2026). Sep-26 shareholding pattern not read | NSE filing via search summary; MarketsMojo |
| Auditor resigned / qualified opinion | ⚪ Grey: not verified | — |
| Cash conversion (OCF < 50% PAT) | N/A (financial track): OCF swings with MTF book and client money; operating PAT within 4% of reported TTM | Screener, press release |
| Material related-party / group lending | ⚪ Grey: not verified (treasury invests in group-managed funds; disclosed) | — |
| SEBI / ED / SFIO action for fraud etc. | ✅ None open found. Settled: front-running-linked record-keeping (₹34.85 lakh), AIF exit loads (₹38.76 lakh). Pending per undated company page: order-placement SCN (settlement filed; 19 Mar 2026 settlement filing not read) | SEBI order, Outlook Business, company litigation page |
| GSM list | ✅ F&O stock, ₹175 Cr daily turnover; list not checked directly | local NSE tool |
| Dilution | ✅ ~+2% shares in 3 years (ESOPs) | Yahoo/Screener |
| ⚠️ Promoter holding falling | ✅ −2.0 pp in 2 years (<10 pp) | Screener |
| ⚠️ Contingent liabilities / standalone gap | ⚪ Grey: not checked | — |
| ⚠️ ASM / free float | ✅ Clear | — |

---

## Key risks

1. **Market-cycle beta:** AUM fees, broking and IB all fall together in a bear market, and the treasury book (73% of net worth) is marked to market on top.
2. **Leverage creep:** borrowings +82% in 18 months to fund MTF and wealth lending; a sharp market fall tests margin-loan collateral.
3. **Regulatory conduct:** repeated SEBI findings, one pending; another adverse order would hurt a trust-based wealth franchise.
4. **SEBI fee / F&O rules:** any cut to MF expense ratios or further F&O curbs would hit the two largest profit pools; the press release already cites "several regulatory changes" as headwinds for wealth management (PAT +3% YoY).
5. **Fund performance reversal:** MO's flow share (6% in Sep 2026 vs 2.7% AUM share) likely depends on recent returns (opinion).

---

## Mirror test

> "I'm buying MOFSL at ₹1,317 because:
> 1. The business is a full-stack Indian wealth, asset-management and broking house; I understand the parts, less so the treasury swings.
> 2. Its moat is brand and distribution, widening in asset management, stable in broking.
> 3. Management are proven builders, but with repeated settled conduct findings — trust is qualified.
> 4. The current price is about ___ of intrinsic value — **cannot be completed.** Base case ~3%/yr for 3 years.
> 5. If I'm wrong, the downside is ~66% in a flat-market, de-rating cycle."

**Lines 3 and 4 fail. Fail.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| MOFSL | ❌ Fail (no veto) | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | Fast-growing asset/wealth franchise at 5.1x book (highest FY-end level since FY20) and ~31x operating EPS (est.); base case +9% in 3 years. Watch list: ~₹1,026 (est.). |

**Gaps to close before acting:** FY26 annual report (auditor opinion, contingent liabilities, related-party note), Sep-2026 shareholding pattern (encumbrance), outcome of the May 2025 order-placement SCN (read the 19 Mar 2026 NSE settlement intimation), group lending-book reconciliation and MTF collateral quality.

> "It takes 20 years to build a reputation and five minutes to ruin it." — Warren Buffett

---

## Sources

- Screener.in, MOTILALOFS consolidated: https://www.screener.in/company/MOTILALOFS/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:MOTILALOFS: https://stockanalysis.com/quote/nse/MOTILALOFS/ (fetched 21 Dec 2026)
- MOFSL Q2 FY27 press release (29 Oct 2026): https://www.motilaloswal.com/content/dam/mofsl-website-adobe/press-release-pdf/mofsl-q2fy27-press-release.pdf
- FY26 operating PAT ₹2,360 Cr / Q4 ₹661 Cr: https://www.investywise.com/motilal-oswal-financial-services-q4fy26-audited-financial-results/ (search summary)
- Q1 FY27 operating PAT ₹609 Cr: https://equitybulls.com/category.php?id=373406 (search summary)
- Q2 FY27 concall summary: https://www.sovrenn.com/knowledge/motilal-oswal-financial-services-q2-fy27-concall-rs-1-61-lakh-cr-amc-aum-outlook
- SEBI settlement order, Motilal Oswal AIF / AMC (Apr 2026): https://www.sebi.gov.in/sebi_data/attachdocs/apr-2026/1776767506470.pdf
- Outlook Business, front-running settlement: https://www.outlookbusiness.com/corporate/motilal-oswal-pays-3485-lakh-to-settle-front-running-case-with-sebi
- MOFSL pending SEBI proceedings: https://galaxy.motilaloswal.com/ResearchAnalyst/PublishViewLitigation.aspx
- Promoter encumbrance (FY26 declaration, reclassification): https://scanx.trade/stock-market-news/companies/motilal-oswal-reclassifies-promoter-group-members-to-public-category/42822777; https://www.marketsmojo.com/stocks-analysis/financial-shareholding/motiloswalfin-646799-0 (search summaries)
- Local NSE bhavcopy store, `tools/india_data.py quote / history / marketcap / pe-band MOTILALOFS` (data to 18 Dec 2026)
