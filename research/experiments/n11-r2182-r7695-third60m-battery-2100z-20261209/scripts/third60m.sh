#!/bin/bash
# third60m.sh <deadline-epoch> -- third-60M escalation battery for r2182 + r7695
# r2182 (class-1016, 172nd lane row): gate 30M LOSS(2) @26,230,967 (4/4
#   node-exact, r2182.done 17:03:22Z; 1810z pin b1818757) but the pinned
#   third_impl.js exhausted its 30M cap (runlimit:cap, 30,000,001 nodes,
#   A-side 17:06:08Z; B skipped per lane protocol, r2182.third.done
#   "0 30000001 30000000 indef").
# r7695 (class-9001, 186th lane row): gate 30M WIN(1) @25,869,677 (4/4
#   node-exact, r7695.done 19:10:00Z; 2030z third-party verify 8ea185a6)
#   but the pinned third_impl.js exhausted its 30M cap (A-side 19:21:03Z,
#   r7695.third.done "0 30000001 30000000 indef").
# This battery re-runs the pinned third_impl.js pair (A/B independent
# runs) at the 60M cap, following the 236th-host r1016 and the
# 2026-12-09 r5840/r5849/r5853/r5964/r5965/r5966 precedents.
# Preregistration: research/log/2026-12-09-n11-r2182-r7695-third60m-prereg-2035z.md
# (commit e02d8502, pushed BEFORE launch). No dupkey partner for either
# row (worklist unique). Resume-safe (per-side .out skipped if it already
# ends with a verdict line); reset-safe (outputs on the knowledge mount;
# engine restored from the battery third/). Verdicts NOT consumed; both
# rows remain adoption-pending scratch. 11x11 empty board UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-r2182-r7695-third60m-battery-20261209
WORK=/home/user/kwork/n2182r7695t60m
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

run_row 2182 1315086275564273664 8 95
run_row 7695 1153203254461464576 544 108

# summary
{
  echo "third-60m summary (r2182, r7695)"
  for row in 2182 7695; do
    for side in A B; do
      echo "r${row} $side: $(cat "$BAT/output/r${row}.third.${side}.${CAP}" 2>/dev/null)"
    done
    A=$(cut -d, -f1-8,10- "$BAT/output/r${row}.third.A.${CAP}" 2>/dev/null)
    B=$(cut -d, -f1-8,10- "$BAT/output/r${row}.third.B.${CAP}" 2>/dev/null)
    if [ -n "$A" ] && [ "$A" = "$B" ]; then
      echo "r${row} third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r${row}.third.A.${CAP}")"
      echo "r${row} PAIR_VERDICT identical"
    else
      echo "r${row} PAIR_VERDICT mismatch-or-incomplete"
    fi
  done
} >> "$LOG"
echo "$(date -u +%F' '%T) THIRD60M_ALL_COMPLETE" >> "$LOG"
