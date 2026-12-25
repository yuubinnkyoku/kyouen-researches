#!/bin/bash
# supp200gate_274934.sh -- 200M supplementary gate quad (c1-c4) for key
# 274934, the 7626 battery's only INDET key: gate 15M/30M battery INDET,
# third A/B and A30/B30 runlimit:cap at 30,000,001, the 60M A60/B60
# supplement runlimit:cap at 60,000,001, and the 200M third A200/B200
# supplement resolved LOSS @89,673,482 (this kit, addendum-2). This gate
# 200M quad is the cross-engine counterpart on the gate lane (jsreplay
# exact-replay). Recreated from the 2140z recipe after the ~22:43Z reset
# loss (c1 LOSS @74,315,341 @200M budget wall 466s recorded in the 2140z
# knowledge entry) and re-run from c1 after the 2240z host's ~23:44Z reset
# (the 2240z c1 pass LOSS @74,315,341 node-exact vs the 2140z record,
# wall ~1409s, was lost unpublished with that reset). Engines sha-pinned
# (same pins as measure_one_7626.sh). 2240z host, addendum-4.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SUPP="$ROOT/output/supp"
mkdir -p "$SUPP"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
LO=1152921504606847008
HI=17196908544
LEGAL=106
CAP=200000000
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
echo "SUPP200GATE_START 274934 $(ts)"
printf '274934,res,5,%s,%s,%s,0,0,0,0,0\n' "$LO" "$HI" "$LEGAL" > "$ROOT/input/gate-274934.csv"
for tag in c1 c2 c3 c4; do
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-274934.csv" --exact-replay-budget=$CAP --only=5 --memo=22 \
    | sed "s/^/274934,$CAP,$tag,/" >> "$SUPP/gate-274934-200m.txt"
  echo "SUPP200GATE 274934 $tag done $(ts)"
done
echo "SUPP200GATE_END 274934 $(ts)"
