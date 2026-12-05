#!/usr/bin/env bash
# run_portfolio.sh -- 16 randomised exact-DFS runs and 16 local-search runs on the
# single open instance W(3,7) m=3, 200 s each, on all 16 cores.
set -u
cd "$(dirname "$0")"
mkdir -p logs

echo "== DFS portfolio, m=3, 16 randomised runs x 200 s =="
for i in $(seq 1 16); do
  ./search_fast data/w3_7.inc 3 --random $i --time 200 --max-nodes 2000000000 \
     > logs/port_$i.json 2> logs/port_$i.err &
done
wait
cat logs/port_*.json

echo "== local-search portfolio, m=3, 16 runs x 200 s =="
for i in $(seq 1 16); do
  ./ls data/w3_7.inc 3 --seed $i --time 200 --moves 2000000 > logs/ls_$i.json 2> logs/ls_$i.err &
done
wait
cat logs/ls_*.json
