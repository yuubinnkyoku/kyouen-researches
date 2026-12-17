#!/bin/sh
cd "$(dirname "$0")"
for k in 8 9; do
  echo "start k=$k" >> logs/laneA.log
  uv run --locked --with python-sat==1.9.dev21 python probe.py --k $k --budget 1000000 --solver cadical195 >> logs/laneA.log 2>&1
done
