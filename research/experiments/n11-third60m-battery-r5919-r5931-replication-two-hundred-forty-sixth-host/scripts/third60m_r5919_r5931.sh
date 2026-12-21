#!/bin/bash
# third60m_r5919_r5931.sh <deadline-epoch> -- completion of the acc00d42
# preregistered r5919/r5931 third-60M battery (14170 lane third-INDET rows).
# Resume-safe: a side whose output already carries a "^third," verdict line
# is SKIPped. r5919 A/B and r5931 A were completed by the previous owner
# generation (23:26/23:35/23:44Z); this run completes r5931 B.
# Engine: pinned third_impl.js 08ea958ff59c3234... (fleet pin, sha-verified
# after copy from the 237th kit scripts/ byte-exact copy).
# Verdicts NOT consumed; rows adoption-pending scratch. 11x11 UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_r5919-r5931-third60m-battery
WORK=/home/user/kwork/n5919r5931t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp /home/user/knowledge/kyouen-research/_n11-237th-r5919-third60m-battery/scripts/third_impl.js "$TJS"; }
sha256sum "$TJS" | cut -c1-16 | grep -q 08ea958ff59c3234 || { echo "$(date -u +%T) ENGINE_PIN_FAIL" >> "$BAT/battery.log"; exit 1; }
DL="$1"
LOG=$BAT/battery.log
CAP=60000000

echo "$(date -u +%F' '%T) BATTERY_RESUME pid=$$ deadline=$DL engine=$(sha256sum "$TJS" | cut -c1-16) (claim 04f5c9e1 lineage acc00d42)" >> "$LOG"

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
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$CAP \
        > "$out" 2> "$out.err" )
    echo "$(date -u +%T) r${row} $side done: $(head -c 120 "$out")" >> "$LOG"
  done
  return 0
}

run_row 5919 1152921504606847009 68719476738 97
run_row 5931 1152921504606851104 68719476738 104

{
  echo "third-60m summary (r5919, r5931)"
  for row in 5919 5931; do
    for side in A B; do
      echo "r${row} $side: $(cat "$BAT/r${row}.third.${side}.${CAP}" 2>/dev/null)"
    done
    A=$(cut -d, -f1-8,10- "$BAT/r${row}.third.A.${CAP}" 2>/dev/null)
    B=$(cut -d, -f1-8,10- "$BAT/r${row}.third.B.${CAP}" 2>/dev/null)
    if [ -n "$A" ] && [ "$A" = "$B" ]; then
      echo "r${row} third pair node-identical (fields 1-8,10-): $(cut -d, -f6,7 "$BAT/r${row}.third.A.${CAP}")"
    else
      echo "r${row} PAIR mismatch-or-incomplete"
    fi
  done
} >> "$LOG"
echo "$(date -u +%F' '%T) BATTERY_END" >> "$LOG"
