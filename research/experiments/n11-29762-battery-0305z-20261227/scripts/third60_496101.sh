#!/bin/bash
# Supplementary 60M third pair for 496101 (A60/B60) - disclosed addendum
# escalation per the build_verdict third-INDET-at-30M-escalated-60M-supp path.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
THIRD="$ROOT/scripts/third_impl.js"
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
ts() { date -u +%H:%M:%SZ; }
run60() { # $1=tag
  if grep -q "^496101,60000000,$1,third," "$RAW/third-496101.txt" 2>/dev/null; then echo "SKIP $1"; return 0; fi
  "$NODE" "$THIRD" --lo=1153203048303036418 --hi=0 --stones=5 --legal=100 --row=496101 --cap=60000000 --memo-power=22 \
    | sed "s/^/496101,60000000,$1,/" >> "$RAW/third-496101.txt"
  echo "THIRD60 496101 $1 done $(ts)"
}
echo "THIRD60_START $(ts)"
run60 A60
run60 B60
echo "THIRD60_END $(ts)"
