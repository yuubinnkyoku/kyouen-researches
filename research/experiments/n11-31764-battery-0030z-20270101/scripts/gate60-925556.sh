#!/bin/bash
# gate60-925556.sh (0330z lane): ad-hoc 925556 gate60 c1-c4 @60M escalation
# per the inherited gate60 precedents: 810161 (26781 battery,
# gate60-810161-resume.sh), 947460 (gate60 addendum), 956122 (34070).
# Gate side only; the third side runs separately (supp60-925556.sh).
# Runs as 2 parallel pairs (c1->c2, c3->c4) with per-pass tmp files; the
# combiner appends blocks in c1,c2,c3,c4 order (no concurrent same-file
# appends).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
kid=925556; lo=1152921504606848004; hi=134250496; legal=105; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
echo "GATE60_925556_START $(date -u +%H:%M:%SZ)"
printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
run_pass() {
  pp=$1
  if grep -q "^$kid,$CAP,$pp,replay," "$RAW/gate-$kid.txt" 2>/dev/null; then
    echo "GATE60 $kid $pp already-present skip"; return 0
  fi
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP --only=5 --memo=22 \
    | sed "s/^/$kid,$CAP,$pp,/" > "$RAW/gate60-$pp.tmp"
  echo "GATE60 $kid $pp done $(date -u +%H:%M:%SZ)"
}
( run_pass c1; run_pass c2 ) &
P1=$!
( run_pass c3; run_pass c4 ) &
P2=$!
wait $P1 $P2
for pp in c1 c2 c3 c4; do
  if [ -s "$RAW/gate60-$pp.tmp" ]; then cat "$RAW/gate60-$pp.tmp" >> "$RAW/gate-$kid.txt"; rm -f "$RAW/gate60-$pp.tmp"; fi
done
echo "GATE60_925556_END $(date -u +%H:%M:%SZ)"
