# AU Small Finance Bank — Buffett Pre-Purchase Checklist

**Ticker:** NSE: AUBANK · **Data cut-off:** price at close 18 Dec 2026; financials to Q2 FY27 (quarter ended 30 Sep 2026; results release dated 24 Oct 2026); ₹6,000 Cr QIP allotted 10 Dec 2026 · **Report date:** 21 Dec 2026
**All amounts:** ₹ crore (Cr) unless stated. FY = April–March. Track: financial (small finance bank, universal-bank licence pending). Screener's `/consolidated/` page stops at FY17 (its 228x P/E and 22.3% ROE there are stale artefacts), so all annual figures are **standalone**; the bank has no material operating subsidiary in its filings that I read (subsidiaries not verified).

> For research and learning only. Not investment advice.

---

## Verdict: ✅ PASS (no veto; base case ~25.0%/yr price + 0.1% dividend ≈ 25.1%/yr; break-even exit PE for 12%/yr is 20.1x, below the band's 10th percentile)

- **No red flag fires.** FY26 audit opinion is unmodified (MSKA & Associates + Mukund M Chitale & Co., 27 Apr 2026). No promoter pledge shown in any quarter Dec-25 to Sep-26 (Zerodha, fetched), and the FY26 Reg 31(4) declaration reports no encumbrance by the promoter group (search excerpt of the NSE copy; the PDF timed out twice).
- **Earnings:** TTM PAT ₹3,153 Cr (+45%), Q2 FY27 PAT ₹858 Cr (+53%). ROA 1.7%, GNPA 1.99%, NNPA 0.81%, credit cost 0.8%. The Fincare microfinance stress (FY25 credit cost 1.3%) has largely passed.
- **Valuation (post-QIP, 81.45 Cr shares):** 29.6x FY26 EPS, about the 30th percentile of its own FY18–26 band like-for-like (est.); 24.8x TTM; **2.84x pro forma book** (₹337.5). Dividend yield 0.10%.
- **Base case:** ₹1,873 in 3 years (20% EPS growth, 28x exit). Price CAGR **25.0%/yr + 0.10% dividend = ~25.1%/yr**. Price-only entry for 12%/yr: **₹1,333 (est.)**, 39% above today's price.
- **Why only ★3 on business and moat:** 5-yr ROE is ~14% and post-QIP ROE ~12.5–12.9%, below the 15% bar. CASA is 29.5%. The bank pays an 80–90 bp deposit premium and keeps issuing equity.
- **Why ★3 business still allows PASS:** every other PASS in this batch scored business ★4; AU is the first at ★3. ★3 here is "adequate", not weak: 6 of 8 lender metrics pass (ROA 1.7%, GNPA 1.99%, NNPA 0.81%, PCR 83%, credit cost 0.8%, CRAR 18.5% pre-QIP). The ROE shortfall comes mostly from excess capital (pro forma CRAR ~23%), not from weak returns on assets. Axis Bank (also business ★3) was GREY on price (~9%/yr), not on business. A reader who treats ROE <15% as disqualifying should read this as GREY.

---

## Information richness: Grade A−

Listed July 2017, F&O stock, broad broker coverage. MFI/credit-card share of the book, CET1 and the post-QIP CRAR (23.3%) come from headlines or search summaries, not the investor presentation (au.bank.in returned 429). Consensus-trap warning: "first SFB to become a universal bank, deposit costs will fall" is the bull narrative; the final licence is not yet granted.

---

## Core data (two sources, cross-checked)

