# Coal India — Buffett Pre-Purchase Checklist

**Ticker:** NSE: COALINDIA · **Data cut-off:** price at close 18 Dec 2026 (local NSE store); financials to Q2 FY27 (quarter ended 30 Sep 2026, filed early Nov 2026); FY26 audited results filed 27 Apr 2026 · **Report date:** 20 Dec 2026 (batch date; written 21 Dec)
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March.

> For research and learning only. Not investment advice.

---

## Verdict: ❌ FAIL (no veto). 3 of 6 gates passed; margin of safety fails on mid-cycle earnings

- **No veto fires.** Cash conversion is strong (5-yr OCF/PAT **110%**), the promoter is the Government of India with **0% pledged** (secondary sources), debt is under half a year of profit.
- **The price isn't cheap on mid-cycle earnings.** 7.2x reported TTM EPS looks cheap, but TTM sits near the top of the cycle. On normalised EPS of **₹47.96 (est.)** the stock trades at **8.1x**, which is the **78th percentile** of its FY19–FY26 PE band (range 4.1x–9.6x). Base case: **−3.8%/yr price-only, ~+3.1%/yr including dividends** over 3 years.
- **What a pass needs:** a price near **₹246** (est.), where the base case returns ~12%/yr on price alone, or clear evidence that the post-2022 earnings level (₹50+ EPS) is the new floor rather than a peak.

---

## Information richness: Grade A

Listed since 2010, a Nifty 50 constituent with full Screener history, rating reports and broad press coverage. Consensus trap: "7x PE and 7% yield = cheap". That only holds if FY23–FY26 earnings are normal. The 10-year EPS average (₹35.1) says they may not be.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Share price | ₹388.15 (NSE close 18 Dec) | ₹386 (21 Dec intraday) | ₹386.25 (21 Dec intraday) | ✅ |
| Shares outstanding | 616.3 Cr (equity capital ₹6,163 Cr ÷ ₹10 face value) | — | 6.16B | ✅ |
| Market cap | ₹2,39,205 Cr (price × shares, 18 Dec) | ₹2,38,035 Cr | ₹2.38T | ✅ 0.49% gap (`india_data.py marketcap`) |
| TTM revenue | ₹1,71,848 Cr | 171,848 | ₹1.79T | ✅ 4.2% gap (<5%; likely revenue-definition difference) |
| TTM net profit | ₹33,471 Cr | 33,471 | ₹33,407 Cr | ✅ 0.10% gap (`cross-validate`) |
| TTM EPS | ₹54.13 | 54.13 | 54.20 | ✅ |
| FY26 net profit | ₹31,071 Cr (FY25 ₹35,450 Cr) | 31,071 | — | Informist: FY26 consol PAT ₹31,094 Cr ✅ |
| Q2 FY27 net profit | ₹6,547 Cr (+57% YoY on a weak base) | 6,547 | — | press: ₹6,516 Cr attributable to owners |
| Book value / share | ₹206.84 (Sep 2026) | ₹207 | — | ✅ |
| Dividend, TTM | ₹26.50 / share (yield 6.83%) | 6.87% yield | ₹26.50 | ✅ |
| Borrowings (Sep 2026) | ₹15,668 Cr | 15,668 | — | CARE: ~₹14,750 Cr (Dec 2025) |
| Promoter (GoI) holding | 61.13% (63.13% until Mar 2026) | 61.13 | — | Arthneeti, Finology ✅ |
| Pledge | 0% | not shown | — | secondary sources only |

