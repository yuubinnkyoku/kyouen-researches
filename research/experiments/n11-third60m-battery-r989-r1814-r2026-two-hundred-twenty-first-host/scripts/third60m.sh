#!/bin/bash
# third60m.sh <deadline-epoch> -- third-60M escalation battery for r989 (class-25835),
# r1814 (class-11641) and r2026 (class-22637): all three rows resolved on the
# gate at the 30M cap (r989 WIN(1) @26,328,003; r1814 WIN(1) @27,612,566;
# r2026 WIN(1) @29,074,428) but the pinned third_impl.js exhausted its
# 30M cap (runlimit:cap, 30,000,001 nodes, A-side; B skipped per lane
# protocol on deterministic runlimit).
# This battery re-runs the pinned third_impl.js pair (A/B independent
# runs) at the 60M cap, following the 180th-host r724/r730 precedent.
# Resume-safe (per-side .out skipped if it already ends with a verdict
# line); reset-safe (outputs on the knowledge mount; engine restored
# from the battery third/). Verdicts NOT consumed; rows remain
# adoption-pending scratch.
BAT=/home/user/knowledge/kyouen-research/_n11-221st-r989-r2026-third60m-battery
WORK=/home/user/kwork/n989r2026t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/third60m.log
CAP=60000000

echo "$(date -u +%F' '%T) THIRD60M_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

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

run_row 989  1152921504606982208 8  91
run_row 1814 1152921504606912512 12292 99
run_row 2026 1152921504875548672 16 90

# summary
{
  echo "third-60m summary (r989, r1814, r2026)"
  for row in 989 1814 2026; do
    for side in A B; do
      f="$BAT/output/r${row}.third.${side}.${CAP}"
      if [ -s "$f" ]; then head -1 "$f"; else echo "r${row} ${side} MISSING"; fi
    done
  done
} > "$BAT/output/third-60m-summary.txt"
echo "$(date -u +%F' '%T) THIRD60M_DONE" >> "$LOG"