| Metric (₹ Cr unless stated) | Value | Screener.in | stockanalysis / Zerodha | Check |
|---|---|---|---|---|
| Price (18 Dec 2026) | ₹958.30 | ₹952 (21 Dec) | ₹953.20 (stockanalysis, 21 Dec intraday) · ₹958 (Zerodha) | ✅ NSE bhavcopy (local store) |
| Shares outstanding | **81.45 Cr** (paid-up ₹814.46 Cr ÷ FV ₹10, post-QIP) | mcap/price ⇒ 81.4 Cr | 75.20 Cr (stockanalysis, **pre-QIP, stale**) | ✅ psuconnect: paid-up ₹751.96 Cr → ₹814.46 Cr after 6.25 Cr QIP shares |
| Market cap | ₹78,050 Cr | ₹77,537 Cr | ₹77,566 Cr (Zerodha) · ₹71,677 Cr (stockanalysis, pre-QIP) | ✅ 0.66% vs Screener (`india_data.py marketcap`); stockanalysis gap >5% explained by the QIP |
| TTM net profit | ₹3,153 | 668+832+796+858 | ₹3,153 (stockanalysis) | ✅ |
| TTM EPS (reported / post-QIP) | ₹42.11 / **₹38.71** (calc) | 42.11 | 41.55 | ✅ |
| FY26 / FY25 net profit | ₹2,641 / ₹2,106 (EPS 35.30 / 28.29) | ✓ | ₹2,641 (Zerodha) | ✅ |
| Book value / share | ₹285.8 (Sep-26: 751.96 + 20,740) · **₹337.5 pro forma** incl. ₹6,000 Cr QIP (calc, issue costs ignored) | ₹286 | — | ✅ |
| Dividend (FY26) | ₹1.00 · yield 0.10% | 0.10% | ₹1.00, ex 31 Jul 2026 | ✅ |
| Stage-1 (Yahoo) | avg ROE 13%, profit CAGR 23%, PE last FY 29.5x, mcap ₹77,806 Cr | 5-yr ROE 14%, 3-yr profit CAGR 23% | FY26 PE on post-QIP shares 29.6x (calc) | ✅ consistent |

**Share history:** equity capital ₹44 Cr (FY16) → ₹284 Cr (FY17, before the July 2017 listing; nature of the issue not verified) → ₹315 Cr (FY22) → ₹667 Cr (FY23: **1:1 bonus, ex 9 Jun 2022**, plus a small further issue, est. from the equity-capital series) → ₹745 Cr (FY25, share issue for the Fincare merger, Apr 2024, est. from the series) → ₹751.96 Cr (Sep-26, ESOPs) → **₹814.46 Cr (Dec-26 QIP, 6.25 Cr shares at ₹960)**. Screener EPS is bonus-adjusted (FY20 check: ₹675 Cr ÷ 30.4 Cr ÷ 2 = 11.1 ✓), and the price store applies the 2022 bonus, so the PE band needs no further adjustment. Shares rose 22.1% from Mar-23 (₹667 Cr capital) to today (calc), while EPS rose 80.7% (FY23 ₹21.42 → post-QIP TTM ₹38.71).

---

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** it takes ₹1.70 lakh Cr of deposits at a 6.41% cost of funds and lends ₹1.50 lakh Cr, two-thirds retail-secured (vehicle, small-business/LAP, mortgages, gold), plus unsecured MFI, personal loans and cards. NIM 5.8%.
- **In 10 years:** very likely a mid-sized universal bank with a retail-secured, Rajasthan/West-and-North-India franchise.
- **Key variables:** deposit cost (the premium paid over larger banks), credit cost in MFI/cards, cost-to-assets (3.9%), and the final universal-bank licence.
- **Why 4 stars:** a secured-lending bank is understandable; the unsecured pieces inherited from Fincare are the less predictable part.

## Gate 2 — Is it a good business? (lender metrics) ★★★☆☆

