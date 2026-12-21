# CESC Ltd — Buffett Pre-Purchase Checklist

**Ticker:** NSE: CESC · BSE: 500084 · **Data cut-off:** price at close 18 Dec 2026 (local NSE store); financials to Q2 FY27 (quarter ended 30 Sep 2026, results filed Nov 2026); FY26 audited results filed 6 May 2026 · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY — no veto; base case ~8.3%/yr, inside the 8–12% band

- **Base-case return:** price CAGR **+3.8%/yr** (₹133.10 → ₹148.7 in 3 years) **+ dividend yield 4.5%** (₹6.00 ÷ ₹133.10) = **~8.3%/yr**. Under the 21 Dec 2026 rule that caps the verdict at GREY.
- **Why not FAIL:** no India red flag fires. 5-yr OCF is 185% of PAT, pledge is 0%, FY26 audit opinion is unmodified.
- **Why not PASS:** Gate 2 is weak (ROE ~12.8%, net debt ~10x profit, FCF ≈ 0 as renewable capex ramps), and the 3-year return depends mostly on the dividend.
- **Flip point:** the base case drops below 8% if the exit PE is under **10.9x**, and passes 12% only above **12.2x** (on the same 5% EPS growth). The 8-year band median is 8.6x, so the GREY verdict is fragile.

---

## Information richness: Grade A

Listed for decades, quarterly filings, sell-side coverage, regulated tariffs with public orders. The trap is the reverse of a data gap: a "stable utility" label hides a balance sheet that is being re-levered for a 4.5 GW renewable build-out.

---

## Core data (cross-checked)

| Metric (₹ Cr unless stated) | Value | Source 1 | Source 2 | Check |
|---|---|---|---|---|
| Share price (18 Dec 2026) | ₹133.10 | NSE store ₹133.10 | Screener ₹132 (21 Dec intraday) | ✅ |
| Shares outstanding | 132.56 Cr | Equity capital ₹133 Cr ÷ ₹1 FV (Screener) | PL: 1,325.57 mn; SHP: 690,770,560 ÷ 52.11% = 1,325.6 mn | ✅ three sources agree |
| Market cap | ₹17,643 Cr | price × shares (`india_data.py marketcap`) | Screener ₹17,484 Cr (at ₹132) | ✅ 0.91% gap |
| FY26 revenue | ₹18,570 Cr (+9%) | Screener 18,570 | stockanalysis 18,570; NSE filing 18,570 | ✅ 0.00% |
| FY26 PAT to owners | ₹1,542 Cr | NSE Reg 33 filing | stockanalysis 1,542 | ✅ (Screener 1,618 includes ₹76 Cr minorities, 4.9% gap explained) |
| FY26 EPS / TTM EPS | ₹11.63 / ₹11.68 | NSE filing; Screener quarters (2.15+3.31+3.03+3.19) | stockanalysis 11.63 / 11.69 | ✅ |
| Book value / share | ₹94.1 | Screener | — | single source |
| Dividend (FY26) | ₹6.00 / share | stockanalysis | Screener payout 52% × ₹11.63; PL DPS 6.0 | ✅ |
| Borrowings | ₹21,671 Cr (Mar-26) → ₹22,458 Cr (Sep-26) | Screener | PL total debt ₹21,319 Cr FY26 | ✅ ~2% |
| Cash & equivalents (Mar-26) | ₹5,572 Cr | PL | NSE filing cash ₹4,208 Cr (narrower definition) | ⚠️ definitions differ |
| Promoter holding / pledge | 52.11%, flat 12 qtrs / 0% | Screener, Trendlyne | Arthneeti, PL ("Promoter's pledge: –") | ✅ |

