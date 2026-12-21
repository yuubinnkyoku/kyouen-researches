#!/bin/bash
# run_third60m.sh <deadline-epoch> -- third-60M escalation battery for r1538
# (class 14743), r1560 (class 14743) and r1827 (class 11641), following
# the 221st-host r989/r1814/r2026 precedent. All three rows resolved
# decisively on the gate at the 30M cap (r1538 WIN, r1560 LOSS, r1827 WIN)
# but the pinned third_impl.js exhausted its 30M cap (runlimit:cap,
# 30,000,001 nodes, A-side; the lane protocol skips the B side on a
# deterministic runlimit) -- third-side budget insufficiency, not a verdict
# conflict. This battery re-runs the pinned third_impl.js pair (A/B
# independent runs) at the 60M cap.
# Resume-safe: a side .out whose last line is a well-formed third, verdict
# line is skipped. Reset-safe: outputs on the knowledge mount; engine
# restored from third/. Verdicts are NOT consumed; rows remain
# adoption-pending scratch.
BAT=/home/user/knowledge/kyouen-research/_n11-r1538-r1560-r1827-third60m-battery
OUT=$BAT/output
TJS=$BAT/third/third_impl.js
DL="$1"
LOG=$OUT/third60m.log
mkdir -p "$OUT"
echo "$(date -u +%F' '%T) THIRD60M_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"
# Row facts (verified from primary sources at staging: worklist awk derivation
# = lane facts file = lane log START line = lane raw transcripts):
#   r1538 lo=1152922054371049472 hi=33554434 legal=93 (gate 93,0,30000000,1,26350731)
#   r1560 lo=1152939096801280000 hi=33554434 legal=98 (gate 98,0,30000000,2,26474150)
#   r1827 lo=1152921504606912512 hi=134221828 legal=95 (gate 95,0,30000000,1,27491322)
run_row () {
  row=$1; LO=$2; HI=$3; LEGAL=$4; CAP=60000000
  for side in A B; do
    F=$OUT/${row}.third.$side.$CAP
    if [ -s "$F" ] && tail -1 "$F" | grep -aq '^third,' && [ "$(tail -1 "$F" | cut -d, -f6)" != "" ]; then
      echo "$(date -u +%T) $row $side SKIP (done)" >> "$LOG"
    else
      (cd "$BAT" && node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=$row --cap=$CAP 2> "$F.err" > "$F")
      echo "$(date -u +%T) $row $side result=$(cut -d, -f6 "$F" 2>/dev/null) nodes=$(cut -d, -f7 "$F" 2>/dev/null) cap=$CAP" >> "$LOG"
    fi
    [ "$DL" != "" ] && [ "$(date +%s)" -gt "$DL" ] && { echo "$(date -u +%T) THIRD60M_DEADLINE_STOP" >> "$LOG"; exit 0; }
  done
  A=$(cut -d, -f1-8,10- "$OUT/${row}.third.A.$CAP" 2>/dev/null)
  Bv=$(cut -d, -f1-8,10- "$OUT/${row}.third.B.$CAP" 2>/dev/null)
  if [ "$A" = "$Bv" ] && [ -n "$A" ]; then
    echo "$(date -u +%T) $row PAIR_IDENTICAL result=$(cut -d, -f6 "$OUT/${row}.third.A.$CAP") nodes=$(cut -d, -f7 "$OUT/${row}.third.A.$CAP")" >> "$LOG"
  else
    echo "$(date -u +%T) $row PAIR_MISMATCH_OR_EMPTY" >> "$LOG"
  fi
}
run_row r1538 1152922054371049472 33554434 93
run_row r1560 1152939096801280000 33554434 98
run_row r1827 1152921504606912512 134221828 95
echo "$(date -u +%T) THIRD60M_ALL_COMPLETE" >> "$LOG"