| Metric (Q2 FY27 unless stated) | AU SFB | Standard | Pass? |
|---|---|---|---|
| ROE (Screener) | FY22 16% · FY23 15% · FY24 13% · FY25 14% · FY26 14% → **5-yr avg ~14%**; Q2 annualised 16.1% (reported); TTM on avg pre/post-QIP equity 12.9%, Q2 run-rate on post-QIP equity 12.5% (calc) | >15% | ❌ just below |
| ROA | 1.7% annualised (fintechbiznews, Business Upturn) | ≥1% | ✅ |
| GNPA / NNPA | 1.99% / 0.81% (2.41% / 0.88% a year ago); NNPA up two quarters running (0.74% → 0.76% → 0.81%) | <3% / <1% | ✅ watch NNPA |
| Provision coverage | 83% incl. technical write-offs (85% in Q4 FY26) | >70% | ✅ |
| Credit cost | **0.8%** incl. guarantee premium (1.2% a year ago); FY26 0.96%, FY25 1.3% (Q4 call coverage, search summary); through-cycle guidance 0.9–1.0% | <1% | ✅ but already below guidance |
| NIM / cost of funds | 5.8% / 6.41% (−43 bp YoY) | — | ✅ |
| CASA | 29.5% (CASA ₹50,289 Cr) | >35% strong | ❌ |
| CRAR | 18.54% pre-QIP; 23.3% pro forma post-QIP (headline only). CET1 not read | Tier 1 >13% | ✅ |
| Growth | gross advances +27.9%, deposits +28.6% YoY; FY27 guidance ~25% | — | ✅ |
| Cost-to-assets | 3.9% (target ~4%) | lower is better | ⚠️ high (branch-heavy) |

**Per-share record:** PAT grew 22.7%/yr FY23→26 but EPS only 18.1%/yr (FY21→26: 13.5%/yr) because of the share issues (calc). **On the other hand:** ROE of 12.5–14% cannot fund 25% loan growth internally, so more equity raises are likely, and credit cost (0.8%) has no further room to fall if guidance (0.9–1.0%) is right.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Underwriting in secured small-ticket retail | Yes | Long vehicle/MSME lending record (history not verified this session); GNPA ≤2.47% in every quarter Sep-23 to Sep-26 including Fincare (Screener) | Stable |
| Low-cost funding | Weak | CASA 29.5%; pays 80–90 bp over peers on deposits (management, Q2 call summary) | Improving if universal licence narrows the premium (not yet evident) |
| Licence/regulatory position | Moderate | First SFB with RBI in-principle approval to become a universal bank (7 Aug 2025); NOFHC condition replaced 6 Mar 2026; final licence applied for, not granted | Widening if granted |
| Scale/cost | Weak | cost-to-assets 3.9% vs large private banks' lower ratios | — |
| Switching costs / network | Weak | vehicle and LAP loans are contestable by HDFC, ICICI, Bajaj, Shriram | — |

**If a rival got ₹1 lakh Cr:** it could buy deposits and branches, but not quickly replicate AU's semi-urban underwriting record. **On the other hand:** the evidence of pricing power is thin. The bank still pays up for deposits, and its ROE is below the large private banks'.

## Gate 4 — Management ★★★★☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Won the first in-principle universal-bank approval given to an SFB (RBI, 7 Aug 2025). Absorbed Fincare's MFI stress: credit cost from 1.3% (FY25) to 0.8% (Q2 FY27), as guided |
| Capital allocation | Payout 3–5%; growth funded by repeated share issues (FY23 and FY25 jumps in equity capital, est.; Dec-26 ₹6,000 Cr QIP at ₹960, a 3.25% discount to the ₹992.25 floor, 5x demand) |
| Leadership | Founder MD&CEO Sanjay Agarwal |
| Promoter alignment | Promoter group 22.66% (Sep-26) → 20.91% after the QIP (Screener). The fall from 25.45% (Mar-24) is dilution (merger, QIP), not selling (est., from the equity-capital series). Sanjay Agarwal individually holds 15.65% (MarketsMojo, Jun-26) |
| Governance | FY26 opinion unmodified; key audit matters: NPA identification/provisioning and IT controls; one Rule 11(g) audit-trail remark (enabled only from 20 May 2025 for certain masters) |
| Runs without the CEO? | Mostly; key-person risk on the founder is real but the senior bench is deep (not assessed in detail) |

## Gate 5 — Margin of safety ★★★★☆

