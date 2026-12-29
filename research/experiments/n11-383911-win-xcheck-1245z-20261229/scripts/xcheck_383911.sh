#!/bin/bash
# Third-party cold re-measurement of WIN(1) candidate 383911 (1230z lane).
# Same pinned engines as the 10897 kit (sha256-verified); sequential.
set -u
ROOT="/home/user/work/12124-kit"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
LO=1152930309289869312
HI=536870912
LEGAL=88
CAP15=15000000
OUT=/home/user/work/xcheck-383911
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "XCHECK_START $(ts)"
# legal probe
"$NODE" "$THIRD" --lo=$LO --hi=$HI --stones=5 --row=383911 --cap=1 --memo-power=22 > "$OUT/legal-383911.txt"
echo "LEGAL $(ts)"
# gate pp1-pp4
for pp in pp1 pp2 pp3 pp4; do
  printf '383911,res,5,%s,%s,%s,0,0,0,0,0\n' "$LO" "$HI" "$LEGAL" > "$OUT/gate-383911.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$OUT/gate-383911.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
    | sed "s/^/383911,$CAP15,$pp,/" >> "$OUT/gate-383911.txt"
  echo "GATE $pp $(ts)"
done
# third A/B
for t in A B; do
  "$NODE" "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=383911 --cap=$CAP15 --memo-power=22 \
    | sed "s/^/383911,$CAP15,$t,/" >> "$OUT/third-383911.txt"
  echo "THIRD $t $(ts)"
done
echo "XCHECK_END $(ts)"
