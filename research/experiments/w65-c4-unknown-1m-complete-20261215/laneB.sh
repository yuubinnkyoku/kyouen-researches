#!/bin/sh
cd "$(dirname "$0")"
for k in 42 43 44; do
  echo "start k=$k" >> logs/laneB.log
  uv run --locked --with python-sat==1.9.dev21 python probe.py --k $k --budget 1000000 --solver cadical195 >> logs/laneB.log 2>&1
done
