#!/bin/bash
# third60m_r5796.sh <deadline-epoch> -- preregistered r5796 third-60M battery
# (14165 lane first unresolved third-INDET row; gate 30M WIN(1) @25,477,263
# decisive 4/4 node-exact, third A runlimit:cap @15M @8,068,134 nodes and
# @30M @16,009,827 nodes (wall 204.75s), no dupkey partner for key
# (1297036692682702880, 65538) in the pinned probe-worklist). First
# 60M attempt for this row: third A/B pair at the 60M node cap (the
# semantic limit), node-identical on fields 1-8,10- (wallS excluded).
# 60M runlimit:cap on both sides -> recorded INDET, 100M escalation is a
# separate future battery. Resume-safe: a side whose output already
# carries a "^third," verdict line is SKIPped. Reset-safe: all outputs on
# the knowledge mount. Engine: pinned third_impl.js 08ea958ff59c3234...
# (fleet pin, sha-verified after copy from this battery's own third/ copy,
# taken byte-exact from the r2774 battery's pinned engine copy).
# Invocation follows the r5778 revised lesson and the 248th-kit (r3029)
# precedent: NO nice (nice 19 starves under load) and --wallcap=10800 so
# the wall limit cannot bite under contention; the 60M node cap is
# unchanged. Verdicts NOT consumed; row adoption-pending scratch.
# 11x11 UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_r5796-third60m-battery
WORK=/home/user/kwork/n5796t60m
mkdir -p "$WORK" "$BAT"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
sha256sum "$TJS" | cut -c1-16 | grep -q 08ea958ff59c3234 || { echo "$(date -u +%T) ENGINE_PIN_FAIL" >> "$BAT/output/battery.log"; exit 1; }
DL="$1"
LOG=$BAT/output/battery.log
CAP=60000000

echo "$(date -u +%F' '%T) BATTERY_START pid=$$ deadline=$DL engine=$(sha256sum "$TJS" | cut -c1-16) (prereg: research/log/2026-12-09-n11-r5796-third60m-prereg-0900z.md)" >> "$LOG"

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
    ( cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$CAP --wallcap=10800 \
      > "$out" 2> "$out.err" )
    echo "$(date -u +%T) r${row} $side done: $(head -c 120 "$out")" >> "$LOG"
  done
  return 0
}

run_row 5796 1297036692682702880 65538 87

{
  echo "third-60m summary (r5796)"
  for side in A B; do
    echo "r5796 $side: $(cat "$BAT/output/r5796.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r5796.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/output/r5796.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r5796 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/output/r5796.third.A.${CAP}")"
  else
    echo "r5796 PAIR mismatch-or-incomplete"
  fi
} >> "$LOG"
echo "$(date -u +%F' '%T) BATTERY_END" >> "$LOG"