| Metric | Value | History |
|---|---|---|
| PE, FY26 EPS on post-QIP shares (like-for-like) | **29.6x** | band (FY18–26 EPS): min 17.1x · p10 25.7x · p25 28.2x · median 33.2x · p75 41.0x → between p25 and median, **~30th percentile (est.)** |
| PE, TTM (post-QIP EPS ₹38.71) | 24.8x | 7th percentile, but TTM vs lagging-FY EPS flatters it |
| PE, reported TTM EPS ₹42.11 | 22.8x | — |
| Forward PE | 17.8x (stockanalysis, pre-QIP share base) | — |
| P/B | **2.84x** pro forma (₹337.5) · 3.35x on Sep-26 book | FY-end: FY21 6.1x · FY22 5.2x · FY23 3.5x · FY24 3.0x · FY25 2.3x · FY26 3.2x (calc) |
| Dividend yield | 0.10% | — |

**Band choice:** window medians fell steadily (FY18 62x → FY21 31x → FY24–26 27.1–28.5x). The FY18–20 windows (33–62x) were early-listing multiples, paid for a ₹18,833–42,143 Cr balance sheet in its first years as a bank. **Base exit PE is therefore 28x, the median of the last three windows, below the 33.2x full-period median.** On the other side: Zerodha's sector PE is ~11x and P/B ~1.1x; the bear case's 18x (≈2.0x book) is AU being priced closer to a regular mid-sized bank.

**Three scenarios (3 years, `financial_rigor.py three-scenario`, base EPS ₹38.71 TTM on post-QIP shares):**

| Scenario | EPS growth | Exit PE | Target EPS | Target price | vs ₹958.30 | Implied exit P/B |
|---|---|---|---|---|---|---|
| Bull | 25% | 33x | ₹75.6 | ₹2,495 | +160% (37.6%/yr) | ~4.8x (est.) |
| Base | 20% | 28x | ₹66.9 | **₹1,873** | **+95% (25.0%/yr + 0.10% dividend ≈ 25.1%/yr)** | 3.73x |
| Bear | 10% | 18x | ₹51.5 | ₹927 | −3% (−1.1%/yr) | 1.96x |

- **Base bridge (lender logic):** PAT ₹3,153 Cr → ₹5,448 Cr (est.) in 3 years. If assets grow 25%/yr from ₹2.18 lakh Cr (Sep-26 + QIP) to ₹4.25 lakh Cr, year-3 ROA is ~1.42% on average assets (calc), down from 1.56% TTM (calc) and 1.7% reported for Q2; ROE ~13% on a ~₹501.6/share book (est., 97% retention).
- **Growth is above the record:** 20%/yr per share is above both EPS records (FY21→26 13.5%, FY23→26 18.1%). The case for it is the ₹6,000 Cr of new capital, which is in the share count but not yet in TTM profit. The base also assumes a flat share count; one more ₹6,000 Cr raise at ₹1,500 (4 Cr shares) cuts year-3 EPS to ₹63.8 and the base CAGR to 23.0%/yr (calc).
- **Bull ceiling:** universal licence cuts the deposit premium, ROE returns to ~16%, and the market pays the full-period median of 33x.
- **Bear floor (absolute):** an MFI/card stress year like FY25 (credit cost 1.3%) keeps EPS growth at 10%, and the stock trades at 18x, near the low of the Apr 2025–Mar 2026 window on FY25 EPS (18.7x) and the band minimum (17.1x, COVID). That is ~2.0x book, below the lowest year-end P/B in FY21–26 (2.3x, Mar 2025).
- **Break-even for 12%/yr (price only):** exit PE **20.1x** or exit P/B **2.68x** on base EPS/book (calc). 20.1x sits below the band's p10 (25.7x); 2.68x sits between the FY25 trough (2.3x) and the FY24 level (3.0x).
- **P/B cross-check:** at a 3.0x exit book multiple (FY24 level) the price CAGR is 16.2%; at 2.5x it is 9.4% (calc). The 3.73x base P/B sits inside the FY21–26 range (2.3–6.1x) but above the last three years (2.3–3.2x). This is the weakest link in the base case.
- **Sensitivity (price only, %/yr):**

