#!/bin/bash
# third60m_r5853.sh <deadline-epoch> -- third-60M escalation battery for r5853
# ONLY (class 14165, 176th lane row; key 1152921504606847008:68719542274,
# legal 104; the r5964==r5853 DUP key, input CSV byte-identical to r5964's).
# r5853 resolved on the gate at the 30M cap: LOSS(2) @28,217,209, 4/4 passes
# node-exact (r5853.done "2 28217209 30000000", decided 13:33:15Z; byte-exact
# reproduction of r5964's gate, confirmed CHECK_R5853_OK=6/BAD=0 and
# VERIFY_DUPCLOSURE5_OK=33/BAD=0), but the pinned third_impl.js exhausted its
# 30M cap (runlimit:cap, 30,000,001 marker:
#   r5853 third A @15M: field8=7,536,422, wall 45.03s, ttOverwrites=10,805,688
#   r5853 third A @30M: field8=14,942,236, wall 90.01s, ttOverwrites=25,805,688
# r5853.third.done "0 30000001 30000000 indef"; no B runs, A never decisive).
# All in-lane third values byte-match the 14170 r5964 primary (dup key). The
# r5964 third-60M battery (5228ca2f) already measured this key decisively at
# 60M: LOSS(2) @33,381,208 A/B node-identical. This battery re-measures the
# same key under the r5853 row label: expected LOSS(2) @33,381,208 @60M
# A/B node-identical (fields 1,3-8,10- equal to r5964's battery raws; row
# label field 2 and wall field 9 excluded), giving DIRECT (non-dup-transfer)
# two-impl closure for r5853. Same 30M signature as r1016/r5919/r5931/
# r5952/r5796/r1399/r1449/r5964/r5966 before their batteries; all resolved
# at the 60M cap. NO nice: this sandbox is cgroup-capped at 1 CPU core
# (cpu.max 100000/100000); nice -n 19 starves a battery to ~1.6% CPU
# (measured 2026-12-09, see erratum b5f22cac). Staged by the ~13:50Z
# 2026-12-09 session (the same session that staged the r5849 battery).
# Resume-safe (per-side .out skipped if it already ends with a verdict line);
# reset-safe (outputs on the knowledge mount; engine restored from the
# battery third/). Verdicts NOT consumed; the row remains adoption-pending
# scratch. 11x11 empty board UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-r5853-third60m-battery-20261209
WORK=/home/user/kwork/n5853t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/third60m.log
CAP=60000000

echo "$(date -u +%F' '%T) THIRD60M_R5853_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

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

run_row 5853 1152921504606847008 68719542274 104

# summary
{
  echo "third-60m summary (r5853)"
  for side in A B; do
    echo "r5853 $side: $(cat "$BAT/output/r5853.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r5853.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/output/r5853.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r5853 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r5853.third.A.${CAP}")"
  else
    echo "r5853 third pair PENDING or MISMATCH"
  fi
} >> "$LOG"
echo "$(date -u +%T) THIRD60M_R5853_ALL_COMPLETE" >> "$LOG"
