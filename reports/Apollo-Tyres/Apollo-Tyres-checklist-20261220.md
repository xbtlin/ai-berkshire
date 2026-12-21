# Apollo Tyres — Buffett Pre-Purchase Checklist

**Ticker:** NSE: APOLLOTYRE · BSE: 500877 · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026, results filed 4 Nov 2026) · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March. Screen track: standard (Auto Parts). Stage-1 verdict: PASS.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY — no veto; price caps it at Grey

- **No veto fires.** 5-yr OCF/PAT is **224%**, promoter pledge is **0%** (Sep 2026). The FY26 annual audit opinion is reported as **unmodified** in a search summary of the NSE filing, but the filing itself could not be fetched (Grey: not verified).
- **Base-case return: 7.47%/yr price CAGR + 1.37% dividend yield = ~8.8%/yr** → inside the 8–12% band, so **Grey at best**. Thin cushion: the verdict flips to Fail at a base exit PE below ~17.6x or EPS growth below ~7.2%/yr.
- **Weak spots:** 5-yr average ROE ~10%, margins down 4 points in Q2 FY27 on a ~25% raw-material spike, capex stepping up to ₹3,500 Cr in FY27 with TTM free cash flow negative (−₹95 Cr).
- **What a pass needs:** a price near **₹388** (est.), where the base case gives ~12%/yr, or evidence that EBITDA margin recovers to ~14–15% while the new capacity fills.

---

## Information richness: Grade A

Listed for decades, 25 sell-side analysts (stockanalysis), quarterly filings and concall transcripts on NSE/BSE and the company site. Consensus trap: "India replacement tyre demand + Europe restructuring done" is the sell-side story; the reported numbers are noisy with one-offs (Enschede closure, a ₹574 Cr tax reversal), which makes the true earnings run-rate easy to misread.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Share price (18 Dec 2026) | ₹439.10 (NSE store) | ₹440 | ₹439.75 (21 Dec, intraday) | ✅ |
| Shares outstanding | 63.51 Cr | equity capital ₹64 Cr at FV ₹1 | 635.10M | ✅ two sources |
| Market cap | ₹27,887 Cr (price × shares) | ₹27,932 Cr | ₹27,929 Cr | ✅ 0.16% gap (`india_data.py marketcap`) |
| FY26 revenue | ₹28,471 Cr (+9%) | 28,471 | 284,706M | ✅ 0.00% |
| TTM revenue | ₹30,445 Cr | 30,445 | 304,447M | ✅ |
| FY26 net profit (reported) | ₹1,372 Cr | 1,372 | 13,724M | ✅ |
| TTM net profit (reported) | ₹1,743 Cr | 1,743 | 17,427M | ✅ |
| TTM net profit, underlying (est.) | **₹1,527 Cr** | — | — | reported − ₹574 Cr tax reversal + ₹338 Cr Q4 FY26 exceptional (after tax) + ~₹20 Cr Q2 FY27 restructuring (₹27 Cr pre-tax). Q3 FY26 (−₹27 Cr pre-tax) and Q1 FY27 (+₹24 Cr pre-tax) exceptionals (sovrenn) net to ~+₹2 Cr after tax (est.), left out as immaterial |
| Underlying EPS (TTM, est.) | **₹24.04** | — | — | ₹1,527 Cr ÷ 63.51 Cr |
| Book value / share | ₹276 | ₹276 | — | single source |
| Dividend (FY26) | ₹6.00 (₹3.50 interim + ₹2.50 final) | yield 1.35% | ₹6.00 | ✅ company release |
| Borrowings (Sep 2026) | ₹4,316–5,513 Cr | 5,513 | — | multibagg ₹4,316 Cr; gap likely leases, **not reconciled** |
| Net debt / EBITDA | 0.9x (Sep 2026) | — | — | management, via multibagg (secondary) |
| Promoter holding | 36.93%, flat since Jun 2025 | 36.93 | Trendlyne 36.93 | ✅ |
| Promoter pledge | 0.0% (Sep 2026) | — | Trendlyne | ✅ "Promoters released all pledges in Sep 2026 qtr" |

**Profit-quality note.** FY26 reported ₹1,372 Cr includes a **₹574 Cr one-off deferred-tax reversal** (move to the 25% concessional regime) and **₹742 Cr after-tax restructuring/impairment** (Enschede plant closure, Netherlands), per the company's Q4 FY26 release. Underlying FY26 ≈ ₹1,540 Cr (est.). The move to a 25% tax rate is a permanent benefit to future profits; the reversal itself is not. H1 FY27 PAT was ₹641 Cr (annualised ~₹1,282 Cr), below the underlying TTM, because Q2 FY27 EBITDA margin fell to **10.7%** (from ~15%) as India raw-material costs rose ~25% since April 2026.

