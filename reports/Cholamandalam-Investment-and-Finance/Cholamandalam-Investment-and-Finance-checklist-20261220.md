# Cholamandalam Investment and Finance — Buffett Pre-Purchase Checklist

**Ticker:** NSE: CHOLAFIN · BSE: 511243 · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026) · **Report date:** 20 Dec 2026
**All amounts:** ₹ crore (Cr), consolidated, unless stated. FY = April–March. **Track:** financial (NBFC lender). FCF, gross margin and the OCF/PAT veto do not apply.

> For research and learning only. Not investment advice.

---

## Verdict: ❓ GREY ZONE — no veto, 3 of 5 scored gates clear, 2 grey

- **No veto fired.** Promoter pledge: none found (not confirmed in the filing). Dilution: equity capital went from ₹164 Cr to ₹170 Cr (+3.7%) over FY23–FY26, well under the 25% limit. The cash-conversion rule doesn't apply to a lender.
- **Valuation is reasonable, not cheap.** 24.1x TTM EPS and 4.37x book. On a like-for-like basis (price ÷ FY26 EPS, 28.7x) it sits at the 54th percentile of its 10-year band. The base case gives ~17.8% a year for 3 years. A more conservative base (16% growth, 22x exit) gives ~12% a year.
- **Why not a pass:** asset quality is moderate (GNPA 4.44% on RBI's rules, GS3 3.25%), leverage is about 7x, and the growth is funded by repeated equity raises (a ₹5,000 Cr raise is board-approved). Three items are not verified: the auditor's opinion, related-party detail, and the late-2025 allegations about GNPA reporting and the group's cash handling, which management denies.
- **What turns it into a pass:** a clean FY26 annual report (auditor's opinion and related parties), GS3 back below 3% through a full year, and price at or below ~₹1,785 (est.), the conservative entry level.

---

## Information richness: Grade A

Nifty 50-size NBFC with quarterly decks, earnings-call transcripts and three rating agencies covering it. Consensus trap warning: "Chola = best-run vehicle financier" is the street view. Its newer books (consumer and small-enterprise loans, CSEL; secured business and personal loans, SBPL; gold) are young and were last stress-tested in FY26.

---

## Core data (two sources, cross-checked)

| Metric | Value | Screener.in | stockanalysis | Check |
|---|---|---|---|---|
| Share price (18 Dec 2026) | ₹1,760.60 | ₹1,761 | ₹1,760.60 | ✅ (also NSE bhavcopy, local store) |
| Shares outstanding | 85.84 Cr | — | 858.36M | single source |
| Market cap | ₹1,51,123 Cr (computed) | ₹1,51,014 Cr | ₹1.51T | ✅ 0.07% gap (`india_data.py marketcap`) |
| TTM net profit | ₹6,222 Cr | 6,222 | 62.22B | ✅ 0.00% |
| TTM EPS | ₹73.03 | 73.03 | 73.03 | ✅ |
| FY26 net profit | ₹5,233 Cr (+23%) | 5,233 | — | CARE: ₹5,220 Cr (standalone), 0.25% gap ✅ |
| TTM revenue | ₹34,442 Cr | 34,442 | ₹15,168 Cr | ❌ 56% gap. Definitional: stockanalysis shows net revenue after interest expense (est.). Not used for scoring |
| Book value / share | ₹403 | ₹403 | ₹404.34 | ✅ 0.3% |
| AUM (Sep 2026) | ₹2,68,009 Cr (+25%) | — | — | Cofacto / Sovrenn. The deck's "business AUM" is ₹2,48,045 Cr: two definitions, not reconciled |
| Net worth (Mar 2026) | ₹30,458 Cr | 170 + 30,288 | — | single source |
| Borrowings (Mar 2026) | ₹2,11,070 Cr | 2,11,070 | — | gearing ~7.2x (CARE) |
| Promoter holding | 48.93% (Sep 2026) vs 49.93% (Dec 2024) | ✅ | — | drifting down ~1 pp in 8 quarters |
| Dividend | ₹2/share (0.11% yield) | 0.11% | ₹2.00 | ✅ |

**Profit trend (Screener):** net profit ₹1,521 Cr (FY21) → ₹5,233 Cr (FY26). EPS grew ₹32.42 → ₹61.41 over FY23–26, a 23.7% CAGR (`calc`). Q2 FY27 PAT was ₹1,630 Cr (+41% YoY). Part of the jump is credit costs falling back from the FY26 peak, so TTM EPS already includes a cyclical tailwind.

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** borrows at ~8–9% wholesale (banks, NCDs, ECB, securitisation) and lends at higher rates. Main books: vehicle finance (53% of AUM, Jun 2026), loan against property (24%), home loans (10%), CSEL (6.8%), MSME (4.3%), SBPL (1.6%) and gold (0.9%) (CARE, Jun 2026). NIM is ~7.9–8.0% of assets.
- **In 10 years:** very likely still financing used and new commercial vehicles and small businesses in semi-urban India.
- **Key variables:** credit cost through the cycle, cost of funds, and the growth pace of the unsecured or newer books.
- **Why not 5 stars:** lender accounts are opaque from outside (staging, write-offs, restructuring). Asset quality is only proven when a downturn arrives.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Cholamandalam | Lender benchmark | Pass? |
|---|---|---|---|
| ROE | 19.4% FY26 (Screener; `calc` 5,233 ÷ avg equity = 19.3%); 21.2% Q1 FY27 (company call); 5-yr avg 20% | >15–18% | ✅ |
| ROA / ROTA | 2.35% FY26 (CARE); 3.7% Q1 FY27 annualised, management basis | >2% | ✅ (CARE's upgrade trigger is a sustained ROTA >3%) |
| GNPA / NNPA (RBI rules) | 4.44% / ~2.9% (Sep 2026); 4.36% / 2.87% (Mar 2026) | <3% / <1.5% | ❌ |
| Gross / Net Stage 3 (Ind AS) | 3.25% / ~1.78% (Sep 2026) vs 3.05% / 1.61% (Mar 2026) and 2.81% / 1.54% (Mar 2025) | falling | ⚠️ up YoY, down QoQ |
| Stage 3 provision coverage | 45.3% (Sep 2026, down 41 bps QoQ) | >50% | ⚠️ |
| Credit cost | 1.59% of assets FY26 (1.40% FY25); ~1.5% Q1 FY27; FY27 guide ~1.4% | <1.5% | ⚠️ improving |
| NIM | ~7.9% Q2 FY27, 8.0% H1 (deck, via search summary) | stable | ✅ |
| CRAR / Tier 1 | 20.62% / 16.02% (Sep 2026) | >15% (RBI) | ✅ |
| Gearing | ~7.2x (Mar/Jun 2026), 6.72x debt/equity (Sep 2026) | <6x for comfort | ⚠️ |

**Newer and unsecured books (the task's specific ask):**
- **CSEL:** AUM ₹15,884 Cr in Jun 2026, +12% YoY, now ~6–7% of AUM. FY26 stress came from the legacy fintech-partnership book (ended after rising delinquencies and RBI's cap on default guarantees). CARE says the run-down "supported improvement" by Q4 FY26. In the July 2026 call, an analyst noted Stage 3 rose in Q1 for most product lines **except CSEL**; management said CSEL credit losses would keep falling. Segment Stage 2/3 and credit-cost percentages for CSEL were **not found in a primary source: Grey.**
- **SME / SBPL:** AUM +39% and +40% YoY (₹9,923 Cr and ₹3,730 Cr, Jun 2026). These growth rates are well above the book's average, on small and still-seasoning books. No segment Stage 3 data found: **Grey.**
- **LAP:** Stage 3 is ~2.3–2.5%, credit loss ~0.3–0.37% (company, Q1 FY27 call). Cofacto flags LAP segment profit −18% QoQ in Q2 FY27.
- **Vehicle finance:** GS3 was 3.84% (Mar 2026) and 4.05% (Jun 2026), up from 3.52% (Mar 2025). The FY26 stress was in HCV, LCV, tractor and used vehicles (CARE).
- **New businesses** were 20% of FY26 disbursements and 13% of AUM (CARE). Q2 FY27 consumer-loan disbursements were +103% YoY (Sovrenn). This is the line to watch.

**On the other hand:** NIM near 8%, falling funding costs and ~3% opex give a large buffer before provisions. Pre-provision profit was ₹10,496 Cr in FY26, about 4.7% of AUM (est.). Credit cost would need to roughly triple before the company loses money.

## Gate 3 — Moat ★★★★☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Cost of funds (parentage) | Yes | Murugappa group, AA+/AAA ratings, diversified funding mix | Stable |
| Distribution / underwriting data | Yes | ~1,600 VF branches, 2,600 locations, decades of used-CV loss data | Widening |
| Scale | Yes | ₹2.68 lakh Cr AUM, among the top 3 vehicle financiers (est.) | Widening |
| Switching costs / network effects | Weak | Borrowers shop on rate and speed | — |

**If a competitor got ₹10,000 Cr:** banks (HDFC, ICICI, Axis) and Shriram compete head-on in vehicle finance already. The edge is in underwriting rural, self-employed borrowers whom banks avoid, and that edge is narrower in the new books.
**On the other hand:** lending is a commodity, and a moat is only visible through a credit cycle. The FY26 CSEL fintech experience shows underwriting mistakes do happen.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Strong: 10-yr profit CAGR 25%. FY27 credit-cost target of 1.5% met in Q1 (company call) |
| Capital allocation | Growth-first. AUM +25% against ROE ~19–20% needs regular equity: ₹4,000 Cr QIP+CCD in FY24 (CCDs fully converted by Sep 2026) and a new ₹5,000 Cr raise approved (~3.3% of market cap, `calc`). Dividend payout is token |
| Shareholder alignment | Promoters (Murugappa / Cholamandalam Financial Holdings) 48.93%. Down 1.0 pp in 8 quarters, partly because the CCD conversions enlarged the base (est.). No pledge reported in secondary sources |
| Governance | Allegations published in late 2025 covered GNPA under-reporting, cash collections and related parties; management called them "malicious and baseless" (Quartr, 23 Dec 2025). No RBI, SEBI or ED action found. **Grey: allegations not independently resolved** |
| Auditor | Name and FY26 opinion **not read: Grey** |
| Runs without the CEO? | Yes: professional management under a 125-year-old group |

Score capped at 3: equity raising is recurring, and the governance allegations and the auditor's opinion can't be cleared from what was read.

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value |
|---|---|
| PE, TTM | **24.1x** (₹1,760.60 ÷ ₹73.03, `verify-valuation`); Screener 24.3x, stockanalysis 24.11x |
| PE, FY26 EPS (band basis) | 28.7x → **54th percentile** of 10-yr band (p10 19.2x, median 28.2x, p90 35.0x, min 8.9x in FY20) |
| PE on TTM EPS vs band | 24.1x → 25th percentile (flatters, as TTM leads the band's EPS) |
| Forward PE | 19.97x (stockanalysis consensus) |
| P/B | **4.37x** (Screener BV ₹403) |
| P/B history (FY-end close ÷ FY-end BVPS, `calc`) | FY18 4.42 · FY19 3.65 · **FY20 1.53** · FY21 4.77 · FY22 5.01 · FY23 4.35 · FY24 4.96 · FY25 5.39 · FY26 3.78. Today is mid-range |

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹73.03):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹1,760.60 |
|---|---|---|---|---|---|
| Bull | 22% | 30x | ₹132.6 | ₹3,978 | +126% |
| Base | 18% | 24x | ₹120.0 | ₹2,880 | **+64% (~17.8%/yr)** |
| Base, conservative (sensitivity) | 16% | 22x | ₹114.0 (est.) | ₹2,508 | +42% (~12%/yr) |
| Bear, mild | 0% | 19.2x (p10) | ₹73.0 | ₹1,402 | −20% |
| Bear, credit cycle | 0% | 15x | ₹73.0 | ₹1,095 | **−38%** |

- **Base growth reasoning:** guided AUM growth is 20–25% and FY23–26 EPS grew at 23.7% a year. From that, take off the ~3.3% dilution from the ₹5,000 Cr raise, and allow for credit costs (already near the low end at ~1.4–1.5%) having little room left to fall. That leaves 16–18% EPS growth. 24x is the band's 25th percentile.
- **Floor check:** in FY20 the stock traded at 1.5x book and 8.9x PE, so the credit-cycle bear is not the worst case seen in the band. At ~7x gearing, a 2020-style shock combined with a CSEL or new-book relapse could cut EPS, not just hold it flat.
- **Entry price for ~12%/yr:** base ₹2,880 ÷ 1.12³ = **₹2,050** (est.). Conservative base ₹2,508 ÷ 1.12³ = **₹1,785** (est.). Today's ₹1,760.60 sits just below the conservative level: a thin margin, not a wide one.
- **Would you add if it halved?** At ~₹880 it would be ~12x TTM EPS and ~2.2x book. That's attractive if the drop came from the market, dangerous if it came from credit.

## Gate 6 — Discipline

Not scored. The stock is +30% in FY27 to date and −9.8% from its 52-week high (₹1,952.50). It returned 12.1%/yr over 3 years while EPS compounded ~24%, so the multiple has already compressed from ~35x to ~29x on FY EPS. That is not a chase, but not a panic price either.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge >25% or rising | ✅ Clear: none reported (secondary sources); **filing not read** | Screener shareholding, Business Standard (Sep 2025) |
| Auditor resigned / qualified opinion | ⚪ Grey: auditor name and FY26 opinion not read | — |
| Cash conversion (OCF < 50% PAT) | N/A for a lender. 5-yr OCF −₹1,30,793 Cr is loan-book growth; H1 FY27 OCF −₹19,806 Cr was funded by ₹20,737 Cr of net borrowing | Screener; Cofacto |
| Related-party / group money | ⚪ Grey: management says related-party deals are at arm's length (Murugappa Management Services <₹1 Cr/yr); annual report not read | Quartr (Dec 2025) |
| SEBI / ED / SFIO / RBI action | ✅ None found. FY26 filing says no fines to report; late-2025 allegations had no regulatory finding (limited search) | NSE governance filing (search snippet); Quartr |
| GSM list | ✅ Nifty 50-size F&O stock; list not checked directly | — |
| Dilution (>25% in 3 yrs or cheap insider allotments) | ✅ Clear: equity capital ₹164 → ₹170 Cr (+3.7%, FY23–26); FY24 QIP included promoters at market terms; ₹5,000 Cr raise pending (~3.3%) | Screener; CARE (Aug 2026) |
| ⚠️ Promoter holding −10 pp in 3 yrs | ✅ Clear on 8 quarters (−1.0 pp); 3-yr series not seen | Screener |
| ⚠️ Contingent liabilities / standalone–consolidated gap | ⚪ Grey: FY26 PAT standalone ₹5,220 Cr vs consolidated ₹5,233 Cr (0.25% gap); contingent liabilities not checked | CARE; Screener |
| ⚠️ ASM / free float | ✅ Clear: ₹275 Cr average daily turnover | `india_data.py quote` |

---

## Key risks

1. **Credit cycle in vehicle finance:** VF is 53% of AUM, and its GS3 rose to 4.05% (Jun 2026). A freight or rural slowdown hits it first.
2. **New-book seasoning:** SME and SBPL are growing ~40% a year, and Q2 consumer disbursements rose 103%. Losses in fast-grown books show up 12–24 months later, as the fintech CSEL book showed in FY26.
3. **Leverage and dependence on wholesale funding:** ~7x gearing; finance cost is 46% of income and rising (Cofacto). A funding squeeze like 2018 (IL&FS) would hit growth and margins together.
4. **Recurring dilution:** growth faster than ROE means equity raises every 2–3 years.
5. **Governance overhang:** allegations made in late 2025 remain denied but not independently resolved.

---

## Mirror test

> "I'm buying Cholamandalam at ₹1,760.60 because:
> 1. The business is lending to semi-urban vehicle owners and small businesses at ~8% NIM; I understand it.
> 2. Its moat is underwriting data, distribution and Murugappa-backed funding costs; widening in VF, unproven in the new books.
> 3. Management has a long record; the open items are the unread FY26 auditor's opinion and the unresolved late-2025 allegations.
> 4. The price is ~30–39% below the 3-year base-case value (₹2,508–2,880, est.), but only ~1% under the conservative 12%/yr entry level (₹1,785, est.): a thin margin of safety.
> 5. If I'm wrong, the downside is ~38% in a credit-cycle bear, worse in a 2020-style shock."

**Can be completed, but lines 3 and 5 carry open items. Grey.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| Cholamandalam Inv. & Fin. | ❓ Grey | ★★★★☆ | ★★★☆☆ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | A high-quality compounder at a fair price, with ~7x gearing, moderate asset quality and recurring dilution. Close the auditor and governance gaps; entry ≤ ~₹1,785 (est.). |

**Gaps to close before acting:** read the FY26 annual report (auditor's opinion, related parties, contingent liabilities); get segment Stage 2/3 and credit cost for CSEL, SME and SBPL from the Q2 FY27 investor deck; confirm the shareholding-pattern pledge figure.

> "Rule No. 1: Never lose money. Rule No. 2: Never forget rule No. 1." — Warren Buffett

---

## Sources

- Screener.in, CHOLAFIN consolidated: https://www.screener.in/company/CHOLAFIN/consolidated/ (fetched 20 Dec 2026)
- stockanalysis.com, NSE:CHOLAFIN statistics (updated 20 Dec 2026): https://stockanalysis.com/quote/nse/CHOLAFIN/statistics/
- Local NSE bhavcopy store: `tools/india_data.py quote / pe-band / history / marketcap CHOLAFIN` (data to 18 Dec 2026)
- CARE Ratings press release, Aug 2026: https://www.careratings.com/upload/CompanyFiles/PR/202608120859_Cholamandalam_Investment_and_Finance_Company_Limited.pdf
- Q1 FY27 earnings call transcript (28 Jul 2026): https://files.cholamandalam.com/Chola_FY_27_Q1_Transcript_Kotak_16c010173a.pdf
- Sovrenn, Q2 FY27 concall summary: https://www.sovrenn.com/knowledge/cholamandalam-investment-and-finance-company-q2-fy27-concall-35-872-cr-disbursements-outlook
- Cofacto / CompoundingAI, Q2 FY27 analysis (29 Oct 2026): https://compoundingai.in/market-news/cholafin-q2-fy27-results-analysis
- Quartr status-update summary (23 Dec 2025): https://quartr.com/events/cholamandalam-investment-and-finance-company-limited-511243-status-update_Fg9Lojvg
- Search summaries: Multibagg FY26 results; quartr Q2 FY27 deck items (NIM 7.9%, GNPA 4.44%)
