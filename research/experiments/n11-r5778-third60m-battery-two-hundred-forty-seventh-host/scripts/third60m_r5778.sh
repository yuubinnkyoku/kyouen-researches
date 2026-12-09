#!/bin/bash
# third60m_r5778.sh <deadline-epoch> -- the e34920cf preregistered r5778
# third-60M battery (14161 lane first third-INDET row; gate 30M WIN(1)
# @29,379,147 decisive, third A runlimit 15M+30M, no dupkey partner).
# Resume-safe: a side whose output already carries a "^third," verdict line
# is SKIPped. Engine: pinned third_impl.js 08ea958ff59c3234... (fleet pin,
# sha-verified after copy from the 246th-kit scripts/ byte-exact copy).
# REVISED 01:30Z after attempt-1 starvation: the 246th-kit-style
# `nice -n 19` starved this process to ~2.2K nodes/s on the 2-core host
# under the 4 un-niced lane drivers (attempt-1 A side: runlimit:wall at
# 2706.98s with only 6,029,312 nodes, preserved as *.attempt1). The lane
# protocol itself runs third pairs UN-niced, so this battery now matches
# the lane invocation (no nice) and extends the engine's default 2700s
# wallcap to 10800s (--wallcap=10800) so the wall limit cannot bite under
# contention; the 60M node cap (the semantic limit) is unchanged.
# Verdicts NOT consumed; row adoption-pending scratch. 11x11 UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_r5778-third60m-battery
WORK=/home/user/kwork/n5778t60m
mkdir -p "$WORK" "$BAT"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp /home/user/knowledge/kyouen-research/_n11-246th-r5919-r5931-battery-replication/scripts/third_impl.js "$TJS"; }
sha256sum "$TJS" | cut -c1-16 | grep -q 08ea958ff59c3234 || { echo "$(date -u +%T) ENGINE_PIN_FAIL" >> "$BAT/battery.log"; exit 1; }
DL="$1"
LOG=$BAT/battery.log
CAP=60000000

echo "$(date -u +%F' '%T) BATTERY_START pid=$$ deadline=$DL engine=$(sha256sum "$TJS" | cut -c1-16) (prereg e34920cf)" >> "$LOG"

run_row () {
  local row=$1 lo=$2 hi=$3 legal=$4
  for side in A B; do
    local out="$BAT/r${row}.third.${side}.${CAP}"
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

run_row 5778 1153062242095202336 66 105

{
  echo "third-60m summary (r5778)"
  for side in A B; do
    echo "r5778 $side: $(cat "$BAT/r5778.third.${side}.${CAP}" 2>/dev/null)"
  done
  A=$(cut -d, -f1-8,10- "$BAT/r5778.third.A.${CAP}" 2>/dev/null)
  B=$(cut -d, -f1-8,10- "$BAT/r5778.third.B.${CAP}" 2>/dev/null)
  if [ -n "$A" ] && [ "$A" = "$B" ]; then
    echo "r5778 third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/r5778.third.A.${CAP}")"
  else
    echo "r5778 PAIR mismatch-or-incomplete"
  fi
} >> "$LOG"
echo "$(date -u +%F' '%T) BATTERY_END" >> "$LOG"
