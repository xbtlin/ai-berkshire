#!/bin/bash
# Quarterly India screen (launchd: com.algogains.aib.india-quarterly; 22 Feb, 7 Jun, 22 Aug, 22 Nov at 09:00,
# about a week after the SEBI results deadlines: 45 days after a quarter, 60 days after the fiscal year).
# 1. refresh index membership (Nifty 50 / 500 / Smallcap 100) from NSE, and the whole-market liquid universe
#    "nseliquid" (every main-board stock averaging >= ₹1 Cr/day over 63 sessions, ~1,800 names)
# 2. re-fetch Yahoo fundamentals for all nseliquid members (covers the Nifty 500 too; slow: ~1,800 requests)
# 3. re-run the stage-1 numbers screen for nifty500 and nseliquid -> reports/India-screens/{index}-screen-YYYYMMDD.*
#    plus the nseliquid consolidated report
# 4. run the weekly job (prices, price watch, index reports, site)
# Full checklists are NOT re-run automatically (they cost $2-4 each); review the new screen and decide.
set -uo pipefail
export PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin   # launchd starts with a bare PATH
PY=/Library/Frameworks/Python.framework/Versions/3.13/bin/python3
AIB=/Users/kkg/Desktop/Companies/Algogains/ai-berkshire
notify() { /usr/bin/osascript -e "display notification \"$2\" with title \"AIB India: $1\"" >/dev/null 2>&1 || true; }
fail() { echo "FAILED: $1"; notify "quarterly job failed" "$1 (see local/logs)"; exit 1; }

echo "=== $(date '+%F %T') quarterly start"
cd "$AIB" || fail "repo missing"
for i in nifty50 nifty500 niftysmallcap100 nseliquid; do "$PY" tools/india_data.py index "$i" --refresh >/dev/null || fail "index refresh $i"; done
"$PY" tools/india_fundamentals.py fetch --index nseliquid --refresh || fail "fundamentals fetch nseliquid"
"$PY" tools/india_fundamentals.py fetch --index nifty500 || fail "fundamentals fetch nifty500 (only names not refreshed above)"
D=$(date +%Y%m%d)
for i in nifty500 nseliquid; do "$PY" tools/india_screen.py --index "$i" || fail "numbers screen $i"; done
"$PY" tools/india_index_report.py --index nseliquid || fail "nseliquid report"
"$PY" tools/report_pdf.py reports/India-screens/nifty500-screen-$D.md reports/India-screens/nseliquid-screen-$D.md \
    reports/India-screens/nseliquid-consolidated-$D.md || fail "screen PDFs"
/bin/bash "$AIB/scripts/india_weekly.sh" || fail "weekly steps"
notify "quarterly screen done" "New Nifty 500 screen in reports/India-screens; decide which names need fresh checklists."
echo "=== $(date '+%F %T') quarterly done"