**Bonus / split check:** no bonus or split since listing. `india_data.py quote` lists no corporate actions in the last 5 years and equity capital is flat at ₹6,163 Cr for FY24–Sep 2026, so the PE band and multi-year EPS series are like-for-like. (An earlier buyback reduced the share count. It doesn't distort EPS.)

**Earnings-quality note:** other income doubled from ₹8,396 Cr (FY24) to ₹16,104 Cr (FY26), while operating profit fell from ₹47,971 Cr to ₹37,172 Cr. ROCE fell from 78% (FY23) to 35% (FY26). The mining business is earning less; interest on a large cash pile is propping up reported profit. FY26 also carried a ₹2,201 Cr pay-scale provision (Q3 FY26, per CARE).

---

## Gate 1: Circle of competence ★★★★☆

- **How it makes money:** mines thermal coal in eastern and central India through subsidiaries (MCL, SECL, NCL, CCL, ECL, WCL, BCCL) and sells most of it under long-term fuel supply agreements (FSAs) at notified prices. A smaller share is sold through e-auctions at a premium. 79% of FY26 offtake of 744.8 MT went to power plants (CARE).
- **In 10 years:** almost certainly still mining coal. Coal is ~75% of India's power generation (CARE). The open question is volume after ~2035, not existence.
- **Key variables:** dispatch volume, the e-auction premium, the wage bill (unionised workforce), government pricing decisions, and capex on non-coal diversification.
- **Why not 5 stars:** prices and capital allocation are set by the government, not the market, and the energy-transition timeline is genuinely uncertain.

## Gate 2: Is it a good business? ★★★☆☆

| Metric | Coal India | Standard | Pass? |
|---|---|---|---|
| ROE | 5-yr avg 42%, 3-yr 38% (Screener); TTM 26.2% on book | >20% | ✅ but falling |
| Gross margin | Not meaningful for a miner; OPM 22–25% FY25–TTM (33% FY24) | >40% | ❌ (proxy) |
| FCF ≈ net profit | FY22–26 cumulative FCF ₹97,728 Cr = **64%** of PAT; FY24 FCF only ₹1,353 Cr | ≈100% | ❌ partial |
| Capex intensity | Capex ₹16,000–16,500 Cr/yr planned FY27–29 (CARE); FY26 investing outflow ₹33,955 Cr | asset-light | ❌ |
| Debt / net profit | 0.47 years (₹15,668 Cr ÷ TTM PAT) | <3 years | ✅ |

Two clear passes. High historical returns, low debt and a ~₹45,000 Cr cash pile (Dec 2025, CARE), but returns are shrinking and capex is rising into businesses unrelated to coal.

**On the other hand:** OCF beat profit over 5 years (110%), customers pay in advance for e-auction and FSA sales (CARE), and the GST change from Sep 2025 lets CIL use ~₹17,006 Cr of accumulated input tax credit (CARE), which supports cash in FY27.

## Gate 3: Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | No | Prices are notified and politically sensitive | — |
| Switching costs | Partial | FSAs with power plants (~617.7 MTPA of linkages, Mar 2026, CARE) | Stable |
| Network effects | No | — | — |
| Scale / cost / reserves | Yes | ~49% of India's proven coal reserves; 74–80% of domestic output FY24–26 (CARE) | **Narrowing:** private/captive output rose to 210.46 MT in FY26 from 190.95 MT; CIL output fell to 768.1 MT from 781.1 MT |
| Regulatory | Yes | State-owned incumbent | Eroding since commercial mining opened in 2020 |

**If a competitor got ₹10,000 Cr:** it could not buy CIL's reserve base, but it can bid for commercial blocks, and it is doing so.
**On the other hand:** India still imports coal, so domestic supply growth can come from private miners without CIL losing absolute volume for years.

## Gate 4: Management ★★☆☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Missed volume growth in FY26 (768.1 MT vs 781.1 MT); FY27 target 815 MT (CARE) |
| Capital allocation | Dividends are generous (payout 42–60% FY22–26). The concern is where the rest goes: solar + BESS (₹8,000 Cr Rajasthan order, Dec 2026), a non-binding Canadian nickel MoU (Dec 2026), graphite blocks, fertiliser revival (corporate guarantee for Talcher Fertilizers, capped at 31.85% of ₹3,508 Cr ≈ ₹1,117 Cr), coal gasification. Government-directed, unrelated diversification |
| Shareholder alignment | Majority owner is the government, which also sells stakes when it needs revenue: 2% OFS at a ₹412 floor (May 2026), 10% of Mahanadi Coalfields sold via IPO at ₹136 (Nov 2026, ~₹9,000 Cr, no new capital) |
| Governance | Auditor's FY26 opinion **not read** (NSE archive timed out); CAG audits as well. Contingent liabilities ₹56,471 Cr (Mar 2025) = **55.5%** of net worth (⚠️ >50%; one star off) plus the Supreme Court mineral-tax ruling (gross ~₹31,591 Cr retrospective; management expects net ~₹6,000 Cr after pass-through to customers, per CARE) |
| Safety | Chinakuri No. 3 (ECL) explosion on 13 Dec 2026: ~50 miners trapped, reported death toll rising (press reports conflict; mine reportedly run by a private operator). Liability and regulatory fallout unknown |
| Runs without the CEO? | Yes. It's a ministry-supervised institution |

**Minority leakage:** listing subsidiaries (CMPDI, and now MCL at 90%) shifts profit to minority holders. MCL earned ₹10,698 Cr in FY26 (per its prospectus, via Multibagg), so the 10% sale costs CIL shareholders ~₹1.74/share a year (est.).

## Gate 5: Margin of safety ★★☆☆☆

| Metric | Value |
|---|---|
| PE, reported TTM | 7.17x (EPS ₹54.13) |
| PE, normalised (EPS ₹47.96, est.) | **8.09x** |
| Forward PE | 6.97x (stockanalysis consensus) |
| PB | 1.88x |
| Dividend yield | 6.83% |
| FCF yield (FY22–26 avg FCF ₹19,546 Cr ÷ market cap) | ~8.2% (est.) |

**Normalised EPS:** FY22–26 average EPS ₹49.69, less ₹1.74 for the MCL minority = **₹47.96 (est.)**. **On the other hand:** that 5-year window holds three high-premium years (FY23–25). The 10-year average EPS is **₹35.08**. If ₹35 is the true mid-cycle, the stock is on ~11x.

**PE band (`india_data.py pe-band`, NSE prices ÷ Screener FY EPS):**
- FY16–FY26 full band: p10 5.0x, median 7.8x, p90 19.6x. The upper half is entirely FY17–18, when EPS was ₹11–15 after wage and gratuity provisions, so it is distorted.
- **FY19–FY26 band (the relevant one):** min 4.1x, p10 4.8x, median 7.1x, p75 8.0x, max 9.6x. Today: 7.7x on FY26 EPS = **66th percentile**; 8.1x on normalised EPS = **78th percentile**.

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹47.96 est.):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | Price-only | Incl. ~₹79.5 dividends (est.) |
|---|---|---|---|---|---|---|
| Bull | +5%/yr | 9x | ₹55.5 | ₹500 | +28.7% (8.8%/yr) | ~+15%/yr (est.) |
| Base | +1%/yr | 7x | ₹49.4 | **₹346** | −10.9% (−3.8%/yr) | **+3.1%/yr** |
| Bear | −15%/yr | 5x | ₹29.5 | ₹147 | −62.1% | — |

