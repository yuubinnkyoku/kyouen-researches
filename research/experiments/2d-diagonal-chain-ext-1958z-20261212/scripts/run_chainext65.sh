#!/bin/bash
# Diagonal chain extension a=65..69 (1958z session), seed = published a=64 witness
# (1830z kit output/extdiag_64x64_71.json, sha256 28a5699f...).
# Each step: extdiag_fast.js <a0> <A> <B> <idxs> (phase1 +1, fallback phase2 -1+2).
# Observed: all 5 steps phase1, 87-110 s each (single core).
cd /home/user/kit65
PROG=chainext_progress.txt
prev_a=64
prev_json=seed_extdiag_64x64_71.json
for next_a in 65 66 67 68 69; do
  T=$((next_a+7))
  echo "$(date -u +%FT%TZ) START a=$next_a (seed $prev_json)" >> $PROG
  idxs=$(node --no-warnings -e "process.stdout.write(require('./$prev_json').witness.join(','))")
  timeout 280 node --no-warnings extdiag_fast.js "$prev_a" "$next_a" "$next_a" "$idxs" > step_${next_a}.log 2>&1
  grep -o 'JSON {.*' step_${next_a}.log | sed 's/^JSON //' > "extdiag_${next_a}x${next_a}_${T}.json"
  if [ ! -s "extdiag_${next_a}x${next_a}_${T}.json" ]; then
    echo "$(date -u +%FT%TZ) a=$next_a NO-WITNESS" >> $PROG
    break
  fi
  phase=$(node --no-warnings -e "console.log(require('./extdiag_${next_a}x${next_a}_${T}.json').method.match(/phase[0-9] \([^)]*\)/)[0])")
  echo "$(date -u +%FT%TZ) DONE a=$next_a T=$T ($phase)" >> $PROG
  prev_a=$next_a
  prev_json="extdiag_${next_a}x${next_a}_${T}.json"
done
echo "$(date -u +%FT%TZ) CHAIN_EXT_DONE reached_a=$prev_a" >> $PROG
