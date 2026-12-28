#!/bin/bash
# gate60-resume.sh (0505z lane): ad-hoc 947460 gate60 c3/c4 rerun, same command
# shape as measure_one_34070.sh gate_pass with cap=60M, skip-grep on
# gate-947460.txt (c1/c2 LOSS(2) @60M node-exact 37,536,881 already on main).
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
kid=947460; lo=1152921504623626250; hi=0; legal=105; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
echo "GATE60_RESUME_0505Z $(date -u +%H:%M:%SZ)"
for pp in c3 c4; do
  if grep -q "^$kid,$CAP,$pp,replay," "$RAW/gate-$kid.txt" 2>/dev/null; then
    echo "GATE60 $kid $pp already-present skip"; continue
  fi
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP --only=5 --memo=22 \
    | sed "s/^/$kid,$CAP,$pp,/" >> "$RAW/gate-$kid.txt"
  echo "GATE60 $kid $pp done $(date -u +%H:%M:%SZ)"
done
echo "GATE60_RESUME_END $(date -u +%H:%M:%SZ)"