**Share-count / bonus check.** Equity capital ₹51 Cr (FY17) → ₹57 Cr (FY18) → ₹64 Cr (FY21), i.e. fresh equity issues (reasons not verified this session), not bonuses; unchanged since FY21. Face value ₹1; `india_data.py quote` lists no split/bonus in the last 5 years (the NSE action CSV was not found in this checkout to grep). Screener EPS history used as-is.

**PE gap:** Screener shows 13.5x; reported TTM EPS ₹27.44 gives 16.0x. Screener likely adds back exceptional charges while keeping the ₹574 Cr tax credit (est.); not used.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** makes and sells tyres. India (~70% of revenue, est.) is truck-bus radials, passenger cars, two-wheelers, mostly to the replacement market and OEMs; Europe (Apollo Vredestein, Netherlands/Hungary) sells passenger, agricultural and truck tyres.
- **In 10 years:** almost certainly still making tyres; India's truck radialisation and vehicle parc growth support volume.
- **Key variables:** natural rubber and crude-linked input costs (~55–60% of sales, est. from 41–44% gross margin), replacement pricing discipline among MRF/CEAT/JK/Apollo, Chinese import competition, Europe demand and the post-Enschede cost base.
- **Why not 5 stars:** a commodity-input, cyclical, capital-heavy business where margins move 4–5 points in a year for reasons outside management's control.

## Gate 2 — Is it a good business? ★★☆☆☆

| Metric | Apollo Tyres | Standard | Pass? |
|---|---|---|---|
| ROE (5-yr) | 10% (Screener 5-yr); 13% FY26; 8.7% on underlying TTM EPS ÷ book | >15% | ❌ |
| Gross margin | 43.4% FY26, 41.5% TTM (stockanalysis) | >40% | ✅ (single source) |
| FCF ≈ net profit | FY22–26 OCF/PAT **224%**; cumulative FCF ₹7,695 Cr vs PAT ₹5,900 Cr; **TTM FCF −₹95 Cr** | ≈100% | ✅ over 5 yrs, ❌ now |
| Capex intensity | FY27 capex target ₹3,500 Cr ≈ 11% of TTM sales; H1 FY27 ₹1,878 Cr | asset-light | ❌ |
| Debt / net profit | 2.8–3.6 years (₹4,316–5,513 Cr ÷ ₹1,527 Cr) | <3 years | ⚪ borderline; was 2.7 years at Mar 2026 (₹3,675 Cr ÷ ₹1,372 Cr) |

Two clear passes. The 5-year cash record is genuinely good (FY24–26 deleveraging: borrowings ₹7,334 Cr in FY21 → ₹3,675 Cr in FY26), but returns on equity have averaged ~10% for a decade (Screener 10-yr ROE 9%), and the company is re-levering for a new capex cycle while margins compress.

**On the other hand:** FY24 showed the upside: 18% OPM and ₹1,722 Cr profit when rubber was cheap. With the tax rate now 25% and Enschede's losses gone, normal-year ROE could sit in the low-to-mid teens (est.).

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | Partial | Strong in truck-bus radials (TBR revenue +20% in Q4 FY26); replacement price hikes of up to 15% in FY27 only partly offset a ~25% cost rise | Stable |
| Switching costs | Weak | Replacement buyers switch on price/dealer advice | — |
| Network effects | No | — | — |
| Scale / cost | Yes | One of India's top 3–4 tyre makers; dealer network; scale in TBR | Stable; competition "closing in" (Mint headline, not read) |
| Technology / patents | Limited | R&D centres in India and Netherlands; Vredestein premium positioning in Europe | — |

**If a competitor got ₹10,000 Cr:** it could build a plant, but not a national replacement dealer network and fleet relationships quickly. Yet MRF, CEAT, JK and Chinese imports already compete hard, which is why margins track rubber prices.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Mixed: Europe high-teens EBITDA target still unmet (Q2 FY27 Europe EBITDA 10.3%, revenue −12% to €157M; one analyst calls the FY27 target difficult); India growth delivered (standalone revenue +25.6% Q2 FY27) |
| Capital allocation | Debt cut by half FY21–FY26, dividend payout ~26–28%; the FY16–FY18 capex wave (CWIP up to ₹2,915 Cr, borrowings ₹1,106 Cr → ₹4,661 Cr) was followed by ROCE falling from 23–26% (FY15–16) to 5–9% (FY18–FY22) |
| Shareholder alignment | Kanwar family controls 36.93% via Sunrays Properties (31.85%) and others; pledge now 0% |
| Governance | FY26 audit opinion reported unmodified (search summary of NSE integrated filing; direct fetch failed twice); auditor name and the FY26 annual report **not read**. Promoter remuneration has drawn shareholder criticism in past years (not verified this session) |
| Succession | Onkar Kanwar is Chairman (company release); Neeraj Kanwar holds a senior executive role (title not verified); family-run, second generation involved |
| Runs without the CEO? | Largely yes: professional plant and sales management |

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value |
|---|---|
| PE, reported TTM | 16.0x (₹439.10 ÷ ₹27.44) |
| PE, underlying TTM (est.) | **18.3x** (₹24.04) |
| Forward PE | 15.9x (stockanalysis consensus) |
| PB | 1.59x |
| Dividend yield | 1.37% (₹6 FY26) |
| FCF yield | negative TTM; 5-yr avg ₹1,539 Cr/yr ≈ 5.5% of market cap (est.) |

