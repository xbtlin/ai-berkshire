#!/bin/bash
# Weekly India price check (launchd: com.algogains.aib.india-weekly, Saturdays 09:00).
# 0. refresh NSE's bonus/split list (last 90 days + announced ex-dates) so step 1 adjusts new actions
# 1. append the week's NSE bhavcopy days to btag's price store (re-adjusts the whole panel)
# 2. price watch: checklisted names at or within 10% of their entry price -> local/alerts/
# 3. rebuild the Nifty 50 / Smallcap 100 / Nifty 500 index reports, their PDFs, and the internal site (local/site_aib)
# Nothing is pushed or uploaded. A macOS notification reports the outcome.
set -uo pipefail
export PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin   # launchd starts with a bare PATH (pandoc lives in homebrew)
PY=/Library/Frameworks/Python.framework/Versions/3.13/bin/python3
AIB=/Users/kkg/Desktop/Companies/Algogains/ai-berkshire
BTAG=/Users/kkg/Desktop/Companies/Algogains/btag_app
notify() { /usr/bin/osascript -e "display notification \"$2\" with title \"AIB India: $1\"" >/dev/null 2>&1 || true; }
fail() { echo "FAILED: $1"; notify "weekly job failed" "$1 (see local/logs)"; exit 1; }

echo "=== $(date '+%F %T') weekly start"
cd "$BTAG" || fail "btag repo missing"
"$PY" -m btag.data.nse_bhavcopy actions --days 90 || fail "NSE corporate-actions refresh"
"$PY" -m btag.data.nse_bhavcopy update || fail "NSE price update"
cd "$AIB" || fail "repo missing"
WATCH=$("$PY" tools/india_watch.py) || fail "price watch"
echo "$WATCH"
for i in nifty50 niftysmallcap100; do "$PY" tools/india_index_report.py --index "$i" || fail "index report $i"; done
"$PY" tools/india_index_report.py --index nifty500 --checked-only --notes local/stage2_notes.md || fail "nifty500 report"
"$PY" tools/report_pdf.py reports/India-screens/*-consolidated-"$(date +%Y%m%d)".md \
    reports/India-screens/nifty500-checklists-"$(date +%Y%m%d)".md || fail "index report PDFs"
"$PY" tools/india_site.py || fail "site build"
notify "weekly price check" "$WATCH"
echo "=== $(date '+%F %T') weekly done"
