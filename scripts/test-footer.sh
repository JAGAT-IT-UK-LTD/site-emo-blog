#!/usr/bin/env bash
# Footer rule test (12 Dec 2026): footer shows only "<TRADING>"; number, office, ICO only on Terms, Privacy, Contact.
# Usage: BASE=https://site bash scripts/test-footer.sh
set -u -o pipefail
BASE="${BASE:-http://127.0.0.1:3000}"
UA="jagat-manager-health-bot/1.0"
NUM="17474995"; ADDR="164 High Street"; ICO="ZC257468"; TRADING="EarningMoneyOnline is a trading name of JAGAT IT UK LTD"
PATHS="${PATHS:-/ /terms/ /privacy/ /contact.html}"
ok=0; bad=0
pass() { ok=$((ok+1)); echo "PASS $1"; }
fail() { bad=$((bad+1)); echo "FAIL $1"; }
# Visible HTML only: JSON-LD and framework scripts are dropped before the checks.
page() { curl -fsSL --max-time 60 -A "$UA" "$BASE$1" | tr -d '\n' | sed -E 's#<script[^>]*>[^<]*</script>##g'; }
footer() { printf '%s' "$1" | grep -o '<footer.*</footer>'; }
for path in $PATHS; do
  html=$(page "$path") || { fail "$path did not load"; continue; }
  f=$(footer "$html")
  [ -n "$f" ] || { fail "$path has no footer"; continue; }
  printf '%s' "$f" | sed -E 's/<[^>]+>//g' | grep -qF "$TRADING" && pass "$path footer has the trading name line" || fail "$path footer lacks the trading name line"
  printf '%s' "$f" | grep -qF 'href="/contact' && pass "$path footer links to /contact" || fail "$path footer has no /contact link"
  for x in "$NUM" "$ADDR" "$ICO"; do
    printf '%s' "$f" | grep -qF "$x" && fail "$path footer shows $x" || pass "$path footer has no $x"
  done
  body="${html%%<footer*}"
  if [ "$path" = "/" ]; then
    printf '%s' "$body" | grep -qF "$NUM" && fail "/ body shows $NUM" || pass "/ body has no $NUM"
  else
    for x in "$NUM" "$ADDR"; do
      printf '%s' "$body" | grep -qF "$x" && pass "$path page shows $x" || fail "$path page lacks $x"
    done
  fi
done
echo "$ok passed, $bad failed"
[ "$bad" = 0 ]