**Historical PE band** (`india_data.py pe-band`, NSE prices FY18–Dec 2026 ÷ Screener FY EPS FY17–FY26): min 6.4x · p10 12.1x · p25 15.8x · median 20.0x · p75 27.2x · p90 33.5x · max 44.2x. Today: 20.3x on the band's own basis (FY26 EPS ₹21.61, 52nd percentile); 18.3x on underlying TTM (38th percentile). The high end of the band came from depressed FY20–FY21 EPS, so the median overstates what a normal-earnings multiple is.

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹24.04 underlying TTM):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹439.10 | Price CAGR |
|---|---|---|---|---|---|---|
| Bull | 14% | 24x | ₹35.62 | ₹855 | +94.7% | 24.9% |
| Base | 8% | 18x | ₹30.28 | **₹545** | +24.1% | **7.47%** |
| Bear | −5% | 12x | ₹20.61 | ₹247 | −43.7% | — |

- **Base-case return:** 7.47%/yr price + 1.37% yield = **~8.8%/yr** → Grey ceiling (8–12%).
- **Ceiling check (bull):** 14% EPS growth implies revenue near ₹42,000 Cr by FY29 at constant margins (₹28,471 Cr × 1.14³); plausible only with the new capacity full and margins back at FY24 levels. 24x is near the band p75 (27x), not the top.
- **Floor check (bear):** EPS ₹20.6 ≈ the H1 FY27 annualised run-rate (₹1,282 Cr ÷ 63.51 Cr ≈ ₹20.2), so the bear case is today's squeezed margins persisting, not a deep downturn. A rubber-cost squeeze like FY18–FY21 (EPS fell from ₹21.6 to ₹5.5) would be worse. 12x is the band p10.
- **Sensitivity:** total return stays ≥8% only if the base target is ≥₹532; that needs an exit PE ≥17.6x at 8% growth, or growth ≥7.2%/yr at 18x.
- **Entry price for ~12%/yr to base:** ₹545 ÷ 1.12³ = **₹388** (est.), price-only.
- **Would you add if it halved?** At ~₹220 it would be ~9x underlying EPS and 0.8x book: yes, if the balance sheet stays at <1x net debt/EBITDA.

## Gate 6 — Discipline

Not scored. The stock is −11.5% over 1 year and −1.0%/yr over 3 years while reported profit rose, so this is not a FOMO moment; the risk is the opposite (buying "cheap" into a margin downcycle).

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25%, or rising 2+ qtrs | ✅ Clear on pledge (secondary): 0.0% Sep 2026, falling from 1.16% (Mar 2025). The last 24,000 pledged shares (Raaja Kanwar) appear to have been invoked by the lender in Jul 2026 (his holding 25,880 → 1,880 on Trendlyne): immaterial in size. FY26 Reg 31(4) "no encumbrance" declaration reported. ⚪ NDUs not verified in the SHP | Trendlyne SHP; investywise (Reg 31, Aug 2026); scanx (Jul 2026) |
| Auditor resigned / qualified annual opinion | ⚪ Grey: not verified. A search summary says the FY26 integrated filing declares an "unmodified opinion"; the filing timed out twice; auditor name, opinion text and Q1/Q2 FY27 limited reviews **not read** | NSE integrated filing 14 May 2026 (via search only) |
| Cash conversion: 5-yr OCF < 50% of PAT | ✅ Clear: **224%** (₹13,221 Cr OCF vs ₹5,900 Cr PAT, FY22–26). H1 FY27 OCF/PAT 0.41x (est., secondary) | Screener |
| Receivables rising faster than revenue | ✅ Clear: debtor days 38 → 43 → 41 (FY24–26), fell in FY26 | Screener |
| Material related-party / group lending | ⚪ Grey: not verified (annual report not read; PTL Enterprises is a promoter-group shareholder, 1.69%) | — |
| SEBI / ED / SFIO / CBI action | ✅ None found (limited search) | web search |
| GSM list | ⚪ Not checked directly; ₹27,900 Cr market cap and ₹56 Cr daily turnover make it unlikely | — |
| Dilution | ✅ Clear: 63.51 Cr shares unchanged since FY21 | Screener, stockanalysis |
| ⚠️ Promoter holding down >10 pp in 3 yrs | ✅ Clear: 37.34% → 36.93% | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: not checked | — |
| ⚠️ ASM / free float | ✅ Clear: ₹56 Cr average daily turnover | `india_data.py quote` |

