#!/bin/bash
# third60m_r5931.sh <deadline-epoch> -- third-60M escalation battery for r5931
# (class 14170, 178th lane row 5931): r5931 resolved on the gate at the 30M
# cap (WIN(1) @26,656,768, 4/4 passes node-exact, r5931.done) but the pinned
# third_impl.js exhausted its 30M cap (runlimit:cap, 30,000,001 marker,
# A-side 194.78s; r5931.third.done "0 30000001 30000000 indef"). Same 30M
# signature as r1016 (class 25835) and r5919 before their batteries:
# runlimit:cap with field8 ~15.07M and ttOverwrites ~25.8M; both resolved
# WIN(1) at the 60M cap (r1016 @30,333,867, 236th host kit fa8e3e81; r5919
# @30,483,305, 237th host kit 59b7128c). This battery re-runs the pinned
# third_impl.js pair (A/B independent runs) at the 60M cap, following the
# 180th-host r724/r730, 221st-host r989/r1814/r2026, 236th-host r1016 and
# 237th-host r5919 precedents. Run by a THIRD-PARTY session (neither the
# 14170 lane owner under claim 22706145 nor any prior battery publisher).
# Resume-safe (per-side .out skipped if it already ends with a verdict line);
# reset-safe (outputs on the knowledge mount; engine restored from the
# battery third/). Verdicts NOT consumed; the row remains adoption-pending
# scratch. 11x11 empty board UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-r5931-third60m-battery-20261208
WORK=/home/user/kwork/n5931t60m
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

run_row 5931 1152921504606851104 68719476738 104

# summary
{
  echo "third-60m summary (r5931)"
  for side in A B; do
    echo "r5931 $side: $(cat "$BAT/output/r5931.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r5931.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/output/r5931.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r5931 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r5931.third.A.${CAP}")"
    echo "PAIR_VERDICT identical"
  else
    echo "PAIR_VERDICT mismatch-or-incomplete"
  fi
} >> "$LOG"
echo "$(date -u +%F' '%T) THIRD60M_END" >> "$LOG"
