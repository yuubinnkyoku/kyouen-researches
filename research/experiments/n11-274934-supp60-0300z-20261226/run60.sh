#!/bin/bash
set -u
ROOT="/home/user/work/kit7626"
THIRD="$ROOT/third_impl.js"
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
LO=1152921504606847008
HI=17196908544
node "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=106 --row=274934 --cap=60000000 --memo-power=22 \
  | sed "s/^/274934,60000000,A60,/" > third-A60.raw 2> A60.err &
PID1=$!
node "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=106 --row=274934 --cap=60000000 --memo-power=22 \
  | sed "s/^/274934,60000000,B60,/" > third-B60.raw 2> B60.err &
PID2=$!
wait $PID1 $PID2
echo "SUPP60_DONE $(date -u +%H:%M:%SZ)"
