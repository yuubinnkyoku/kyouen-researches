#!/bin/sh
# sweep-phaseA.sh : fresh-start phase A (thresh 1e10) for all whale-band orbits in multi-member clusters
cd /home/user/work/1920z
mkdir -p sweep
for REP in 9 11 96581 96583 269386 269388 269372 269374 96563 96565 269356 269358 269338 269340 269445 269450 269442 269443; do
  rm -f sweep/pa-$REP.jsonl
  node canon65par.js canon-slice65 --plan plan65.jsonl --rep $REP --out sweep/pa-$REP.jsonl --thresh 10000000000 --budget-ms 60000 --only empty.txt 2>sweep/pa-$REP.err | tail -1 > sweep/pa-$REP.summary.json
  echo "done $REP $(date -u +%H:%M:%SZ)"
done
