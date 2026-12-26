#!/bin/bash
set -u
ROOT="/home/user/work/supp200"
THIRD="$ROOT/third_impl.js"
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
LO=1152921504606847008
HI=17196908544
node "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=106 --row=274934 --cap=200000000 --memo-power=22 \
  | sed "s/^/274934,200000000,A200,/" > third-A200.raw 2> A200.err &
PID1=$!
node "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=106 --row=274934 --cap=200000000 --memo-power=22 \
  | sed "s/^/274934,200000000,B200,/" > third-B200.raw 2> B200.err &
PID2=$!
wait $PID1 $PID2
echo "SUPP200_DONE $(date -u +%H:%M:%SZ)"
