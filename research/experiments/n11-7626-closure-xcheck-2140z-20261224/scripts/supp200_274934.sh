#!/bin/bash
# supp200_274934.sh -- 200M supplementary third pair (A200/B200) for key
# 274934, the 7626 battery's only INDET key: gate 15M/30M battery INDET,
# third A/B and A30/B30 runlimit:cap at 30,000,001, and the 60M A60/B60
# supplement (this kit) also runlimit:cap at 60,000,001. This 200M pair
# continues the same disclosed addendum escalation lane. Engines sha-pinned
# (same pins as measure_one_7626.sh). 2140z xcheck host.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SUPP="$ROOT/output/supp"
mkdir -p "$SUPP"
NODE="node"
THIRD="$ROOT/scripts/third_impl.js"
LO=1152921504606847008
HI=17196908544
LEGAL=106
CAP=200000000
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "SUPP200_START 274934 $(ts)"
for tag in A200 B200; do
  "$NODE" "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=274934 --cap=$CAP --memo-power=22 \
    | sed "s/^/274934,$CAP,$tag,/" >> "$SUPP/third-274934-200m.txt"
  echo "SUPP200 274934 $tag done $(ts)"
done
echo "SUPP200_END 274934 $(ts)"
