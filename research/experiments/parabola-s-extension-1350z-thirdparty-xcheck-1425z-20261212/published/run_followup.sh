#!/bin/bash
# Follow-up driver: waits for run_remaining.sh (ALL_DONE marker), then runs
# n=29, n=30 (k=6,7,8,9) searches, appending to the same logs.
cd "$(dirname "$0")"
while ! grep -q ALL_DONE output/driver_progress.txt 2>/dev/null; do sleep 20; done
cd solver
LOG=../output/search_log.jsonl
PROG=../output/driver_progress.txt
run() {
  local n=$1 k=$2 lim=$3
  local t0=$(date +%s)
  out=$(node satsearch.mjs instance_n$n.json $k $lim 2>/dev/null)
  local t1=$(date +%s)
  echo "{\"n\":$n,\"k\":$k,\"limit\":$lim,\"wall_s\":$((t1-t0)),$(echo "$out" | sed 's/^.//;s/.$//')}" >> $LOG
  echo "done n=$n k=$k wall=$((t1-t0))s: $out" >> $PROG
}
for n in 29 30; do
  for k in 6 7 8 9; do
    run $n $k 2000000000
  done
done
echo "FOLLOWUP_DONE $(date -u +%FT%TZ)" >> $PROG
