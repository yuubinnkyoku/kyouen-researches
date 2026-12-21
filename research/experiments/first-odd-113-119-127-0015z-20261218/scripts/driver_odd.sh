#!/bin/bash
# driver_odd.sh — main enumerations + adaptive brackets for q0=113,119,127
# (K2603 witness spans 258/246/258; exact partition b(i)=floor(i*s/8)).
cd /home/user/work
echo "$(date -u +%FT%TZ) DRIVER-ODD start" >> driver.log
node scripts/verify_witness_odd.js > outputs/witness-verify-odd.txt 2>&1
echo "$(date -u +%FT%TZ) witness verify rc=$?" >> driver.log
run_enum() {
  q0=$1; s=$2; tag=$3
  for i in 0 1 2 3 4 5 6 7; do
    lo=$(( (i*s)/8 + 1 )); hi=$(( ((i+1)*s)/8 ))
    out=chunks/${tag}-r$i.json
    if [ -f "$out" ]; then echo "$(date -u +%FT%TZ) ${tag} r$i SKIP" >> driver.log; continue; fi
    node scripts/config_enum_chunk.js --q0 $q0 --s $s --uxlo $lo --uxhi $hi --blocks 8 --json $out > chunks/${tag}-r$i.log 2>&1
    echo "$(date -u +%FT%TZ) ${tag} r$i ux[$lo,$hi] rc=$?" >> driver.log
  done
  node scripts/merge_chunks.js --q0 $q0 --s $s --json outputs/merged-${tag}.json chunks/${tag}-r0.json chunks/${tag}-r1.json chunks/${tag}-r2.json chunks/${tag}-r3.json chunks/${tag}-r4.json chunks/${tag}-r5.json chunks/${tag}-r6.json chunks/${tag}-r7.json > outputs/merge-${tag}.log 2>&1
  echo "$(date -u +%FT%TZ) merge ${tag}: $(cat outputs/merge-${tag}.log)" >> driver.log
}
run_enum 113 258 o113m
run_enum 119 246 o119m
run_enum 127 258 o127m
for tag in o113m o119m o127m; do
  S=$(jq '.minSpan5OverCircles' outputs/merged-${tag}.json)
  B=$((S-1))
  q0=$(jq '.q0' outputs/merged-${tag}.json)
  echo "$(date -u +%FT%TZ) ${tag} minSpan5=$S -> bracket s=$B" >> driver.log
  run_enum $q0 $B ${tag/m/b}
done
echo "$(date -u +%FT%TZ) DRIVER-ODD done" >> driver.log