| | Exit 22x | Exit 25x | Exit 28x |
|---|---|---|---|
| 16% growth | 11.5% | 16.4% | 20.9% |
| 20% growth | 15.4% | 20.4% | 25.0% |
| 24% growth | 19.2% | 24.4% | 29.2% |

  Only the lowest-growth, lowest-multiple corner falls below 12%.
- **Entry for 12%/yr on price alone:** ₹1,872.9 ÷ 1.12³ = **₹1,333 (est.)**, 39.1% above today (calc).
- **Would you add if it halved?** At ~₹479 it would trade at ~1.42x pro forma book (calc) with a 1.7% ROA. Yes, if the fall was not caused by an asset-quality break.

## Gate 6 — Discipline

Not scored. The stock is −3.0% over 1 year, +8.6%/yr over 3 and +11.6%/yr over 5, 16% below its 52-week high (₹1,144.10). The QIP priced at ₹960, roughly today's price, after 5x institutional demand. No FOMO signal; the case is a compounding bank at the low end (not the bottom) of its own PE range.

---

## India red-flag checks

| Check | Result | Basis |
|---|---|---|
| Promoter pledge/encumbrance >25% or rising | ✅ **Clear, with caveats.** Pledge "--" for Dec-25 to Sep-26 (Zerodha, fetched); 0 pledged at Jun-26 (MarketsMojo, search summary). FY26 Reg 31(4) declaration (2 Apr 2026, signed by Sanjay Agarwal, covering 3 promoters and 3 promoter-group entities): "no encumbrance has been made by any of the following persons", with the standard "other than those already disclosed" wording (search excerpt of the NSE copy; PDF timed out twice, scanx 403). The declaration covers the year to 31 Mar 2026; Apr–Sep 2026 rests on aggregators only, and the Sep-26 SHP encumbrance column (which would show any NDU) was not read directly | Zerodha, MarketsMojo, NSE filing excerpt (21 Dec 2026) |
| Auditor resigned / qualified opinion | ✅ Clear: FY26 unmodified, no EoM; Rule 11(g) audit-trail remark only | IIFL auditor's-report page |
| Cash conversion (OCF/PAT) | n/a for banks | brief: financial track |
| Material related-party / group lending | ⚪ Grey: not verified (RPT note not read) | — |
| SEBI / ED / SFIO / CBI action | ✅ None found in searches (limited) | web searches 21 Dec 2026 |
| GSM list | ✅ Not plausible for an F&O stock with ₹227 Cr daily turnover; not checked directly | NSE bhavcopy |
| Dilution >25% in 3 yrs | ✅ Clear but close: shares +22.1% Mar-23 → Dec-26 (3.7 yrs), with EPS +80.7% (FY23 → post-QIP TTM) | Screener, psuconnect |
| ⚠️ Promoter holding down >10 pp in 3 yrs | ✅ Clear: 25.45% (Mar-24) → 20.91% (post-QIP), −4.5 pp, dilution-driven | Screener |
| ⚠️ Contingent liabilities / standalone vs consolidated gap | ⚪ Grey: not verified (consolidated page stale at FY17) | — |
| ⚠️ ASM / free float | ✅ Clear: ₹227 Cr daily turnover, 52.4% delivery | NSE bhavcopy |

---

## Key risks

1. **Unsecured book:** MFI (inherited from Fincare) and cards caused FY25's 1.3% credit cost. Management calls MFI "stabilised", with ~92% of it covered by the CGFMU guarantee (Emkay, search summary). NNPA has ticked up two quarters running.
2. **Funding cost:** CASA 29.5% and an 80–90 bp deposit premium. Growth of 25% needs deposits growing faster than the system's 18%.
3. **Universal-bank licence:** in-principle approval (7 Aug 2025) was valid for 18 months, i.e. to about early February 2027 (est.); the final licence is applied for, not granted. Delay or added conditions would remove the main re-rating argument.
4. **Serial dilution:** ROE of 12.5–14% vs 25% growth means more QIPs; per-share growth has lagged profit growth.
5. **Multiple risk:** the base case needs ~3.7x book; at 2.5x book the return falls to ~9.4%/yr.

