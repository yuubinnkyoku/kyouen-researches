#!/bin/sh
# worker-driver468.sh <workerOut.jsonl> <only.txt> : loop canon-slice65 --only until worker complete (thresh 1e10)
W=$1; ONLY=$2
cd /home/user/work/whale-269468-0220z
while true; do
  OUT=$(node canon65par.js canon-slice65 --plan plan65.jsonl --rep 269468 --out "$W" --thresh 10000000000 --budget-ms 270000 --only "$ONLY" 2>>"$W.err")
  echo "$(date -u +%H:%M:%SZ) $OUT" >> "$W.summary.log"
  if echo "$OUT" | grep -q '"complete": true'; then
    echo "WORKER-COMPLETE $W" >> "$W.summary.log"
    break
  fi
  sleep 1
done