**Bonus/split/demerger check:** the price store applies two actions: a demerger adjustment on 30 Oct 2018 (factor 0.779, the CESC Ventures/Spencer's spin-off) and the **1:10 split on 17 Sep 2021** (FV ₹10 → ₹1). Screener EPS is on the ₹1 FV basis. The PE band below starts at FY19 EPS (priced from Apr 2019), after both the demerger and with the split adjusted, so it is like-for-like. The 10-yr price CAGR (+10.6%) spans the demerger and is less reliable.

**Profit quality note:** other income was ₹1,220 Cr TTM, **56% of PBT** (₹2,170 Cr). For CESC much of this is regulatory income (recognised under-recovery from tariff orders); Q2 FY27 PBT included ₹99 Cr net regulatory income, H1 ₹279 Cr (Investywise summary of the investor update, secondary). PL values regulatory assets at ~₹2,500 Cr. These are real claims but cash arrives only when regulators allow recovery.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** licensed monopoly electricity distribution in Kolkata (4.8 million distribution customers across all licences, Screener) on a cost-plus, regulated-return tariff set by WBERC, fed mostly by its own coal plants (incl. Budge Budge and Haldia; 2,140 MW total capacity, ~76% thermal PLF, Screener). Also Noida Power (licensed distributor), distribution franchises in Rajasthan (Kota, Bharatpur, Bikaner) and Malegaon, the Chandigarh discom, and a renewable arm (Purvah Green) building toward 4.5 GW by FY29.
- **In 10 years:** almost certainly still distributing power in Kolkata; the open question is whether renewable generation earns above its cost of capital.
- **Key variables:** WBERC tariff orders and allowed ROE, regulatory-asset recovery, coal costs, interest rates, renewable curtailment and execution, Malegaon losses (T&D loss 36%).
- **Why not 5 stars:** the profit mix is shifting from a simple regulated monopoly to competitive renewables plus loss-making franchises.

## Gate 2 — Is it a good business? ★★☆☆☆

| Metric | CESC | Standard | Pass? |
|---|---|---|---|
| ROE (5-yr avg, FY22–26) | 12.8% (on total PAT; Screener 12%) | >15% | ❌ |
| Gross margin | not meaningful; OPM 19.5% FY26 | >40% | ❌ (cost-plus regulated model caps it) |
| FCF ≈ net profit | FY22–26 OCF ₹13,466 Cr vs PAT ₹7,295 Cr = **1.85x**; but FCF fell from ₹1,729 Cr (FY22) to ₹148 Cr (FY26); stockanalysis TTM FCF −₹966 Cr | ≈100% | ⚠️ OCF strong, FCF collapsing as capex rises |
| Capex intensity | CWIP ₹140 Cr (FY23) → ₹2,969 Cr (Sep-26); PL capex est. ₹8,402 Cr FY27 | asset-light | ❌ |
| Debt / net profit | gross ₹22,458 Cr ÷ ₹1,618 Cr = 13.9 yrs; net (Mar-26) 9.9 yrs | <3 yrs | ❌ and rising: +54% since Mar-24 |

One-half of five pass. Regulated utilities never pass a Buffett-style asset-light screen; the real point is the trend: debt rose from ₹14,544 Cr (Mar-24) to ₹22,458 Cr (Sep-26), and PL projects ₹33,330 Cr by FY29 (net debt/equity 1.8x).

**On the other hand:** the regulated Kolkata business earns a guaranteed return (PL: ~18% regulated ROE on Noida/distribution equity), the cash conversion record is excellent (CFO/EBITDA 95–124% for six years), and renewable PPAs (90%+ with SECI on the ReNew portfolio) are long-dated contracted cash flows.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Regulatory licence (monopoly) | Yes | Licensed distributor for its Kolkata area; T&D loss 6.11% (Screener) | Stable |
| Switching costs | Yes (structural) | Consumers cannot switch distributors in the licence area | Stable |
| Network effects | No | — | — |
| Scale / cost | Weak | Smallest of the integrated peers (2,140 MW vs Tata Power 16,716 MW, per Screener peer data) | — |
| Technology | No | Renewables are commoditised; returns set by auction | Narrowing as RE share grows |

**If a competitor got ₹10,000 Cr:** it could not take the Kolkata licence, but it could outbid CESC in every renewable auction. The moat protects the regulated core, not the growth engine.
**On the other hand:** regulators cap returns, so the moat protects the existence of profits, not their size.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Mixed. Distribution delivered steadily; EPS only grew from ₹10.04 (FY21) to ₹11.63 (FY26), **3.0%/yr**. Malegaon franchise still loss-making (₹42 Cr loss in Q2 FY27, PL) |
| Capital allocation | Dividend ₹6/share (52% payout) paid while borrowing to fund ~₹26,000 Cr+ of committed renewable capex (investor update, via Investywise). ReNew 1.4 GWp deal (₹4,859 Cr EV, SPA 10 Aug 2026) slipped three times: 31 Oct → 21 Nov → 15 Dec 2026 → 11 Jan 2027 (NSE filings) |
| Shareholder alignment | RP-Sanjiv Goenka group holds 52.11%; private promoter, **not state-owned** (Government 0.01%) |
| Governance | Auditor S.R. Batliboi & Co LLP (EY network); FY26 audited results carry an unmodified opinion (NSE Reg 33 filing). Screener flags "might be capitalizing the interest cost" (expected during heavy CWIP). Minor exchange query on XBRL tagging of Q2 FY26 results (resolved Apr 2026). |
| Runs without the CEO? | Yes; a regulated utility with long-tenured professional management |

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value |
|---|---|
| PE, reported TTM | **11.4x** (₹133.10 ÷ ₹11.68) |
| PE on band basis (FY26 EPS) | 11.4x = **63rd percentile** of the FY19–FY26 band |
| PE band (FY19 EPS onward, NSE prices ÷ Screener EPS) | min 4.1x · p10 6.4x · p25 7.4x · median 8.6x · p75 14.2x · p90 16.5x · max 20.1x |
| Forward PE | 10.6x on PL FY27E EPS ₹12.5 (total-PAT basis; est.) |
| PB | 1.41x |
| Dividend yield | **4.51%** |
| FCF yield (FY26) | 0.84% |

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹11.68 TTM, attributable):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹133.10 | Price CAGR |
|---|---|---|---|---|---|---|
| Bull | 9% | 15x | ₹15.13 | ₹226.9 | +70.5% | +19.5%/yr |
| Base | 5% | 11x | ₹13.52 | **₹148.7** | +11.7% | **+3.8%/yr** |
| Bear | 0% | 7x | ₹11.68 | ₹81.8 | −38.6% | −15.0%/yr |

