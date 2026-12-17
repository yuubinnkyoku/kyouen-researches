#!/bin/sh
# worker-driver99.sh <workerOut.jsonl> <only.txt> <rep> [budgetms] : loop canon-slice65 --only until worker complete (thresh 1e9, cluster 0)
W=$1; ONLY=$2; REP=$3; BM=${4:-270000}
cd /home/user/work/whale96597
while true; do
  OUT=$(node canon65par.js canon-slice65 --plan plan65.jsonl --rep "$REP" --out "$W" --thresh 1000000000 --budget-ms "$BM" --only "$ONLY" 2>>"$W.err")
  echo "$(date -u +%H:%M:%SZ) $OUT" >> "$W.summary.log"
  if echo "$OUT" | grep -q '"complete": true'; then
    echo "WORKER-COMPLETE $W" >> "$W.summary.log"
    break
  fi
  sleep 1
done
