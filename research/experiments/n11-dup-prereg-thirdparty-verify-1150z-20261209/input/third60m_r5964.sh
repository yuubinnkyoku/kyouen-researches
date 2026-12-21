#!/bin/bash
# third60m_r5964.sh <deadline-epoch> -- third-60M escalation battery for r5964
# (class 14170, 178th lane; dupkey partner r5853 in class 14165, 176th lane).
# r5964 resolved on the gate at the 30M cap: LOSS(2) @ 28,217,209, 4/4 passes
# node-exact (r5964.done "2 28217209 30000000", decided 11:09:08Z), but the
# pinned third_impl.js exhausted its 30M cap (runlimit:cap, 30,000,001 marker:
#   r5964 third A @15M: field8=7,536,422, wall 125.60s, ttOverwrites=10,805,688
#   r5964 third A @30M: field8=14,942,236, wall 210.99s, ttOverwrites=25,805,688
# r5964.third.done "0 30000001 30000000 indef"; no B runs, A never decisive).
# Same 30M signature as r1016/r5919/r5931/r5952 (and r5796) before their
# batteries; those all resolved at the 60M cap. This battery re-runs the pinned
# third_impl.js pair (A/B independent runs) at the 60M cap, following the
# 236th/237th and r5931/r5952 (89859915/616fb772) precedents. The key
# 1152921504606847008:68719542274 (legal 104) is unique to r5853+r5964 in the
# pinned worklist, so a decisive pair here closes the third side for BOTH rows
# (r5853's in-lane 15M/30M thirds stay runlimit by the reverse prereg
# 41902921 prediction; its gate reproduction check is independent of this
# battery). Staged by the ~11:18Z 2026-12-09 session. Resume-safe (per-side
# .out skipped if it already ends with a verdict line); reset-safe (outputs on
# the knowledge mount; engine restored from the battery third/). Verdicts NOT
# consumed; rows remain adoption-pending scratch. 11x11 empty board UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-r5964-third60m-battery-20261209
WORK=/home/user/kwork/n5964t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/third60m.log
CAP=60000000

echo "$(date -u +%F' '%T) THIRD60M_R5964_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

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

run_row 5964 1152921504606847008 68719542274 104

# summary
{
  echo "third-60m summary (r5964)"
  for side in A B; do
    echo "r5964 $side: $(cat "$BAT/output/r5964.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r5964.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/output/r5964.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r5964 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r5964.third.A.${CAP}")"
  else
    echo "r5964 third pair PENDING or MISMATCH"
  fi
} >> "$LOG"
echo "$(date -u +%T) THIRD60M_R5964_ALL_COMPLETE" >> "$LOG"
