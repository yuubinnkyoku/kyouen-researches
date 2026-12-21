#!/bin/bash
# parallel_slice_33511.sh [budget_seconds] [maxpar] -- launch measure_one_33511.sh
# workers over the unmeasured class-33511 keys in published priority order,
# up to maxpar concurrent (default 2; host has 2 cores). Launching stops at
# the wall budget or at a stop-first-win marker; already-launched workers run
# to completion within the call. Adapted from the published 22150 kit per-key
# pattern (1520z takeover lineage); disclosed in the 1730z claim.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
mkdir -p "$RAW"
BUDGET="${1:-200}"
MAXPAR="${2:-2}"
SECONDS=0
ts() { date -u +%H:%M:%SZ; }
echo "P33511_SLICE_START $(ts) budget=$BUDGET maxpar=$MAXPAR pid=$$"
running=0
while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  if [ -f "$RAW/done-$kid.txt" ]; then continue; fi
  if [ -f "$RAW/stop-first-win.txt" ]; then echo "P33511_STOP_AT_WIN_PRESENT $(ts)"; break; fi
  if [ "$SECONDS" -gt "$BUDGET" ]; then echo "P33511_BUDGET_STOP $(ts) elapsed=$SECONDS next=$kid"; break; fi
  while [ "$running" -ge "$MAXPAR" ]; do
    wait -n; running=$((running-1))
  done
  echo "P33511_LAUNCH $kid $(ts) elapsed=$SECONDS running=$((running+1))"
  bash "$ROOT/scripts/measure_one_33511.sh" "$kid" "$key" "$legal_exp" > "$RAW/slice-$kid.log" 2>&1 &
  running=$((running+1))
done < "$ROOT/input/keys-33511.txt"
wait
n_done=$(ls "$RAW"/done-*.txt 2>/dev/null | wc -l)
echo "P33511_SLICE_END $(ts) done=$n_done/59 elapsed=$SECONDS"
