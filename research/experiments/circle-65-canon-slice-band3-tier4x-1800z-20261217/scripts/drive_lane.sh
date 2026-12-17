#!/bin/bash
# drive_lane.sh <lane> <repfile> : grind reps to completion, resumable, background-safe
# (verbatim structure from 1600z band4lo kit; thresh 1e9, budget-ms 300000)
lane=$1; repfile=$2
while IFS= read -r rep; do
  [ -z "$rep" ] && continue
  echo "$(date -u +%H:%M:%S) START rep $rep" >> lane$lane.log
  while true; do
    out=$(node canon65.js canon-slice65 --plan plan65.jsonl --rep "$rep" --out slice-lane$lane.jsonl --thresh 1000000000 --budget-ms 300000 2>>lane$lane.err)
    if echo "$out" | grep -q '"complete": true'; then
      echo "$out" >> lane$lane.log
      node collect_lane.js "$lane" "$rep" >> records-lane$lane.jsonl 2>>lane$lane.err
      break
    fi
    echo "$(date -u +%H:%M:%S) RESUME rep $rep" >> lane$lane.log
  done
  echo "$(date -u +%H:%M:%S) DONE rep $rep" >> lane$lane.log
done < "$repfile"
echo "$(date -u +%H:%M:%S) LANE $lane ALLDONE" >> lane$lane.log
