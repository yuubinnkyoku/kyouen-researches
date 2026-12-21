#!/bin/bash
cd /home/user/work/kit1830/chain65
for next_a in 67 68 69; do
  prev_a=$((next_a-1))
  T=$((next_a+7))
  echo "$(date -u +%FT%TZ) START a=$next_a" >> chainext_progress.txt
  idxs=$(node --no-warnings -e "process.stdout.write(require('./extdiag_${prev_a}x${prev_a}_$((prev_a+7)).json').witness.join(','))")
  if [ ! -s "extdiag_${prev_a}x${prev_a}_$((prev_a+7)).json" ] || [ -z "$idxs" ]; then
    echo "$(date -u +%FT%TZ) a=$next_a SEED-MISSING" >> chainext_progress.txt
    break
  fi
  timeout 2400 node --no-warnings extdiag_fast.js "$prev_a" "$next_a" "$next_a" "$idxs" > step_${next_a}.log 2>&1
  grep -o 'JSON {.*' step_${next_a}.log | sed 's/^JSON //' > "extdiag_${next_a}x${next_a}_${T}.json"
  if [ ! -s "extdiag_${next_a}x${next_a}_${T}.json" ]; then
    echo "$(date -u +%FT%TZ) a=$next_a NO-WITNESS" >> chainext_progress.txt
    break
  fi
  echo "$(date -u +%FT%TZ) DONE a=$next_a T=$T" >> chainext_progress.txt
done
echo "$(date -u +%FT%TZ) RUN67_DONE" >> chainext_progress.txt
