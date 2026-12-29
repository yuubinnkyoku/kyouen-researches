#!/bin/bash
# supp60-c34-956122-resume.sh (0016z lane): ad-hoc c3/c4 @60M gate rerun for
# 956122 after the 24th-wave re-bridge - identical command shape to
# supp60-956122-resume.sh's gate loop (same pins, same skip-grep); the first
# post-wave launch skipped c3/c4 spuriously because the wiped input/ dir made
# the gate-956122.csv printf fail (node ENOENT) while the loop logged done.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
kid=956122; lo=1152921504624674818; hi=0; legal=95; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
mkdir -p "$ROOT/input"
echo "SUPP60_C34_956122_RESUME $(date -u +%H:%M:%SZ)"
for pp in c3 c4; do
  if grep -q "^$kid,$CAP,$pp,replay," "$RAW/gate-$kid.txt" 2>/dev/null; then
    echo "GATE60 $kid $pp already-present skip"; continue
  fi
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP --only=5 --memo=22 \
    | sed "s/^/$kid,$CAP,$pp,/" >> "$RAW/gate-$kid.txt"
  echo "GATE60 $kid $pp done $(date -u +%H:%M:%SZ)"
done
echo "SUPP60_C34_956122_RESUME_END $(date -u +%H:%M:%SZ)"
