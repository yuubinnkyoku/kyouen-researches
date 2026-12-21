#!/usr/bin/env bash
# All 15 subproblems (main impl, K=28), 2 runs + independent impl + canaries.
set -u
subs="0,6,1 0,6,7 0,6,31 0,6,36 0,1,2 0,1,3 0,1,4 0,1,5 0,1,6 0,1,7 0,1,11 0,1,12 0,1,13 0,1,14 0,1,15"
for run in 1 2; do
  echo "== main run $run"
  for f in $subs; do node dfsq.js board.txt "$f" 120 28 || echo "FAIL $f"; done
done
echo "== independent impl"
for f in $subs; do node dfsq_ind.js board.txt "$f" 90 28 || echo "FAIL $f"; done
echo "== canaries"
node dfsq.js  board3.txt 0 60 11 || echo "FAIL canary q3 K11 (must FOUND)"
node dfsq.js  board3.txt 0 60 10 || echo "ok q3 K10 UNSAT"
node dfsq.js  board.txt  0 180 30 || echo "FAIL canary q5 K30 (must FOUND)"
