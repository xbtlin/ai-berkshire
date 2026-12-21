# Glossary

Domain terms used in code, skills and reports. Keep entries short; link to the module that owns the concept.

**Checklist result**: the structured outcome of one `/investment-checklist` run for one company: verdict (PASS / GREY / FAIL), veto (none, or a named rule that *fired* or is *contested*), five star scores, current PE with its basis, entry price with its basis, a one-line reason, the report path, data issues, and an optional independent audit. Owned by `tools/checklist_result.py` (schema, validation, loading); stored one file per company in `local/stage2_results/{SYMBOL}.json`. _Avoid_: "stage-2 JSON", "agent output".

**Checklist facts**: the findings a schema-2 Checklist result records so the verdict can be computed rather than judged: price, regular dividend yield, reported EPS, base-case EPS in three years, the encumbrance / receivables / auditor findings in the form the user's rulings need, any other vetoes, and an optional explicit downgrade. `checklist_result.compute_verdict(facts, target_base)` turns them into the verdict; a rule change is a recompute over stored facts, not an agent re-run. _Avoid_: "inputs", "evidence".

**Price ceiling**: the highest verdict price allows when no veto fires, from the base-case return (price CAGR to `target_base` plus regular dividend yield, 3 years): below 8%/yr FAIL, 8% to under 12% GREY, 12% or more PASS, and a PASS also needs the flat-multiple return (today's PE on reported EPS) at 12% or more. Vetoes and a downgrade can only lower it. Thresholds are constants in `tools/checklist_result.py`, each tied to a dated user ruling.

**Entry price**: the price at which the base case returns about 12% a year over three years (an estimate). Always paired with an **entry basis**: `price-only` or `incl-dividends`. Comparisons between companies use the same basis.

**Contested veto**: a veto rule that fires as written but whose application is disputed on substance (e.g. a non-disposal undertaking counted as encumbrance). The verdict stays GREY until the user decides; a *fired* veto always means FAIL.

**Price history**: one company's adjusted daily prices from btag's NSE price store, read through `tools/india_prices.py`: EQ series plus BE/BZ days, splits/bonuses/demergers adjusted in the store (across ISIN changes), `ca_suspect` and `jump` marking days whose long-run returns can't be trusted. _Avoid_: "repaired prices" (the repair step no longer exists in ai-berkshire).

**Company fundamentals**: one company's annual figures from the cached Yahoo data, in ₹ (shares as a count), oldest year first, under plain line names (revenue, net income, gross profit, EBIT, interest, operating cash flow, capex, equity, debt, shares), from `india_fundamentals.company(symbol)`. Currency is decided there once, with a cached, dated exchange rate; nothing reads Yahoo's raw row names elsewhere. _Avoid_: "Yahoo data" for the normalised figures.

**Screen track**: which stage-1 rules apply to a company. *Standard*: all seven rules plus the India cash-conversion veto. *Financial* (Yahoo industry banks, credit services, mortgage finance, insurance, financial conglomerates, capital markets, asset management): only ROE (R1), net margin (R6) and share-count growth (R7), because FCF, gross margin, OCF/NI and interest cover say nothing about a lender's or broker's book.

**Stage-2 batch**: a named, dated list of companies chosen from a numbers screen for full checklists (`local/stage2/batches/{name}.json`, built by `tools/stage2.py select`). It fixes each company's report folder and the report date, and `status` measures it against the Checklist results (done / invalid / not started). _Avoid_: "the list", "wave" (a wave is just the ~9 agents running at once).
