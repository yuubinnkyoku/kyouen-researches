#!/bin/bash
# Calibrate my independent DFS against the 15 published searches (n=15,19,20,21,22 x k=6,7,8).
cd "$(dirname "$0")/../kit/solver"
for n in 15 19 20 21 22; do
  for k in 6 7 8; do
    out=$(node /home/user/xcheck1425z/indep/indep_search.mjs instance_n$n.json $k 2000000000 2>/dev/null)
    echo "{\"n\":$n,\"k\":$k,$(echo "$out" | sed 's/^.//;s/.$//')}"
  done
done
