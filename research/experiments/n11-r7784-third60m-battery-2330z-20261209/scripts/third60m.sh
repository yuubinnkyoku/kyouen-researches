#!/bin/bash
# third60m.sh <deadline-epoch> -- third-60M escalation battery for r7784
# r7784 (class-11426 segment row, 187th lane): gate 30M WIN(1) @26,104,484
#   (4/4 node-exact, r7784.done 20:56:10Z) but the pinned third_impl.js
#   exhausted its 30M cap (runlimit:cap, 30,000,001 nodes, A-side
#   20:58:25Z; B skipped per lane protocol, r7784.third.done
#   "0 30000001 30000000 indef").
# This battery re-runs the pinned third_impl.js pair (A/B independent
# runs) at the 60M cap, following the r2182+r7695 battery (prereg
# e02d8502, mount kit 4947f40b, third-party verify 51ebcc4d) and the
# 236th-host r1016 / 234th-host r1564 / 2026-12-09 r5840-series precedents.
# Preregistration: research/log/2026-12-09-n11-r7784-third60m-prereg-2140z.md
# (commit 71cf1999, pushed BEFORE launch). No dupkey partner (worklist
# unique). Resume-safe (per-side .out skipped if it already ends with a
# verdict line); reset-safe (outputs on the knowledge mount; engine
# restored from the battery third/). Verdicts NOT consumed; r7784
# remains adoption-pending scratch. 11x11 empty board UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-r7784-third60m-battery-20261209
WORK=/home/user/kwork/n7784t60m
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
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$CAP \
        > "$out" 2> "$out.err" )
    echo "$(date -u +%T) r${row} $side done: $(head -c 120 "$out")" >> "$LOG"
  done
  return 0
}

run_row 7784 1731774794212376576 0 97

# summary
{
  echo "third-60m summary (r7784)"
  for side in A B; do
    echo "r7784 $side: $(cat "$BAT/output/r7784.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r7784.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/output/r7784.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r7784 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r7784.third.A.${CAP}")"
    echo "r7784 PAIR_VERDICT identical"
  else
    echo "r7784 PAIR_VERDICT mismatch-or-incomplete"
  fi
} >> "$LOG"
echo "$(date -u +%F' '%T) THIRD60M_ALL_COMPLETE" >> "$LOG"
