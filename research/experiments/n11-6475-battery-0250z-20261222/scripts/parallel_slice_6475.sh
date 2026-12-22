#!/bin/bash
# parallel_slice_6475.sh [budget_seconds] [maxpar] -- launch measure_one_6475.sh
# workers over the unmeasured class-6475 keys in published priority order,
# up to maxpar concurrent (default 2; host has 2 cores). Launching stops at
# the wall budget or at a stop-first-win marker; already-launched workers run
# to completion within the call. Adapted from the published 6419 kit per-key
# pattern (0155z; lineage 22150 1520z -> 6419 0155z -> here); disclosed in the
# 0250z claim.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
mkdir -p "$RAW"
BUDGET="${1:-200}"
MAXPAR="${2:-2}"
SECONDS=0
ts() { date -u +%H:%M:%SZ; }
echo "P6475_SLICE_START $(ts) budget=$BUDGET maxpar=$MAXPAR pid=$$"
running=0
while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  if [ -f "$RAW/done-$kid.txt" ]; then continue; fi
  if [ -f "$RAW/stop-first-win.txt" ]; then echo "P6475_STOP_AT_WIN_PRESENT $(ts)"; break; fi
  if [ "$SECONDS" -gt "$BUDGET" ]; then echo "P6475_BUDGET_STOP $(ts) elapsed=$SECONDS next=$kid"; break; fi
  while [ "$running" -ge "$MAXPAR" ]; do
    wait -n; running=$((running-1))
  done
  echo "P6475_LAUNCH $kid $(ts) elapsed=$SECONDS running=$((running+1))"
  bash "$ROOT/scripts/measure_one_6475.sh" "$kid" "$key" "$legal_exp" > "$RAW/slice-$kid.log" 2>&1 &
  running=$((running+1))
done < "$ROOT/input/keys-6475.txt"
wait
n_done=$(ls "$RAW"/done-*.txt 2>/dev/null | wc -l)
echo "P6475_SLICE_END $(ts) done=$n_done/60 elapsed=$SECONDS"
