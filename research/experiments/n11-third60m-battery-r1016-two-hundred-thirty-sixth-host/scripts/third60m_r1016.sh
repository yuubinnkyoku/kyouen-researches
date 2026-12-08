#!/bin/bash
# third60m.sh <deadline-epoch> -- third-60M escalation battery for r1016
# (class-25835, 156th lane row): r1016 resolved on the gate at the 30M cap
# (WIN(1) @25,074,499, 4/4 passes node-exact, r1016.done 17:15:21Z) but the
# pinned third_impl.js exhausted its 30M cap (runlimit:cap, 30,000,001 nodes,
# A-side 17:43:16Z; B skipped per lane protocol on deterministic runlimit,
# r1016.third.done "0 30000001 30000000 indef" 17:43:23Z).
# This battery re-runs the pinned third_impl.js pair (A/B independent runs)
# at the 60M cap, following the 180th-host r724/r730 and 221st-host
# r989/r1814/r2026 precedents (r989: gate WIN @26,328,003 -> third-60M
# WIN @31,602,512).
# Resume-safe (per-side .out skipped if it already ends with a verdict line);
# reset-safe (outputs on the knowledge mount; engine restored from the
# battery third/). Verdicts NOT consumed; the row remains adoption-pending
# scratch. 11x11 empty board UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-236th-r1016-third60m-battery
WORK=/home/user/kwork/n1016t60m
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

run_row 1016 1152921504607928320 33556480 96

# summary
{
  echo "third-60m summary (r1016)"
  for side in A B; do
    echo "r1016 $side: $(cat "$BAT/output/r1016.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r1016.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/output/r1016.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r1016 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r1016.third.A.${CAP}")"
    echo "PAIR_VERDICT identical"
  else
    echo "PAIR_VERDICT mismatch-or-incomplete"
  fi
} >> "$LOG"
echo "$(date -u +%F' '%T) THIRD60M_END" >> "$LOG"
