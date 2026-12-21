#!/bin/sh
# driver-worker.sh <workerOut.jsonl> <only.txt> [budgetms] : loop canon-slice65 --only until worker complete
W=$1; ONLY=$2; BM=${3:-270000}
cd /home/user/work/1920z
while true; do
  OUT=$(node canon65par.js canon-slice65 --plan plan65.jsonl --rep 96599 --out "$W" --thresh 1000000000 --budget-ms "$BM" --only "$ONLY" 2>>"$W.err")
  echo "$(date -u +%H:%M:%SZ) $OUT" >> "$W.summary.log"
  if echo "$OUT" | grep -q '"complete": true'; then
    echo "WORKER-COMPLETE $W" >> "$W.summary.log"
    break
  fi
  sleep 1
done
