#!/bin/bash
# parallel_slice_9330.sh [budget_seconds] [maxpar] -- launch measure_one_9330.sh
# workers over the unmeasured class-9330 keys in published priority order,
# up to maxpar concurrent (default 2; host has 2 cores). Launching stops at
# the wall budget or at a stop-first-win marker; already-launched workers run
# to completion within the call. Per-key raw files keep the lane row format.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
mkdir -p "$RAW"
BUDGET="${1:-200}"
MAXPAR="${2:-2}"
SECONDS=0
ts() { date -u +%H:%M:%SZ; }
echo "P9330_SLICE_START $(ts) budget=$BUDGET maxpar=$MAXPAR pid=$$"
running=0
while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  if [ -f "$RAW/done-$kid.txt" ]; then continue; fi
  if [ -f "$RAW/stop-first-win.txt" ]; then echo "P9330_STOP_AT_WIN_PRESENT $(ts)"; break; fi
  if [ "$SECONDS" -gt "$BUDGET" ]; then echo "P9330_BUDGET_STOP $(ts) elapsed=$SECONDS next=$kid"; break; fi
  while [ "$running" -ge "$MAXPAR" ]; do
    wait -n; running=$((running-1))
  done
  echo "P9330_LAUNCH $kid $(ts) elapsed=$SECONDS running=$((running+1))"
  bash "$ROOT/scripts/measure_one_9330.sh" "$kid" "$key" "$legal_exp" > "$RAW/slice-$kid.log" 2>&1 &
  running=$((running+1))
done < "$ROOT/input/keys-9330.txt"
wait
n_done=$(ls "$RAW"/done-*.txt 2>/dev/null | wc -l)
echo "P9330_SLICE_END $(ts) done=$n_done/58 elapsed=$SECONDS"
