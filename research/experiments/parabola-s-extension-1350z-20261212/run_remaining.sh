#!/bin/bash
# Incremental driver v2: priority order. Appends JSON lines to search_log.jsonl.
cd "$(dirname "$0")/solver"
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
# PRIORITY 1: n=25 k9 witness (decides s(25)=9 vs >=10)
run 25 9 2000000000
# n=26 completion
run 26 7 2000000000
run 26 8 2000000000
run 26 9 2000000000
# n=27
run 27 6 2000000000
run 27 7 2000000000
run 27 8 2000000000
run 27 9 2000000000
# n=28 (discriminating: k8 nonexistence expected, k9 witness)
run 28 8 2000000000
run 28 9 2000000000
echo "ALL_DONE $(date -u +%FT%TZ)" >> $PROG
