#!/bin/bash
# rerun_gap4.sh — fill the 4 moderate-cost gaps in the K2200 xcheck rerun
# (k=9 witness searches n=27..29 + n=29 k=6). The 3 heavy k=8 absence runs
# (n=27..29, 1.32B nodes total) are the 1425z session's 2nd-wave lane and are
# deliberately NOT duplicated here.
cd /home/user/k2200x/solver
OUT=/home/user/k2200x/output/xcheck_runs.jsonl
PROG=/home/user/k2200x/rerun_gap4_progress.txt
run() { # n k impl pub
  local n=$1 k=$2 impl=$3 pub=$4
  local t0=$(date +%s)
  local out
  out=$(node satsearch.mjs instance_n$n.json $k 2000000000 2>/dev/null)
  local t1=$(date +%s)
  echo "{\"n\":$n,\"k\":$k,\"impl\":\"$impl\",\"pub_nodes\":\"$pub\",\"wall_s\":$((t1-t0)),$(echo "$out" | sed 's/^.//;s/.$//')}" >> $OUT
  echo "gap4 done n=$n k=$k $impl wall=$((t1-t0))s pub=$pub" >> $PROG
}
run 27 9 fwd 39983575
run 28 9 fwd 59984227
run 29 9 fwd 79667371
run 29 6 fwd 21385473
echo "GAP4 COMPLETE" >> $PROG
