#!/bin/bash
# remeasure_1230z.sh -- independent cold re-measurement of the 1155z indefesc
# escalated thirds (xcheck layer for kit n11-185th-indefesc-third-1155z-20261216).
# Engine: pinned third_impl.js (sha256 08ea958f...), kit copy, re-verified below.
# Verdicts are NOT consumed; rows remain adoption-pending scratch.
# The 11x11 empty board remains UNKNOWN.
set -u
W=/home/user/x1230z/remeasure
TJS=$W/third_impl.js
OUT=$W/out
LOG=$W/remeasure.log
mkdir -p "$OUT"
tpin=08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
h=$(sha256sum "$TJS" | cut -d' ' -f1)
if [ "$h" != "$tpin" ]; then echo "THIRD_PIN_FAIL $h" >> "$LOG"; exit 1; fi
echo "$(date -u +%F' '%T) REMEASURE1230Z_START pid=$$ third=$(echo $h | cut -c1-16) kit=1155z-xcheck" >> "$LOG"

run1 () { # name lo hi legal row cap
  local name=$1 lo=$2 hi=$3 legal=$4 row=$5 cap=$6
  [ -s "$OUT/$name" ] && { echo "$(date -u +%T) SKIP $name (exists)" >> "$LOG"; return 0; }
  echo "$(date -u +%T) RUN_START $name" >> "$LOG"
  (cd "$W" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "$OUT/$name")
  echo "$(date -u +%T) RUN_DONE $name -> $(cat "$OUT/$name")" >> "$LOG"
}

# k18cal third calibration (pin prefix)
run1 k18cal.third.txt 1152921504606848033 268435456 88 k18cal 15000000
# phase 1 rows at 40M (A,B)
run1 r3294.third.A.40000000 1154328879490400290 0 100 3294 40000000
run1 r3294.third.B.40000000 1154328879490400290 0 100 3294 40000000
run1 r3333.third.A.40000000 1189231776602522624 64 87 3333 40000000
run1 r3333.third.B.40000000 1189231776602522624 64 87 3333 40000000
# r3310 ladder: 40M INDET signature, then 60M A,B
run1 r3310.third.A.40000000 1154346471676444704 0 91 3310 40000000
run1 r3310.third.A.60000000 1154346471676444704 0 91 3310 60000000
run1 r3310.third.B.60000000 1154346471676444704 0 91 3310 60000000
# r3326 at 40M (A,B)
run1 r3326.third.A.40000000 1189236174649032704 64 99 3326 40000000
run1 r3326.third.B.40000000 1189236174649032704 64 99 3326 40000000
echo "$(date -u +%F' '%T) REMEASURE1230Z_DONE" >> "$LOG"