---

## Mirror test

> "I'm buying AU Small Finance Bank at ₹958.30 because:
> 1. It is a retail-secured lender funded by retail deposits, NIM 5.8%, ROA 1.7%. I understand it.
> 2. Its moat is underwriting in small-ticket secured credit plus a soon-to-be universal licence; **stable, not yet widening** (CASA 29.5%).
> 3. Management is founder-led, delivered the Fincare clean-up and the licence; equity-hungry but transparent. Trustworthy.
> 4. The price is ~0.72x of the 12%/yr entry price (₹958.30 ÷ ₹1,333, calc); the entry is 39% above today.
> 5. If I'm wrong, the bear case is ~−3% to ₹927 (~2.0x book); a 23% pro forma CRAR makes a capital wipe-out unlikely."

**All five lines can be written; line 2 is the weakest. Pass.**

---

## Summary

| Company | Result | Competence | Good business | Moat | Management | Margin of safety | Conclusion |
|---|---|---|---|---|---|---|---|
| AU Small Finance Bank | ✅ Pass (no veto) | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★★★☆ | ★★★★☆ | A 1.7%-ROA retail bank at 29.6x FY26 EPS (~30th percentile of its own band, est.) / 24.8x TTM / 2.84x pro forma book. Base ~25.1%/yr (25.0% price + 0.1% dividend); break-even exit 20.1x. ROE ~14% and repeated raises keep business and moat at ★3. |

**Gaps to close before acting:**
- Read the Sep-26 NSE shareholding pattern (encumbrance column) and the full Reg 31(4) PDF.
- Read the Q2 FY27 investor presentation: MFI and card share of the book, SMA, CET1, post-QIP CRAR, cost-to-income.
- Read the FY26 annual report: related parties, contingent liabilities, subsidiaries.

> "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." — Warren Buffett. AU sits between the two: a good bank in the lower third of its own PE range, but still a ~14% ROE business that keeps asking shareholders for capital.

---

## Sources

- Screener.in, AUBANK standalone and consolidated: https://www.screener.in/company/AUBANK/ · https://www.screener.in/company/AUBANK/consolidated/ (fetched 21 Dec 2026)
- stockanalysis.com: https://stockanalysis.com/quote/nse/AUBANK/ · Zerodha: https://www.zerodha.com/markets/stocks/NSE/AUBANK/
- NSE bhavcopy via `tools/india_data.py` (quote, pe-band, marketcap, history; data to 18 Dec 2026)
- QIP: https://www.psuconnect.in/bank-news/au-small-finance-bank-raises-6000-crore-via-qip-allots-6-25-crore-shares-at-960/69223 ; BusinessToday 11 Dec 2026; multibagg (pro forma CRAR 23.3%, headline)
- Q2 FY27: https://fintechbiznews.com/lenders-banks/au-sfbs-core-ppop-grew-31-yoy-to-rs1480-cr ; Sovrenn concall summary https://www.sovrenn.com/knowledge/au-small-finance-bank-q2-fy27-concall-29-deposit-growth-outlook ; CRAR 18.54% (Business Upturn via search summary)
- Q4 FY26 credit cost, PCR, MFI guarantee cover: Angel One, Upstox, Emkay via search summary
- Auditor's report FY26: https://www.indiainfoline.com/company/au-small-finance-bank-ltd/reports/auditors-report
- Universal bank: RBI press release (7 Aug 2025); NSE filing 7 Mar 2026 (NOFHC condition replaced), via search summaries
- Pledge: Zerodha; MarketsMojo (Jun-26); Reg 31(4) declaration (NSE, 2 Apr 2026, search excerpt)

---

## Audit note (added 21 Dec 2026, from company filings)