**Shareholder note:** Emerald Sage Investment Ltd (public, foreign company) pledged 9.93% of the equity in Dec 2025 and held 5.67% in Sep 2026 (Trendlyne). This is not a promoter, so no veto; a further sell-down is a possible supply overhang.

---

## Key risks

1. **Input costs:** rubber and crude-linked inputs up ~25% since April 2026; Q2 FY27 EBITDA margin 10.7% vs ~15% a year earlier. Price hikes lag.
2. **Capex cycle:** ₹3,500 Cr FY27 capex with borrowings up ~64% YTD; the FY16–FY18 capex wave was followed by ROCE falling from 23–26% (FY15–16) to 5–9%.
3. **Europe:** Vredestein revenue −12% in Q2 FY27; high-teens margin target unproven after Enschede closure (€43M non-cash write-off).
4. **Competition:** MRF, CEAT, JK Tyre and Chinese TBR imports in India; replacement pricing discipline can break.
5. **Earnings noise:** one-offs (tax reversal, restructuring) make reported PE look cheaper (16x) than underlying (18x).

---

## Mirror test

> "I'm buying Apollo Tyres at ₹439 because:
> 1. The business is making tyres for Indian trucks, cars and two-wheelers, mostly for replacement, plus a European passenger/agri brand; I understand it.
> 2. Its moat is scale and dealer reach in Indian truck-bus radials; stable, not widening.
> 3. Management is a family-controlled team that halved debt in five years but has a mixed record on Europe; acceptable, not outstanding.
> 4. The base-case value discounted at 12% is ₹388, about 0.88x the current price: **no margin of safety**; the base case returns ~8.8%/yr including dividends.
> 5. If I'm wrong, the bear case is −44% (margin squeeze, 12x)."

**Line 4 fails. Grey.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Apollo Tyres | ❓ Grey | ★★★★☆ | ★★☆☆☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | Clean cash record and zero pledge, but a ~10%-ROE cyclical at 18x underlying earnings entering a capex and input-cost squeeze; base case ~8.8%/yr. Revisit near ₹388 or when margins recover. |

**Gaps to close before acting:** read the FY26 annual report (auditor name and opinion text, related parties incl. PTL Enterprises, contingent liabilities); Q1/Q2 FY27 limited-review reports; NDUs in the Sep 2026 SHP; reconcile borrowings (₹4,316 vs ₹5,513 Cr).

> "Time is the friend of the wonderful business, the enemy of the mediocre." — Warren Buffett

---

## Sources

- Screener.in, Apollo Tyres consolidated: https://www.screener.in/company/APOLLOTYRE/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:APOLLOTYRE overview and annual financials (fetched 21 Dec 2026)
- NSE price store: `python3 tools/india_data.py quote / history / pe-band / marketcap APOLLOTYRE` (close 18 Dec 2026)
- Apollo Tyres Q4 FY26 release: https://corporate.apollotyres.com/press-and-media/news/financial/q4-fy26/
- Q2 FY27 analysis: https://compoundingai.in/market-news/apollotyre-q2-fy27-results-analysis ; https://compoundingai.in/market-news/apollotyre-q2-fy27-earnings-call
- Multibagg, Q2 FY27 margins / raw materials / net debt: https://www.multibagg.ai/market-pulse/articles/apollo-tyres-raw-material-pricing-concall-cmw4yunu4000n2croidbpz85c
- Autocar Pro / Tyrepress, Q2 FY27 profit ₹292 Cr: https://www.autocarpro.in/news/apollo-tyres-q2-net-profit-rises-13-percent-to-rs-2923-crore-135721
- Sovrenn quarterly results (exceptional items Dec 2025–Sep 2026): https://www.sovrenn.com/financial-results/apollo-tyres
- Trendlyne shareholding (Sep 2026, pledge 0%): https://trendlyne.com/equity/share-holding/94/APOLLOTYRE/latest/apollo-tyres-ltd
- Investywise, Reg 31 pledge release (Aug 2026): https://www.investywise.com/apollo-tyres-promoter-encumbrance-invocation/
- NSE integrated filing FY26 (unmodified opinion, via search; fetch timed out): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_157532_14052026171627_iXBRL_WEB.html
