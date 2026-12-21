#!/bin/bash
# third60m_r5849.sh <deadline-epoch> -- third-60M escalation battery for r5849
# ONLY (class 14165, 176th lane row; key 1152921504606847008:33619970,
# legal 99). r5849 resolved on the gate at the 30M cap: LOSS(2)
# @24,957,756, 4/4 passes node-exact (r5849.done "2 24957756 30000000",
# decided 13:15:10Z), but the pinned third_impl.js exhausted its 30M cap
# (runlimit:cap, 30,000,001 marker:
#   r5849 third A @30M: field8=15,082,506, wall 91.91s, ttOverwrites=25,805,687
# r5849.third.done "0 30000001 30000000 indef"; no B runs, A never decisive).
# Same 30M signature as r1016/r5919/r5931/r5952/r5796/r1399/r1449/r5964/r5966
# before their batteries; all resolved at the 60M cap. This battery re-runs
# the pinned third_impl.js pair (A/B independent runs) at the 60M cap,
# following the 224nd/r5931/r5952/r1449/r5964/r5966 precedents. NO nice: this
# sandbox is cgroup-capped at 1 CPU core (cpu.max 100000/100000); nice -n 19
# starves a battery to ~1.6% CPU against normal-priority lane gates
# (measured 2026-12-09, see erratum b5f22cac). Staged by the ~13:45Z
# 2026-12-09 session (the same session that closed the 14165 lane and
# confirmed the r5850/r5851/r5853 dup closures). Resume-safe (per-side .out
# skipped if it already ends with a verdict line); reset-safe (outputs on
# the knowledge mount; engine restored from the battery third/). Verdicts
# NOT consumed; the row remains adoption-pending scratch. 11x11 empty board
# UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-r5849-third60m-battery-20261209
WORK=/home/user/kwork/n5849t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/third60m.log
CAP=60000000

echo "$(date -u +%F' '%T) THIRD60M_R5849_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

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

run_row 5849 1152921504606847008 33619970 99

# summary
{
  echo "third-60m summary (r5849)"
  for side in A B; do
    echo "r5849 $side: $(cat "$BAT/output/r5849.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r5849.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/output/r5849.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r5849 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r5849.third.A.${CAP}")"
  else
    echo "r5849 third pair PENDING or MISMATCH"
  fi
} >> "$LOG"
echo "$(date -u +%T) THIRD60M_R5849_ALL_COMPLETE" >> "$LOG"
