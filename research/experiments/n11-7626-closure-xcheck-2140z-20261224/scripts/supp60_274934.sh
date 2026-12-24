#!/bin/bash
# supp60_274934.sh -- 60M supplementary third pair (A60/B60) for key 274934,
# the 7626 battery's only INDET@30M key (gate 15M/30M battery, third A/B and
# A30/B30 all runlimit:cap at 30,000,001). Protocol: the 60M A60/B60 pair is
# the disclosed addendum escalation supported by build_verdict_7626.py.
# Engines sha-pinned (same pins as measure_one_7626.sh). 2140z xcheck host.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SUPP="$ROOT/output/supp"
mkdir -p "$SUPP"
NODE="node"
THIRD="$ROOT/scripts/third_impl.js"
LO=1152921504606847008
HI=17196908544
LEGAL=106
CAP=60000000
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "SUPP60_START 274934 $(ts)"
for tag in A60 B60; do
  "$NODE" "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=274934 --cap=$CAP --memo-power=22 \
    | sed "s/^/274934,$CAP,$tag,/" >> "$SUPP/third-274934-60m.txt"
  echo "SUPP60 274934 $tag done $(ts)"
done
echo "SUPP60_END 274934 $(ts)"
