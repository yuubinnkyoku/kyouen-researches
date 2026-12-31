#!/bin/bash
# supp60-resume-144692.sh (1350z lane, TAKEOVER5): resume the 144692 supp60
# ladder where the 0630z owner died. Same command shape as measure_one_14711.sh
# gate_pass/third_run with cap=60M, tags c2-c4 (gate side; c1 published in
# partial protection 1 e0ed0d50, result=1 nodes=30,940,884) + A60/B60 (third
# side). Skip-grep on the per-key raws so partial rows resume, not re-run.
# Precedent: supp60-623813.sh (1436z lane, 34848) + supp60-409792-resume.sh
# (0500z lane, 11868) + the 0630z lane's SUPP60_START 07:57:19Z invocation.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
kid=144692; lo=1153484454560268320; hi=35218731827200; legal=98; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "SUPP60_RESUME_START $kid $(date -u +%H:%M:%SZ)"
for tag in c2 c3 c4; do
  if grep -q "^$kid,$CAP,$tag,replay," "$RAW/gate-$kid.txt" 2>/dev/null; then
    echo "GATE60 $kid $tag already-present skip"; continue
  fi
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP --only=5 --memo=22 \
    | sed "s/^/$kid,$CAP,$tag,/" >> "$RAW/gate-$kid.txt"
  echo "GATE60 $kid $tag done $(date -u +%H:%M:%SZ)"
done
for tag in A60 B60; do
  if grep -q "^$kid,$CAP,$tag,third," "$RAW/third-$kid.txt" 2>/dev/null; then
    echo "THIRD60 $kid $tag already-present skip"; continue
  fi
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP --memo-power=22 \
    | sed "s/^/$kid,$CAP,$tag,/" >> "$RAW/third-$kid.txt"
  echo "THIRD60 $kid $tag done $(date -u +%H:%M:%SZ)"
done
echo "SUPP60_RESUME_END $kid $(date -u +%H:%M:%SZ)"