- **Growth inputs:** history is 3.0%/yr EPS (FY21–26); PL forecasts EPS 12.1 → 14.9 FY26–29E (~7%/yr on its basis, est.), with the jump in FY29 from new renewable capacity. Base 5% sits between; bull 9% assumes the 4.5 GW portfolio is on time and curtailment eases.
- **Ceiling check (bull):** 9%/yr EPS on a regulated base needs renewables to add ~₹450 Cr PAT by FY29 (est.); PL's FY29E PAT ₹1,987 Cr implies a similar step-up, so the bull case is at the sell-side estimate, not above it. A 15x exit equals the FY25 band median (16.0x), the stock's richest period.
- **Floor check (bear):** flat EPS (renewable losses + higher interest offset regulated growth) at 7x, just under the band's p25 (7.4x) and above the FY20 trough median (6.4x). This is an absolute anchor from the 2019–2023 trading range, not a discount to today.
- **Why 11x base:** the full-band median is 8.6x, but the FY24–FY26 windows traded at 13.5–16.2x medians as the renewable story gained credit. 11x ≈ today's multiple, i.e. no re-rating either way. At the 8.6x median the base target would be ~₹116 and the verdict FAIL.
- **Entry price for ~12%/yr price-only to the base case:** ₹148.7 ÷ 1.12³ = **₹105.8** (est.). Including the 4.5% dividend, the 12% total-return threshold is met at an exit PE ≥12.2x from today's price.
- **Would you add if it halved?** At ~₹67 it would be ~5.7x earnings with a ~9% yield, near the 2020 trough. Yes, provided the regulated core is intact.

## Gate 6 — Discipline

Not scored; the buyer's own check. The stock is down 35% from its ₹204.5 high (May 2026) and fell from ~₹170 to ~₹125 after the ReNew deal announcement in Aug 2026. Buying now is contrarian, not FOMO; the risk is anchoring on the old ₹190s.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge >25% or rising | ✅ Clear: 0% pledged in each of 12 qtrs (Dec-23 to Sep-26) | Trendlyne, Arthneeti, PL key data (secondary aggregators of the SHP) |
| Encumbrance incl. non-disposal undertakings | ⚪ Grey: not verified for FY25–FY27. Promoter Reg 31(4) declaration of **no encumbrance** found for FY24 (filed 4 Apr 2024); the Sep-26 SHP encumbrance column was not read directly | NSE filing (FY24) |
| Auditor resigned / qualified opinion | ✅ Clear for FY26: S.R. Batliboi, unmodified opinion; ⚪ FY24–FY25 opinions not read | NSE Reg 33 filing, 6 May 2026 |
| **Cash conversion: 5-yr OCF < 50% of PAT** | ✅ Clear: **185%** (₹13,466 Cr OCF vs ₹7,295 Cr PAT, FY22–26) | Screener |
| Receivables outgrowing revenue | ✅ Clear: debtor days 61 (FY22) → 47 (FY26) while revenue grew | Screener |
| Material related-party / group lending | ⚪ Grey: FY26 annual report RPT note not read | — |
| SEBI / ED / SFIO / CBI action | ✅ None found (one search); only a ₹9.28 Cr state GST order under appeal | web search |
| GSM list | ✅ Not observed (EQ series trading, Nifty 500 / Smallcap 100 member); list not checked directly | NSE store, Screener |
| Dilution | ✅ Clear: equity capital ₹133 Cr unchanged since FY15. ⚠️ Watch: net debt/equity heading to ~1.8x (PL est.) could force an equity raise | Screener |
| ⚠️ Promoter holding falling | ✅ Clear: 49.92% → 52.11% (rise in FY22), flat since | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: not checked | — |
| ⚠️ ASM / free float | ✅ Clear: ~₹33 Cr average daily turnover | NSE store |

