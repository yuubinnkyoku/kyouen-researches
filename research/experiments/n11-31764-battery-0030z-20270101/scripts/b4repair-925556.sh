#!/bin/bash
# b4repair-925556.sh (0620z takeover lane): targeted re-run of the lost 925556
# gate b4 @30M pass only (the ck13-type transient append-loss; original repair
# by the 0030z owner was killed mid-flight 05:02Z). Semantics identical to
# measure_one_31764.sh gate_pass(): same csv input, same engine invocation,
# same sed prefix, same append target. No other rows touched; the done marker
# is NOT re-appended (925556 already has KEY_DONE 05:00:03Z).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
kid=925556; lo=1152921504606848004; hi=134250496; legal=105; CAP=30000000
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
echo "B4REPAIR_START $kid $(ts)"
if grep -q "^$kid,$CAP,b4,replay," "$RAW/gate-$kid.txt" 2>/dev/null; then
  echo "B4 already-present skip $(ts)"; exit 0
fi
printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
"$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP --only=5 --memo=22 \
  | sed "s/^/$kid,$CAP,b4,/" >> "$RAW/gate-$kid.txt"
echo "B4REPAIR_DONE $kid $(ts)"
