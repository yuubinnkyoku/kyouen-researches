#!/bin/bash
# Re-run the 15 calibration searches (n=15,19,20,21,22 x k=6,7,8) and append
# JSON lines to output/calibration.jsonl.
cd "$(dirname "$0")/solver"
LOG=../output/calibration.jsonl
: > $LOG
for n in 15 19 20 21 22; do
  for k in 6 7 8; do
    t0=$(date +%s)
    out=$(node satsearch.mjs instance_n$n.json $k 2000000000 2>/dev/null)
    t1=$(date +%s)
    echo "{\"n\":$n,\"k\":$k,\"limit\":2000000000,\"wall_s\":$((t1-t0)),$(echo "$out" | sed 's/^.//;s/.$//')}" >> $LOG
  done
done
echo "calibration runs complete: $(wc -l < $LOG) lines"
