#!/bin/bash
# parallel_slice_11689.sh [budget_seconds] [maxpar] -- launch measure_one_11689.sh
# workers over the unmeasured class-11689 keys in published priority order,
# up to maxpar concurrent (default 2; host has 2 cores). Launching stops at
# the wall budget or at a stop-first-win marker; already-launched workers run
# to completion within the call. Adapted from the published 22150 kit per-key
# pattern (1520z takeover lineage); disclosed in the 0550z claim.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
mkdir -p "$RAW"
BUDGET="${1:-200}"
MAXPAR="${2:-2}"
SECONDS=0
ts() { date -u +%H:%M:%SZ; }
echo "P11689_SLICE_START $(ts) budget=$BUDGET maxpar=$MAXPAR pid=$$"
running=0
while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  if [ -f "$RAW/done-$kid.txt" ]; then continue; fi
  if [ -f "$RAW/stop-first-win.txt" ]; then echo "P11689_STOP_AT_WIN_PRESENT $(ts)"; break; fi
  if [ "$SECONDS" -gt "$BUDGET" ]; then echo "P11689_BUDGET_STOP $(ts) elapsed=$SECONDS next=$kid"; break; fi
  while [ "$running" -ge "$MAXPAR" ]; do
    wait -n; running=$((running-1))
  done
  echo "P11689_LAUNCH $kid $(ts) elapsed=$SECONDS running=$((running+1))"
  bash "$ROOT/scripts/measure_one_11689.sh" "$kid" "$key" "$legal_exp" > "$RAW/slice-$kid.log" 2>&1 &
  running=$((running+1))
done < "$ROOT/input/keys-11689.txt"
wait
n_done=$(ls "$RAW"/done-*.txt 2>/dev/null | wc -l)
echo "P11689_SLICE_END $(ts) done=$n_done/62 elapsed=$SECONDS"
