#!/bin/bash
# repair_gate_1450z.sh -- fresh-cold re-measurement of the 4 gate passes @15M
# for the 3 keys whose gate rows are missing from the published
# raw-gate-passes.txt (343083, 414237, 414246; done markers 12:59:54Z /
# 13:05:41Z / 13:03:42Z 2026-12-21; third rows ARE published). Same engines,
# same pins, same invocation as measure_12213.sh gate_pass. Disclosed in the
# 1450z closure claim.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
CAP15=15000000
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
echo "REPAIR_START $(ts)"
printf '# repair-1450z: gate rows for 343083/414237/414246 re-measured fresh-cold (published raws lacked them; third rows were published); see 2026-12-22-1450z-12213-closure\n' >> "$RAW/raw-gate-passes.txt"
while read -r kid lo hi legal; do
  [ -z "${kid:-}" ] && continue
  for pp in pp1 pp2 pp3 pp4; do
    printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | sed "s/^/$kid,$CAP15,$pp,/" >> "$RAW/raw-gate-passes.txt"
    echo "REPAIR_GATE $kid $pp done $(ts)"
  done
done <<'KEYS'
343083 1152930317879738368 16385 106
414246 1152939113972760576 16385 105
414237 1152956706158804992 16385 99
KEYS
echo "REPAIR_END $(ts)"
