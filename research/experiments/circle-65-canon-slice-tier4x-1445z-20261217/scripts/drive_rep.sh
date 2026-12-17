#!/bin/bash
# drive one rep to completion within this bash call (<=270s wall), resumable across calls
# usage: ./drive_rep.sh <rep>   (requires canon65.js, plan65.jsonl in cwd; writes slice-band.jsonl)
rep=$1
start=$(date +%s)
while true; do
  now=$(date +%s); elapsed=$((now-start)); remain=$((270-elapsed))
  if [ $remain -lt 25 ]; then echo "TIMEOUT rep $rep after ${elapsed}s"; exit 3; fi
  bud=$((remain-15)); if [ $bud -gt 200000 ]; then bud=200000; fi
  out=$(node canon65.js canon-slice65 --plan plan65.jsonl --rep $rep --out slice-band.jsonl --thresh 1000000000 --budget-ms $bud 2>/dev/null)
  if echo "$out" | grep -q '"complete": true'; then echo "$out"; exit 0; fi
done
