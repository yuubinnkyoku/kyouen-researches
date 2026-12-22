#!/bin/bash
# repair_364744_pp4_1450z.sh -- fresh-cold re-measurement of the single
# missing gate pass pp4 @15M for key 364744. The published
# raw-gate-passes.txt contains its pp1..pp3 blocks complete and
# node-exact (2,075,473) but the pp4 block was truncated to its first
# comment line by the ~13:2xZ 2026-12-21 env reset (slice4 console shows
# GATE 364744 pp4 done 12:55:14Z pre-reset; done marker 12:55:29Z;
# KEY_DONE reached, so pp4 completed pre-reset but its data rows were
# lost). Same engines, same pins, same invocation as measure_12213.sh
# gate_pass. Disclosed in the 1450z closure claim.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
CAP15=15000000
KID=364744
LO=1152925919833227264
HI=16385
LEGAL=86
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
echo "REPAIR364744_START $(ts)"
printf '# repair-1450z: gate pass pp4 for 364744 re-measured fresh-cold (published raws had its pp4 block truncated to 1 comment line by the 2026-12-21 ~13:2xZ env reset; pp1-pp3 rows were complete); see 2026-12-22-1450z-12213-closure\n' >> "$RAW/raw-gate-passes.txt"
printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$KID" "$LO" "$HI" "$LEGAL" > "$ROOT/input/gate-$KID.csv"
"$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$KID.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
  | sed "s/^/$KID,$CAP15,pp4,/" >> "$RAW/raw-gate-passes.txt"
echo "REPAIR364744_GATE $KID pp4 done $(ts)"
echo "REPAIR364744_END $(ts)"
