#!/bin/bash
cd "$(dirname "$0")"
while pgrep -f 'w65-c4-unknown-1m-20261216.*kissat' >/dev/null; do sleep 10; done
for k in 43 44; do
  ../../../.venv/bin/python run_one.py --solver kissat --k $k --budget 1000000 --timeout 2400 > logs/kissat_k$k.log 2>&1
done
