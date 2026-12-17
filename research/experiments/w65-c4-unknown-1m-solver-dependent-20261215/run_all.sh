#!/bin/sh
cd "$(dirname "$0")"
export TEMP=/tmp
for spec in "cadical195 42" "kissat 42" "cadical195 43" "kissat 43" "cadical195 44" "kissat 44"; do
  set -- $spec
  echo "start solver=$1 k=$2 $(date -Is)" >> logs/runs.log
  uv run --locked --with python-sat==1.9.dev21 python run_one.py --solver "$1" --k "$2" --budget 1000000 --timeout 3300 >> logs/runs.log 2>&1
  echo "done solver=$1 k=$2 rc=$? $(date -Is)" >> logs/runs.log
done
echo "ALL DONE $(date -Is)" >> logs/runs.log
