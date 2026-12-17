#!/bin/sh
cd "$(dirname "$0")"
for k in 42 43 44; do
  echo "start k=$k $(date -Is)" >> logs/lane1.log
  uv run --locked --with python-sat==1.9.dev21 python run_k.py --solver cadical195 --k $k --budget 1000000 --proof >> logs/lane1.log 2>&1
done
echo "lane1 done $(date -Is)" >> logs/lane1.log
