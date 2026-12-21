#!/bin/bash
# chain_driver.sh — reproduce the diagonal chain extension a=29..51.
# Each step: extdiag_fast.js <a0> <A> <B> <idxs> takes the previous witness
# (indices on the a0 x a0 board, i = x*a0 + y) and searches a (+1)-point
# extension on the A x B board; phase1 = single added point.
# Calibration of extdiag_fast.js against the published extdiag.js semantics:
# a=16 -> 17 step reproduces the published witness verbatim (kit 1555z,
# output/cal_extdiag_fast_17x17.json: phase1 add 218, quadsScanned 10626).
set -e
cd "$(dirname "$0")/.."
prev_a=28
prev_json=input/extdiag_28x28_35.json   # published 1555z chain witness (seed)
for next_a in $(seq 29 51); do
  idxs=$(node --no-warnings -e "process.stdout.write(require(process.argv[1]).witness.join(','))" "./$prev_json")
  node --no-warnings scripts/extdiag_fast.js "$prev_a" "$next_a" "$next_a" "$idxs" 2>/dev/null \
    | grep -o 'JSON {.*' | sed 's/^JSON //' > "output/extdiag_${next_a}x${next_a}_$((next_a+7)).json"
  prev_a=$next_a
  prev_json="output/extdiag_${next_a}x${next_a}_$((next_a+7)).json"
done
# independent verification of every new witness
: > output/verify_witness_29to51.txt
for a in $(seq 29 51); do
  T=$((a+7))
  echo "a=$a $(python3 scripts/verify_witness.py "$a" "$a" "$T" --file "output/extdiag_${a}x${a}_${T}.json" | tail -1)" \
    >> output/verify_witness_29to51.txt
done
echo "chain a=29..51 done; verification log: output/verify_witness_29to51.txt"
