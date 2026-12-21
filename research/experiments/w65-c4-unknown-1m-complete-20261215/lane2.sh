#!/bin/sh
cd "$(dirname "$0")"
for k in 8 42 43 44; do
  echo "start k=$k $(date -Is)" >> logs/lane2.log
  uv run --locked --with python-sat==1.9.dev21 python run_k.py --solver kissat --k $k --budget 1000000 --proof >> logs/lane2.log 2>&1
done
echo "lane2 done $(date -Is)" >> logs/lane2.log
