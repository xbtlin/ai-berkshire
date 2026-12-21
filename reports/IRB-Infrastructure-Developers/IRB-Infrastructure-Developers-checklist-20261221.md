# IRB Infrastructure Developers — Buffett Pre-Purchase Checklist

**Ticker:** NSE: IRB · BSE: 532947 · **Data cut-off:** NSE close 21 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, results filed ~5 Nov 2026) · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March. Per-share figures are on the post-bonus basis (1:1 bonus allotted 2 Apr 2026; 1,207.74 Cr shares).

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY ZONE — no veto; base case ~11.9%/yr; business gate ★1

- **No veto fires.** Promoter encumbrance is now ~0.03% of promoter shares (the 10% NDU in Cintra's favour was waived on 30 Dec 2025 and secured no borrowing); 5-yr OCF/PAT is 114%.
- **Price ceiling:** base case (15% EPS growth, 16x exit) gives a 3-yr target of ₹21.66 = **10.87%/yr price CAGR + 0.98% dividend yield = 11.85%/yr** (12.13% if the ₹0.20 run-rate dividend, 1.26%, is used). That straddles the 12% line, so the ceiling is GREY at best on the conservative yield.
- **Flat-multiple test:** at today's 17.85x reported TTM PE, 15% EPS growth gives **14.99%/yr + 0.98% = 15.97%/yr**: clears 12%.
- **What lowers it regardless:** ROE ~5% (5-yr avg 5%, ROCE 7%), gross debt 18.6x TTM profit, net debt 9.8x. Even at a 12.1% base case this would not be a PASS on business quality (★1).
- **Stage-1 correction:** Yahoo's "avg ROE 12%" is an artefact of FY25, when ₹6,222 Cr other income (₹5,869 Cr in Q3 FY25, InvIT-related, est.) lifted PAT to ₹6,481 Cr. Underlying ROE is ~4–5%.

---

## Information richness: Grade A−

Listed since 2008, quarterly NSE/BSE filings, broad broker coverage. But the reported P&L mixes three different businesses (toll BOT/TOT, InvIT distributions, EPC construction) and is distorted by InvIT transfer gains, so headline ratios mislead (as the stage-1 screen showed).

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Price (21 Dec 2026) | ₹15.89 | ₹15.9 | ₹15.92 | ✅ (local NSE store ₹15.89) |
| Shares outstanding | 1,207.74 Cr | equity capital ₹1,208 Cr @ FV ₹1 | 12.08B | ✅; Trendlyne SHP implies 1,207.7 Cr |
| Market cap | ₹19,191 Cr | ₹19,192 Cr | ₹19,228 Cr | ✅ price × shares, 0.01% gap (`india_data.py marketcap`) |
| FY26 revenue | ₹7,648 Cr | 7,648 | 6,330 | ❌ 20.8% gap (stockanalysis appears to classify part of InvIT/construction income differently, est.); Q2 FY27 segment total ₹1,897 Cr matches Screener |
| TTM revenue | ₹7,833 Cr | 7,833 | 6,258 | ❌ 25.2% gap, same cause; not used in scoring |
| FY26 net profit | ₹850 Cr | 850 | 850 | ✅ |
| TTM net profit | ₹1,074 Cr | 1,074 | 1,074 | ✅ |
| TTM EPS | ₹0.89 | 0.89 | 0.89 | ✅ |
| Book value / share | ₹17.6 | 17.6 | — | single source; net worth ₹21,287 Cr (Sep 2026) |
| Dividend | ₹0.05/quarter post-bonus (~₹60 Cr) | yield 0.98% | ₹0.20, 1.26% | ⚠️ trailing vs run-rate; 0.98% used as headline |
| Borrowings (Sep 2026) | ₹19,992 Cr gross; ~₹10,500 Cr net | 19,992 | — | net debt per company Q2 deck (via Multibagg) |
| Promoter holding | 31.18% (Sep 2026), up from 30.42% | ✅ | Trendlyne 31.18% | ✅ |

H1 FY27 (Multibagg summary of Q2 deck): total income ₹4,117 Cr (+4%), EBITDA ₹2,290 Cr (+15%), PAT ₹567 Cr (+65%); finance cost down 10%; toll revenue +~25%. No exceptional items identified in Q2.

---

## Gate 1 — Circle of competence ★★★☆☆

- **How it makes money:** builds highways (EPC, ~43% of Q2 segment revenue at 15% margin), collects tolls on its own BOT/TOT concessions (90% EBITDA margin), and recycles mature assets into two InvITs (public IRB InvIT; private InvIT with GIC), keeping a stake, distributions and O&M/EPC work.
- **In 10 years:** almost certainly still building and tolling Indian roads; concessions are 15–30 years.
- **Key variables:** traffic and WPI-linked toll tariffs, cost of debt, NHAI's award pipeline (TOT/BOT bidding), valuations at which assets move to InvITs.
- **Why not higher:** consolidation accounting around the InvITs (deconsolidation gains, JV receivables) makes earnings hard to read; profit is a small residual after interest and depreciation.

## Gate 2 — Is it a good business? ★☆☆☆☆

| Metric | IRB | Standard | Pass? |
|---|---|---|---|
| ROE (5-yr) | 5% (Screener); TTM 5.1% on book ₹17.6 | >15% | ❌ |
| Operating margin | 55% TTM OPM (no COGS-based gross margin for a toll operator) | >40% | ✅ on OPM, but eaten by interest + D&A |
| FCF ≈ net profit | 5-yr OCF/PAT 114% (FY22–26: OCF ₹10,251 Cr vs PAT ₹9,018 Cr); CFI absorbs much of it | ≈100% | ✅ partly |
| Capex intensity | Very heavy: concession capex is the business | asset-light | ❌ |
| Debt / net profit | 18.6x gross (₹19,992 / ₹1,074 Cr); 9.8x net | <3 years | ❌ |

One-and-a-half of five pass. ROE has been 4–9% for a decade (10-yr avg 6%). Interest (₹1,668 Cr TTM) consumes ~39% of operating profit.

**On the other hand:** management's FY26–30 plan targets >14% "cash return on equity", 25% PAT CAGR and net debt/equity falling from 0.6x toward zero; net debt is already down from ₹12,500 Cr to ₹10,500 Cr in a year, and CARE upgraded IRB to AA. Book ROE understates cash returns because toll assets are depreciated fast. These are management targets, not results.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Concession monopoly | Yes, per asset | Each toll road is a 15–30-year local monopoly with WPI-linked tariffs | Stable; ends at concession expiry |
| Scale / cost | Yes | ~₹80,000 Cr assets under management; in-house EPC; Cintra (Ferrovial) and GIC as anchor shareholders lower its cost of capital | Widening (ratings upgrades) |
| Switching costs | No | — | — |
| Network effects | No | — | — |
| Technology | No | — | — |

**If a competitor got ₹10,000 Cr:** it could win TOT/BOT bids; the bidding itself competes away excess returns, which is why ROE is low. **On the other hand:** existing concessions are irreplaceable for their term, and the InvIT recycling platform is hard to replicate quickly.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | 10-yr profit CAGR 3%, sales CAGR 4%; recent delivery better (H1 FY27 PAT +65%) |
| Capital allocation | InvIT recycling has unlocked equity (₹2,700 Cr in Q2 FY27); dividends restarted at ~₹60 Cr/quarter. But a decade of low ROE |
| Shareholder alignment | Mhaiskar family via IRB Holding 31.18%, rising since Mar 2026; Cintra 19.86%, GIC (Bricklayers) 16.94% |
| Governance | Auditor MSKA & Associates LLP; FY26 standalone opinion unmodified, no emphasis of matter. CARO ix(d): ₹3,969 Cr of short-term funds used for long-term purposes (standalone). Historic CBI cases against the CMD (RTI-activist murder: clean chit; Maval land case: discharged per press); current appellate status not verified |
| Runs without the CEO? | Largely founder-run (Virendra Mhaiskar, CMD); strategic partners add oversight |

⚠️ CARO ix(d) explained: funding long-term concession/JV investments with short-term borrowings is a liquidity mismatch, not a fraud finding; the same report finds no material uncertainty over meeting liabilities due within a year.

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value |
|---|---|
| PE, reported TTM | 17.85x (`financial_rigor.py verify-valuation`) |
| Forward PE | 14.6x (stockanalysis consensus) |
| PB | 0.90x |
| Dividend yield | 0.98% (Screener) / 1.26% (run-rate ₹0.20) |
| Earnings yield | 5.6% |

**PE band (`india_data.py pe-band`, NSE adjusted prices ÷ Screener EPS, FY16–FY26, FY25 omitted as one-off):** min 2.0x, p10 4.4x, p25 6.1x, median 13.2x, p90 60.1x, max 88.2x. Today 22.7x on FY26 EPS (54th pct). The band carries little meaning: FY21–24 EPS was depressed (₹0.17–0.60), pushing PEs to 30–88x, while FY18–20 high-debt years traded at 2–6x.

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹0.89 TTM):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹15.89 |
|---|---|---|---|---|---|
| Bull | 25% (management's plan) | 22x | ₹1.74 | ₹38.2 | +141% |
| Base | 15% | 16x | ₹1.35 | ₹21.7 | +36% (10.87%/yr) |
| Bear | 2% | 7x | ₹0.94 | ₹6.6 | −58% |

- **Ceiling check (bull):** 25% a year takes revenue to ~₹15,299 Cr (est.); management's own AUM plan (₹80,000 → ₹1,40,000 Cr by FY30) is consistent with that, but it assumes full delivery plus a re-rating. Aggressive.
- **Floor check (bear):** 7x sits between the band's p10 (4.4x) and p25 (6.1x)–median, matching FY18–20, when debt was high and traffic weak; EPS ~flat assumes toll growth offset by higher interest or weaker InvIT valuations.
- **Base-case return:** 10.87% price CAGR + 0.98% yield = **11.85%/yr** (12.13% with 1.26%). **Flat multiple (17.85x):** 14.99% + 0.98% = **15.97%/yr**.
- **Entry price for 12%/yr in the base case:** price-only ₹21.66 ÷ 1.12³ = **₹15.42** (est.); including the 0.98% yield, ₹21.66 ÷ 1.1102³ = ₹15.83 (est.), essentially today's price.
- **Would you add if it halved?** At ~₹8 it would be ~0.45x book and ~9x earnings: yes, if the deleveraging holds.

## Gate 6 — Discipline

Not scored. The stock is −23% over one year and −8.5%/yr over three, so this isn't a FOMO moment. The thesis depends on management's 25% PAT plan; buying on a target you can't verify is the risk.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge / encumbrance >25% or rising | ✅ Clear: pledge 0.03% of promoter holding (Sep 2026), falling from 55.45% (Mar 2025). The 10% NDU in favour of Cintra under the investment agreement (secured no borrowing) was waived 30 Dec 2025; post-event encumbrance nil | Trendlyne SHP history; Investywise report of Reg 31 release. NSE SHP PDF not read directly |
| Auditor resigned / qualified opinion | ✅ FY26 standalone opinion unmodified (MSKA, 20 May 2026); ⚪ consolidated opinion not read | IndiaInfoline auditor's report text |
| Cash conversion: 5-yr OCF < 50% of PAT | ✅ Clear: 114% (FY22–26) | Screener |
| Receivable days rising faster than revenue | ✅ Clear: debtor days 93 (FY23) → 7 (FY26) | Screener |
| Material related-party / group lending | ⚪ Grey: standalone shows ₹3,853 Cr receivable from a JV (the private InvIT, est.) + ₹1,223 Cr loans to subsidiaries/JVs (~18–24% of net worth). Counterparties appear to be IRB's own JV, not promoter entities, but the RPT note was not read | AR KAM via IndiaInfoline |
| SEBI / ED / SFIO / CBI action | ⚪ Grey: no SEBI order found; old CBI cases closed/discharged per press; current appellate status not verified | web search |
| GSM list | ✅ Not expected (Nifty 500, ₹14 Cr daily turnover); list not checked directly | — |
| Dilution | ✅ Clear: share count changed only by the 1:1 bonus in last 3 years; 2021–22 preferential issue to GIC is >3 years ago | Screener, NSE store |
| ⚠️ Promoter holding down >10 pp in 3 years | ✅ Clear: 34.39% → 31.18% (−3.2 pp) | Screener |
| ⚠️ Contingent liabilities / standalone-consolidated gap | ⚪ Grey: not read | — |
| ⚠️ ASM / free float | ✅ Clear | — |

---

## Key risks

1. **Leverage and rates:** ₹20,000 Cr gross debt against ₹1,074 Cr profit; a rate rise or traffic slowdown flows straight to EPS.
2. **Accounting complexity:** InvIT transfer gains, JV receivables and fair-value items can make reported profit swing by multiples (FY25).
3. **Bid competition:** TOT/BOT auctions cap returns; aggressive bids for growth would keep ROE low.
4. **Execution on the 25% plan:** the base case already assumes 15%; missing it leaves the stock dead money at ~5% ROE.
5. **Key-person/governance history:** founder-run, with past CBI probes (closed per press, status not verified).

---

## Mirror test

> "I'm buying IRB at ₹15.89 because:
> 1. The business is building and tolling Indian highways and recycling them into InvITs; I understand it, though the accounting is complex.
> 2. Its moat is per-asset concession monopolies plus scale and cheap capital, stable.
> 3. Management is a founder with strong partners (Cintra, GIC), reasonably trustworthy.
> 4. The price is ~0.9x book and ~18x earnings — **about fair value on the base case, no discount.**
> 5. If I'm wrong, the bear case is −58%, not controlled given the leverage."

**Lines 4 and 5 don't hold. Not passed.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| IRB Infrastructure | ❓ Grey | ★★★☆☆ | ★☆☆☆☆ | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | Deleveraging toll-road platform at 0.9x book, but a ~5% ROE business; base case ~11.9%/yr. Revisit if ROE climbs above 10% or price nears ₹12–13 (est.). |

**Gaps to close before acting:** read the Sep-2026 NSE shareholding PDF (encumbrance columns), the FY26 consolidated auditor's report, RPT and contingent-liability notes; reconcile the Screener/stockanalysis revenue gap.

> "The best business is one with a high return on capital that can use lots of capital at high returns." — Warren Buffett. IRB uses lots of capital; the returns aren't there yet.

---

## Sources

- Screener.in, IRB consolidated: https://www.screener.in/company/IRB/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:IRB: https://stockanalysis.com/quote/nse/IRB/ (fetched 21 Dec 2026)
- Local NSE bhavcopy store: `tools/india_data.py quote / pe-band / marketcap IRB` (data to 21 Dec 2026; bonus 2026-03-30 x0.5, split 2023-02-22 x0.1 applied)
- Trendlyne shareholding, Sep 2026: https://trendlyne.com/equity/share-holding/644/IRB/30-09-2026/irb-infrastructure-developers-ltd/
- Investywise, NDU release 30 Dec 2025: https://www.investywise.com/?p=33583
- Multibagg, Q2 FY27 deck summary: https://www.multibagg.ai/market-pulse/articles/irb-q2fy27-profit-debt-ppt-cmw5l73uc00602bnxvgvqnt0u
- IndiaInfoline, FY26 standalone auditor's report: https://www.indiainfoline.com/company/irb-infrastructure-developers-ltd/reports/auditors-report
- Business Standard, CBI clean chit (2014): https://www.business-standard.com/article/companies/cbi-gives-clean-chit-to-irb-infra-on-rti-activist-murder-114081100952_1.html
- DNA, Maval land case discharge: https://www.dnaindia.com/india/report-maval-land-scam-case-cbi-special-court-discharges-irb-s-virendra-mhaiska-2598784/amp
