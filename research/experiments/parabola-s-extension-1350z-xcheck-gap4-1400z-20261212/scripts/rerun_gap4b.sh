#!/bin/bash
# rerun_gap4b.sh — the 3 gap4 runs that failed because instance_n28/n29.json
# were missing locally (empty solver output). Instances regenerated with the
# pin-verified gen_instances.py/geom.py; points/quads counts match published.
cd /home/user/k2200x/solver
OUT=/home/user/k2200x/output/xcheck_runs.jsonl
PROG=/home/user/k2200x/rerun_gap4_progress.txt
run() { # n k pub
  local n=$1 k=$2 pub=$3
  local t0=$(date +%s)
  local out
  out=$(node satsearch.mjs instance_n$n.json $k 2000000000 2>/dev/null)
  local t1=$(date +%s)
  echo "{\"n\":$n,\"k\":$k,\"impl\":\"fwd\",\"pub_nodes\":\"$pub\",\"wall_s\":$((t1-t0)),$(echo "$out" | sed 's/^.//;s/.$//')}" >> $OUT
  echo "gap4b done n=$n k=$k wall=$((t1-t0))s pub=$pub" >> $PROG
}
run 28 9 59984227
run 29 9 79667371
run 29 6 21385473
echo "GAP4B COMPLETE" >> $PROG
