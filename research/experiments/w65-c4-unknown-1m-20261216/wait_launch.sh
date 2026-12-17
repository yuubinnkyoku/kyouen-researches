#!/bin/bash
cd "$(dirname "$0")"
# wait until at most 2 kissat processes remain, then start k=43,44
while [ "$(pgrep -c kissat)" -gt 2 ]; do sleep 20; done
for k in 43 44; do
  setsid nohup ../../../.venv/bin/python run_one.py --solver kissat --k $k --budget 1000000 --timeout 2400 > logs/kissat_k$k.log 2>&1 &
done
