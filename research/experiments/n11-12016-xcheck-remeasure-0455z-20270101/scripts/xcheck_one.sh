#!/bin/bash
# xcheck_one.sh KID LO HI LEGAL_EXP -- third-party remeasure xcheck of one
# published 12016 key: legal probe (cap=1), gate x1-x4 @15M fresh-cold,
# third X/Y @15M. Rows append to output/xcheck-gate.txt / xcheck-third.txt
# with the xcheck row prefix. Independent process tree, pinned engines.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/output"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
CAP15=15000000
kid="$1"; lo="$2"; hi="$3"; legal_exp="$4"
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "XCHECK_START $kid $(ts)"
"$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --row=$kid --cap=1 --memo-power=22 > "$OUT/legal-$kid.txt"
legal=$(sed -n 's/^third,[^,]*,[^,]*,[^,]*,\([^,]*\),.*/\1/p' "$OUT/legal-$kid.txt")
echo "LEGAL $kid derived=$legal expected=$legal_exp $(ts)"
if [ "$legal" != "$legal_exp" ]; then echo "LEGAL_MISMATCH $kid" | tee -a "$OUT/xcheck-mismatch.log"; fi
printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
for pp in x1 x2 x3 x4; do
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
    | sed "s/^/$kid,$CAP15,$pp,/" >> "$OUT/xcheck-gate.txt"
  echo "GATE $kid $pp done $(ts)"
done
for tg in X Y; do
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP15 --memo-power=22 \
    | sed "s/^/$kid,$CAP15,$tg,/" >> "$OUT/xcheck-third.txt"
  echo "THIRD $kid $tg done $(ts)"
done
echo "XCHECK_END $kid $(ts)"
