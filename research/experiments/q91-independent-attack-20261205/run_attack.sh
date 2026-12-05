#!/usr/bin/env bash
# run_attack.sh -- the main attack on the m=3 question for W(3,7), plus the
# cost-model ladder.  Every line here is a run whose wall time and node/move
# counts end up in logs/ and results.json.
#
# (The 5 000 000-node point of the ladder was started and aborted after ~10 min
#  because at ~11k nodes/s per core it needs ~7 min per fan; the 1 000 000-node
#  point already censors 40/40 fans, which is what the cost model needs.)
set -u
cd "$(dirname "$0")"
mkdir -p logs output

echo "== fan cost ladder =="
python fan_sample.py --n 24 --time 0 --maxnodes 20000    --workers 14 --out output/fan_pilot.json
python fan_sample.py --n 56 --time 0 --maxnodes 50000    --workers 14 --out output/fan_cap50000.json
python fan_sample.py --n 56 --time 0 --maxnodes 200000   --workers 14 --out output/fan_cap200000.json
python fan_sample.py --n 40 --time 0 --maxnodes 1000000  --workers 14 --out output/fan_cap1000000.json

echo "== DFS portfolio, m=3 =="
bash run_portfolio.sh
