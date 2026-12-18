#!/bin/bash
# driver_phase2.sh — after DRIVER-MAIN: merge mains, then adaptive brackets at
# minSpan5-1 for both targets (exact partition b(i)=floor(i*s/8)).
cd /home/user/work
while ! grep -q 'DRIVER-MAIN done' driver.log 2>/dev/null; do sleep 10; done
node scripts/merge_chunks.js --q0 168 --s 336 --json outputs/merged-q168-s336.json chunks/q168m-r0.json chunks/q168m-r1.json chunks/q168m-r2.json chunks/q168m-r3.json chunks/q168m-r4.json chunks/q168m-r5.json chunks/q168m-r6.json chunks/q168m-r7.json > outputs/merge-q168.log 2>&1
echo "$(date -u +%FT%TZ) PHASE2 merge q168: $(cat outputs/merge-q168.log)" >> driver.log
node scripts/merge_chunks.js --q0 176 --s 352 --json outputs/merged-q176-s352.json chunks/q176m-r0.json chunks/q176m-r1.json chunks/q176m-r2.json chunks/q176m-r3.json chunks/q176m-r4.json chunks/q176m-r5.json chunks/q176m-r6.json chunks/q176m-r7.json > outputs/merge-q176.log 2>&1
echo "$(date -u +%FT%TZ) PHASE2 merge q176: $(cat outputs/merge-q176.log)" >> driver.log
S168=$(jq '.minSpan5OverCircles' outputs/merged-q168-s336.json)
S176=$(jq '.minSpan5OverCircles' outputs/merged-q176-s352.json)
echo "$(date -u +%FT%TZ) PHASE2 minSpan5 q168=$S168 q176=$S176 (first = +1)" >> driver.log
run_bracket() {
  q0=$1; s=$2; tag=$3
  for i in 0 1 2 3 4 5 6 7; do
    lo=$(( (i*s)/8 + 1 )); hi=$(( ((i+1)*s)/8 ))
    out=chunks/${tag}-r$i.json
    if [ -f "$out" ]; then echo "$(date -u +%FT%TZ) ${tag} r$i SKIP" >> driver.log; continue; fi
    node scripts/config_enum_chunk.js --q0 $q0 --s $s --uxlo $lo --uxhi $hi --blocks 8 --json $out > chunks/${tag}-r$i.log 2>&1
    echo "$(date -u +%FT%TZ) ${tag} r$i ux[$lo,$hi] rc=$?" >> driver.log
  done
}
B168=$((S168-1)); B176=$((S176-1))
run_bracket 168 $B168 q168b
node scripts/merge_chunks.js --q0 168 --s $B168 --json outputs/bracket-q168-s$B168.json chunks/q168b-r0.json chunks/q168b-r1.json chunks/q168b-r2.json chunks/q168b-r3.json chunks/q168b-r4.json chunks/q168b-r5.json chunks/q168b-r6.json chunks/q168b-r7.json > outputs/merge-q168b.log 2>&1
echo "$(date -u +%FT%TZ) PHASE2 bracket q168 s=$B168: $(cat outputs/merge-q168b.log)" >> driver.log
run_bracket 176 $B176 q176b
node scripts/merge_chunks.js --q0 176 --s $B176 --json outputs/bracket-q176-s$B176.json chunks/q176b-r0.json chunks/q176b-r1.json chunks/q176b-r2.json chunks/q176b-r3.json chunks/q176b-r4.json chunks/q176b-r5.json chunks/q176b-r6.json chunks/q176b-r7.json > outputs/merge-q176b.log 2>&1
echo "$(date -u +%FT%TZ) PHASE2 bracket q176 s=$B176: $(cat outputs/merge-q176b.log)" >> driver.log
echo "$(date -u +%FT%TZ) DRIVER-PHASE2 done" >> driver.log