- **Ceiling check (bull):** 5%/yr EPS on ~3–5% volume growth (815 MT target) is plausible. 9x is near the FY19–26 maximum (9.6x), so the bull exit is generous rather than conservative.
- **Floor check (bear):** ₹29.5 EPS is the FY19–FY22 earnings level (₹20.6–28.3) in absolute terms: premiums collapse, a new wage settlement lands, and volume stalls. 5x is about the FY19–26 p10 (4.8x); FY20 traded at 4.1–5.8x. With ~₹45,000 Cr of cash (~₹73/share, est.) the bear case is a real but not terminal outcome.
- **Entry price for ~12%/yr price-only to the base case:** ₹345.9 ÷ 1.12³ = **₹246** (est.).
- **Would you add if it halved?** At ~₹194 it would be ~4x normalised EPS with a ~13% yield if the dividend held. That is the bear-case price zone, so yes, on valuation alone.

## Gate 6: Discipline

Not scored. The stock is 21% off its 52-week high and up only 3.7%/yr over 3 years on price. Nobody is chasing it. The risk is the opposite trap: buying because the yield looks high.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% or rising | ✅ Clear: 0% pledged; promoter is the President of India | Arthneeti, Finology (secondary); NSE SHP not read |
| Auditor resigned / qualified opinion | ⚪ Grey: FY26 audit opinion **not read** (NSE archive timed out twice) | — |
| Cash conversion: 5-yr OCF < 50% of PAT | ✅ Clear: **110%** (₹1,68,396 Cr OCF vs ₹1,52,991 Cr PAT, FY22–26) | Screener |
| Receivable days rising | ✅ Clear: 38 → 31 days FY22–FY26 | Screener |
| Material related-party / group lending | ⚪ Grey: annual report not read. Talcher guarantee ≈ ₹1,117 Cr = 0.88% of net worth (well under 10%) | Screener announcement |
| SEBI / ED / SFIO / CBI action | ✅ None found (limited search) | web search |
| GSM list | ✅ Nifty 50, F&O stock; list not checked directly | — |
| Dilution | ✅ Clear: equity capital flat | Screener |
| ⚠️ Promoter holding down >10 pts in 3 yrs | ✅ Clear: −2 pts via OFS (valid stated reason) | press, Screener |
| ⚠️ Contingent liabilities >50% of net worth | ⚠️ **Yes: ~55.5%** (₹56,471 Cr vs ₹1,01,721 Cr, Mar 2025) plus the mineral-tax ruling. Management score cut one star | CARE Ratings (Apr 2026) |
| ⚠️ ASM / free float | ✅ Clear: ₹309 Cr avg daily turnover | local NSE store |

