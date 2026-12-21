#!/bin/bash
# chain extension a=66 (and a=67 if time), seed = a=65 witness (this session).
cd /home/user/work/kit1830/chain65
prev_a=65
prev_json=extdiag_65x65_72.json
for next_a in 66 67; do
  T=$((next_a+7))
  echo "$(date -u +%FT%TZ) START a=$next_a (seed $prev_json)" >> chainext_progress.txt
  idxs=$(node --no-warnings -e "process.stdout.write(require('./$prev_json').witness.join(','))")
  timeout 2400 node --no-warnings extdiag_fast.js "$prev_a" "$next_a" "$next_a" "$idxs" > step_${next_a}.log 2>&1
  grep -o 'JSON {.*' step_${next_a}.log | sed 's/^JSON //' > "extdiag_${next_a}x${next_a}_${T}.json"
  if [ ! -s "extdiag_${next_a}x${next_a}_${T}.json" ]; then
    echo "$(date -u +%FT%TZ) a=$next_a NO-WITNESS (see step_${next_a}.log)" >> chainext_progress.txt
    break
  fi
  phase=$(node --no-warnings -e "console.log(require('./extdiag_${next_a}x${next_a}_${T}.json').method.match(/phase[0-9] \([^)]*\)/)[0])")
  echo "$(date -u +%FT%TZ) DONE a=$next_a T=$T ($phase)" >> chainext_progress.txt
  prev_a=$next_a
  prev_json="extdiag_${next_a}x${next_a}_${T}.json"
done
echo "$(date -u +%FT%TZ) CHAIN_RUN_DONE reached_a=$prev_a" >> chainext_progress.txt
