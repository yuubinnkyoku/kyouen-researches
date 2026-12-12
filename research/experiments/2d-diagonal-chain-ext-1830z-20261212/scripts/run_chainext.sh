#!/bin/bash
# Diagonal chain extension a=59..64 (1830z session), seed = published a=58 witness (1710z kit).
# Each step: extdiag_fast.js <a0> <A> <B> <idxs> (phase1 +1, fallback phase2 -1+2), per-step timeout 1800s.
cd /home/user/kit_a52x
PROG=/home/user/kit_a52x/chainext_progress.txt
prev_a=58
prev_json=seed_extdiag_58x58_65.json
for next_a in 59 60 61 62 63 64; do
  T=$((next_a+7))
  echo "$(date -u +%FT%TZ) START a=$next_a (seed $prev_json)" >> $PROG
  idxs=$(node --no-warnings -e "process.stdout.write(require('./$prev_json').witness.join(','))")
  timeout 1800 node --no-warnings extdiag_fast.js "$prev_a" "$next_a" "$next_a" "$idxs" > step_${next_a}.log 2>&1
  grep -o 'JSON {.*' step_${next_a}.log | sed 's/^JSON //' > "extdiag_${next_a}x${next_a}_${T}.json"
  if [ ! -s "extdiag_${next_a}x${next_a}_${T}.json" ]; then
    echo "$(date -u +%FT%TZ) a=$next_a NO-WITNESS (phase1+2 failed or timeout; see step_${next_a}.log)" >> $PROG
    break
  fi
  phase=$(node --no-warnings -e "console.log(require('./extdiag_${next_a}x${next_a}_${T}.json').method.match(/phase[0-9] \([^)]*\)/)[0])")
  echo "$(date -u +%FT%TZ) DONE a=$next_a T=$T ($phase)" >> $PROG
  prev_a=$next_a
  prev_json="extdiag_${next_a}x${next_a}_${T}.json"
done
echo "$(date -u +%FT%TZ) CHAIN_EXT_DONE reached_a=$prev_a" >> $PROG
touch /home/user/kit_a52x/CHAIN_EXT_DONE
