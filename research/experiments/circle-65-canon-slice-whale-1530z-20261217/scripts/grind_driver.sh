#!/bin/sh
# grind_driver.sh <rep> <thresh> : loop canon-slice65 until complete
REP=$1
TH=$2
cd /home/user/work/whale-1530z
while true; do
  OUT=$(node canon65.js canon-slice65 --plan plan65.jsonl --rep "$REP" --out "whale-$REP.jsonl" --thresh "$TH" --budget-ms 235000 2>>"whale-$REP.err")
  echo "$OUT" >> "whale-$REP.summary.log"
  if echo "$OUT" | grep -q '"complete": true'; then
    echo "COMPLETE rep=$REP" >> "whale-$REP.summary.log"
    break
  fi
  sleep 1
done
