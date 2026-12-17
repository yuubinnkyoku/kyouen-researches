#!/bin/bash
# usage: run_lane.sh K
K=$1
cd "$(dirname "$0")"
PY=../../../.venv/bin/python
for S in cadical195 kissat; do
  echo "start $S k=$K $(date -Is)"
  $PY run_one.py --solver $S --k $K --budget 1000000 --timeout 1500 > logs/rerun_${S}_k${K}.log 2>&1
  echo "done $S k=$K rc=$? $(date -Is)"
done
