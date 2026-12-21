#!/bin/bash
# third60m_6203.sh <deadline-epoch> -- third-60M escalation battery for r2263,
# r2267, r2268 (class 6203): all three rows resolved on the gate at the 30M cap
# (r2263 LOSS(2) @26,185,778; r2267 WIN(1) @27,507,768; r2268 WIN(1) @25,817,476)
# but the pinned third_impl.js exhausted its 30M cap (indef). These are the only
# OPEN third-indef rows per the 0900z Dec-13 session reconciliation (prereg:
# research/log/2026-12-13-n11-6203-third60m-battery-prereg-0950z.md, 93d9767e).
# This battery re-runs the pinned third_impl.js pair (A/B independent runs) at
# the 60M cap, following the 180th-host r724/r730 and 221st-host precedents.
# Resume-safe (per-side .out skipped if it already ends with a verdict line);
# reset-safe (outputs on the knowledge mount; engine restored from battery third/).
# Verdicts NOT consumed; rows remain adoption-pending scratch.
BAT=/home/user/knowledge/kyouen-research/_n11-6203-r2263-r2267-r2268-third60m-battery
WORK=/home/user/kwork/n6203t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/third60m.log
CAP=60000000

echo "$(date -u +%F' '%T) THIRD60M_6203_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

# k18cal third-prefix chain check (before any row)
if [ ! -s "$BAT/output/k18cal.third.ok" ]; then
  t1=$(cd "$WORK" && node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 2>/dev/null)
  echo "$t1" > "$BAT/output/k18cal.third.txt"
  texp="third,k18cal,5,88,88,2,3206199,1825665"
  if [ "${t1:0:38}" = "$texp" ]; then
    echo ok > "$BAT/output/k18cal.third.ok"
    echo "$(date -u +%T) k18cal third-prefix OK" >> "$LOG"
  else
    echo "$(date -u +%T) k18cal third-prefix MISMATCH [$t1] -- ABORT" >> "$LOG"
    echo "$(date -u +%F' '%T) THIRD60M_6203_ABORT k18cal" >> "$LOG"
    exit 1
  fi
fi

run_row () {
  local row=$1 lo=$2 hi=$3 legal=$4
  for side in A B; do
    local out="$BAT/output/r${row}.third.${side}.${CAP}"
    if [ -s "$out" ] && grep -aq "^third," "$out"; then
      echo "$(date -u +%T) r${row} $side SKIP (done)" >> "$LOG"
      continue
    fi
    if [ "$(date +%s)" -ge "$DL" ]; then
      echo "$(date -u +%T) r${row} $side DEADLINE-STOP" >> "$LOG"
      return 1
    fi
    ( cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$CAP \
        > "$out" 2> "$out.err" )
    echo "$(date -u +%T) r${row} $side done: $(head -c 120 "$out")" >> "$LOG"
  done
  return 0
}

run_row 2263 1152923737989844992 128 97
run_row 2267 1152923737989840900 128 94
run_row 2268 1152923738023395328 128 93

# summary
{
  echo "third-60m summary (r2263, r2267, r2268; class 6203)"
  for row in 2263 2267 2268; do
    for side in A B; do
      f="$BAT/output/r${row}.third.${side}.${CAP}"
      if [ -s "$f" ]; then head -1 "$f"; else echo "r${row} ${side} MISSING"; fi
    done
  done
} > "$BAT/output/third-60m-summary.txt"
echo "$(date -u +%F' '%T) THIRD60M_6203_DONE" >> "$LOG"
