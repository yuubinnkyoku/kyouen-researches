#!/bin/bash
# gate battery: 4 independent fresh-cold processes (pp1..pp4) for one input csv
# usage: gate4.sh <tag> <input.csv> <budget>
set -u
tag="$1"; csv="$2"; budget="$3"
dir="$(cd "$(dirname "$0")" && pwd)"
cd "$dir"
for p in pp1 pp2 pp3 pp4; do
  (
    ./gate --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$csv" --exact-replay-budget="$budget" \
      > "raws/${tag}.${p}.out" 2> "raws/${tag}.${p}.err"
    echo "$(date -u +%H:%M:%S) ${tag} ${p} done" >> gate-batch.log
  ) &
done
wait
echo "$(date -u +%H:%M:%S) ${tag} ALL4 DONE" >> gate-batch.log
