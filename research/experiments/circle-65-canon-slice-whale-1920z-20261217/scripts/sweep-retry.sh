#!/bin/sh
# sweep-retry.sh : full-budget phase A re-run for orbits whose phase A hit the 60s budget cap (clusters 13,17,19,23)
cd /home/user/work/1920z
for REP in 269374 96565 96563 269358 269356 269340 269338; do
  rm -f sweep/pa-$REP.jsonl
  node canon65par.js canon-slice65 --plan plan65.jsonl --rep $REP --out sweep/pa-$REP.jsonl --thresh 10000000000 --budget-ms 900000 --only empty.txt > sweep/pa-$REP.full.json 2>sweep/pa-$REP.err
  echo "retry-done $REP $(date -u +%H:%M:%SZ) $(grep -o '"budgetStop": [a-z]*' sweep/pa-$REP.full.json || true)" >> sweep/retry.log
done
echo "RETRY-ALL-DONE $(date -u +%H:%M:%SZ)" >> sweep/retry.log
