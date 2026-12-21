#!/bin/bash
# SA hunt driver for a(7) >= 25. Usage: sa_hunt.sh <workerId> <seedStart> <seedEnd>
W=$1; S=$2; E=$3
cd "$(dirname "$0")"
mkdir -p ../output/sa_hunt
LOG=../output/sa_hunt/worker${W}.log
echo "WORKER $W START $(date -u +%FT%TZ) seeds $S..$E" >> "$LOG"
for ((seed=S; seed<=E; seed++)); do
  OUT=../output/sa_hunt/sa_d7_s${seed}.json
  if [ -s "$OUT" ]; then echo "SKIP seed $seed (exists)" >> "$LOG"; continue; fi
  node sa.js 7 100000000 $seed 2.5 "$OUT" >> "$LOG" 2>&1
  BS=$(grep -o '"bestSize": *[0-9-]*' "$OUT" | head -1 | grep -o '[0-9-]*$')
  echo "seed $seed bestSize $BS $(date -u +%FT%TZ)" >> "$LOG"
  if [ "$BS" -ge 25 ] 2>/dev/null; then
    echo "WORKER $W FOUND25 seed $seed" >> "$LOG"
    echo "FOUND25" > ../output/sa_hunt/FOUND25.marker
    break
  fi
done
echo "WORKER $W DONE $(date -u +%FT%TZ)" >> "$LOG"