---

## Key risks

1. **Peak-earnings risk:** FY23–25 earnings were lifted by e-auction premiums after 2022; FY26 profit fell 12% and operating profit 14%. Mid-cycle may be closer to ₹35 EPS than ₹50.
2. **State-directed capital allocation:** capex is moving into solar, nickel, graphite, fertilisers and gasification with unknown returns, while the government sells down both the parent and the subsidiaries.
3. **Contingent liabilities and mineral tax:** ₹56,471 Cr contingent plus a retrospective state levy of up to ~₹31,591 Cr gross.
4. **Safety and labour:** the Chinakuri explosion (Dec 2026) and wage-revision costs (₹2,201 Cr pay-scale provision in Q3 FY26).
5. **Energy transition and private mining:** private output grew 10% in FY26 while CIL's fell 1.7%.

---

## Mirror test

> "I'm buying Coal India at ₹388 because:
> 1. The business is mining and selling India's thermal coal under long-term contracts; I understand it.
> 2. Its moat is reserves and incumbency, and it is **narrowing** as commercial mining grows.
> 3. Management is a government-run institution: honest on dividends, unreliable on capital allocation.
> 4. The current price is about ___ of intrinsic value: **cannot be completed.** On mid-cycle earnings the base case returns ~3%/yr including dividends; there is no discount.
> 5. If I'm wrong, the downside is ~62% in the bear case, cushioned by dividends and cash."

**Line 4 can't be completed honestly. Fail.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Coal India | ❌ Fail (no veto) | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | Cash-rich, low-debt state miner with a 6.8% yield, but 8x mid-cycle earnings sits high in its own band and capital is drifting into unrelated projects. Revisit near ₹246 or if FY27–28 EPS holds above ₹50 without e-auction tailwinds. |

**Gaps to close before acting:** read the FY26 annual report (auditor's opinion, related parties, contingent-liability note, minority interest); confirm the Q2 FY27 e-auction premium and the status of the next wage agreement; track the Chinakuri liability.

> "Price is what you pay; value is what you get." — Warren Buffett. Here the yield is what you get; the value depends on what the government does with the rest.

> "Rule No. 1: Never lose money." — Warren Buffett

---

## Sources

- Screener.in, Coal India consolidated: https://www.screener.in/company/COALINDIA/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:COALINDIA overview: https://stockanalysis.com/quote/nse/COALINDIA/ (21 Dec 2026)
- CARE Ratings press release, Coal India (Apr 2026): https://www.careratings.com/upload/CompanyFiles/PR/202604130406_Coal_India_Limited.pdf
- Local NSE price store: `tools/india_data.py quote / pe-band / marketcap` (close 18 Dec 2026)
- Q2 FY27 results: https://upstox.com/news/market-news/earnings/coal-india-q2-results-net-profit-rises-53-to-6-516-crore-yo-y-board-declares-second-dividend-for-fy-27/article-202658/ · https://www.arthneeti.com/news/coal-india-q2-fy27-net-profit-rises-536-yoy-to-6547-crore
- MCL IPO: https://www.psuconnect.in/ipo/coal-india-sells-10-stake-in-mahanadi-coalfields-through-ipo-subsidiary-lists-at-136-per-share · MCL FY26 PAT: https://www.multibagg.ai/market-pulse/articles/ipo/mahanadi-coalfields-margin-falls-peers-rhp-cmwhk90jo000k7cpby3hpod34
- FY26 consolidated PAT: https://informistmedia.com/EquityWire/49280/Earnings-Review-Coal-India-PAT-rises-11-37-as-sales-margins-jump
- Government OFS: https://www.businesstoday.in/latest/corporate/story/coal-india-ofs-opens-may-27-government-plans-sale-of-up-to-2-stake-533453-2026-05-26
- Shareholding / pledge: https://www.arthneeti.com/stocks/coal-india-ltd/shareholding · https://ticker.finology.in/company/COALINDIA
- Chinakuri explosion: https://www.aljazeera.com/news/2026/12/14/forty-indian-coal-miners-feared-trapped-after-mine-explosion · https://thewire.in/labour/asansol-kulti-bengal-mine-blast-methane-workers-warnings-death-toll
- FY26 audited results (not readable, timed out): https://nsearchives.nseindia.com/corporate/COALINDIA_27042026202823_result_final.pdf