---

## Key risks

1. **Re-leverage:** borrowings +54% in 2.5 years with more to come; a 100 bp rise in borrowing cost on ~₹25,000 Cr (est.) is ~₹250 Cr pre-tax, ~15% of PAT (est.).
2. **Renewable returns:** Purvah lost ₹28 Cr in Q2 FY27 (vs ₹3 Cr), with curtailment pending transmission (guided Q4 FY27). Auction-set tariffs leave little margin for delay.
3. **Regulatory income dependence:** over half of PBT is "other income", much of it regulatory; any WBERC disallowance hits profit directly.
4. **Deal execution:** the ReNew SPA has been amended three times with no disclosed reason.
5. **Loss-making franchises:** Malegaon at 36% T&D loss; turnaround not yet visible.

---

## Mirror test

> "I'm buying CESC at ₹133.10 because:
> 1. The business is a licensed Kolkata electricity monopoly earning a regulated return, plus contracted renewables; I understand it.
> 2. Its moat is the distribution licence: durable but return-capped, and it does not cover the renewable growth.
> 3. Management is a professional, promoter-controlled team with 0% pledge and a clean FY26 audit, but a mediocre EPS growth record and an aggressive debt-funded capex plan.
> 4. The price is about ___ of intrinsic value — on the base case it is near fair value: ~8.3%/yr total return, mostly the dividend.
> 5. If I'm wrong, the bear case is −39%, partly cushioned by a ~4.5% yield."

**Line 4 shows no real discount. Grey: an income holding, not a Buffett-grade bargain.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| CESC | ❓ Grey | ★★★★☆ | ★★☆☆☆ | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | Clean, cash-generative regulated utility at 11.4x with a 4.5% yield, but 3% EPS growth and rising debt cap the base case at ~8.3%/yr. Revisit near ₹106, or if renewables lift EPS toward ₹15 without an equity raise. |

**Gaps to close before acting:** read the Sep-26 SHP encumbrance column (NDUs); FY26 annual report (auditor's report text, related-party transactions, contingent liabilities, regulatory-asset note); confirm ReNew deal completion (now 11 Jan 2027).

> "The investor of today does not profit from yesterday's growth." — Warren Buffett

---

## Sources

- Screener.in, CESC consolidated: https://www.screener.in/company/CESC/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com, NSE:CESC financials (TTM to Sep 2026): https://stockanalysis.com/quote/nse/CESC/financials/
- NSE Reg 33 integrated filing, FY26 audited consolidated results and auditor declaration: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_155934_06052026224609_iXBRL_WEB.html
- NSE filing, ReNew acquisition (10 Aug 2026) and first deadline revision (31 Oct 2026): https://nsearchives.nseindia.com/corporate/CESC_31102026160947_1.pdf
- NSE filing, exchange query on Q2 FY26 XBRL (13 Apr 2026): https://nsearchives.nseindia.com/corporate/CESC_13042026191911_1.pdf
- NSE filing, promoter Reg 31(4) no-encumbrance declaration, FY24: https://nsearchives.nseindia.com/corporate/CESC_16042024123231_CESC.pdf
- PL Capital, CESC Q2 FY27 result update (6 Nov 2026): https://www.plindia.com/ResReport/CESC-6-11-26-PL.pdf
- Investywise, Q2 FY27 investor update summary: https://www.investywise.com/cesc-limited-investors-update/
- Trendlyne shareholding (pledge 0%, Sep 2026): https://trendlyne.com/equity/share-holding/256/CESC/latest/cesc-ltd/
- Arthneeti shareholding: https://www.arthneeti.com/stocks/cesc-ltd/shareholding
- Local NSE price store: `python3 tools/india_data.py quote|history|pe-band|marketcap CESC` (data to 18 Dec 2026)