- **Price / market cap:** close 21 Dec 2026 ₹953.90 (NSE bhavcopy, `india_data.py quote`; report used ₹958.30 for 18 Dec). Shares 81.45 Cr reconciled three ways: Sep-26 capital ₹751.96 Cr + 6.25 Cr QIP shares (psuconnect) = ₹814.46 Cr; Screener mcap ₹77,691 Cr ÷ ₹953.90 = 81.45 Cr; Mar-26 SHP total 74.83 Cr shares before ESOPs and the QIP. Market cap ₹77,691 Cr, 0.20% off Screener's ₹77,537 Cr figure from 18 Dec ✅.
- **TTM profit:** ₹668 + ₹832 + ₹796 + ₹858 = ₹3,154 Cr (Screener quarterly; Q2 ₹858 Cr and H1 ₹1,654 Cr match the Q2 FY27 press release and the 24 Oct 2026 call transcript) ✅. Post-QIP EPS ₹38.73. The report adds nothing back. One-offs found: (a) Q1 FY27 includes a **one-time provision charge of ₹23 Cr**, which management called one-time in the 25 Jul 2026 call. It depresses TTM, and the report correctly leaves it in. (b) Treasury income adds no gain: it was lower YoY in Q2 FY27 (Q2 transcript) and showed a ₹17 Cr loss in Q4 FY26 (results coverage). (c) Q4 FY26 provisions of ₹269 Cr sit below the ₹359–372 Cr run-rate of Q1–Q2 FY27. Management did not call this one-time, but normalising it gives TTM ≈ ₹3,077 Cr (calc).
- **Lender metrics, Q2 FY27** (press release reproduced by equitybulls/psuconnect, plus the Q2 call transcript): GNPA 1.99%, NNPA 0.81%, PCR 83% incl. technical write-offs, ROA 1.7%, ROE 16.1%, CRAR 18.54%, NIM 5.8%, CASA 29.5%. Credit cost is 0.8% incl. guarantee premium, or 73–74 bp excl. CGFMU per the call. All ✅ as reported. One third-party note cites PCR 59.66%, probably excluding technical write-offs: not reconciled. Still **not verified**: CET1/Tier 1, the post-QIP 23.3% CRAR, and the FY25/FY26 credit cost (the Q4 FY26 transcript on nsearchives timed out twice).
- **Vetoes:** the **Mar-26 shareholding pattern (company filing, read directly)** answers "No" for promoter Pledge, Non-Disposal Undertaking and other encumbrance, and records no lock-in. Promoter rows: Sanjay Agarwal 15.18%, Jyoti Agarwal 3.06%, Shakuntala Agarwal 2.42%, MYS Holdings 1.40%. Sep-26: the filing itself was not found (au.bank.in URL guesses returned 404; the API route was not used). Zerodha shows "--" pledge for every quarter Dec-25 to Sep-26, and Arthneeti reports no pledge. **No veto fires.** FY26 auditor's report (MSKA & Associates + Mukund M Chitale & Co., 27 Apr 2026, text via IIFL): unmodified, no emphasis of matter, KAMs on NPA provisioning and IT controls, one Rule 11(g) audit-trail remark ✅. Only one source: the NSE Q4 integrated filing timed out. Related parties and contingent liabilities are still not verified.
- **Minor correction:** Sanjay Agarwal's individual stake is 15.18% in the Mar-26 filing, against the report's 15.65% (MarketsMojo, Jun-26). Not material.
- **Base case recomputed** (`financial_rigor.py calc`, today's ₹953.90): ₹1,873 over 3 years = **25.2%/yr price + 0.10% dividend ≈ 25.3%/yr** (report: 25.1%). Sensitivities: flat 24.6x TTM PE, no re-rating, gives 20.0% + 0.1%. Q4 provisions normalised (TTM ₹3,077 Cr) at 28x gives 24.2%. Flat P/B of 2.83x on the base year-3 book of ₹501.6 gives 14.1% + 0.1%. No add-backs exist to strip. **Every case stays ≥12%/yr.** Entry ₹1,333 unchanged.
- **Outcome: confirmed (PASS).** No written rule fires. The open judgement is the one the report already flags: business ★3 (ROE ~14%, serial dilution) next to a PASS.
