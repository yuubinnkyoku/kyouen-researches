#!/bin/bash
# driver_q103.sh — first(103) determination: config enumeration at the K2603
# sqMin witness span s=278 (8 exact-partition ux chunks) + adaptive bracket.
# Usage: driver_q103.sh WORKDIR
set -u
WD=$1
cd "$WD"
mkdir -p chunks outputs
echo "$(date -u +%FT%TZ) Q103 start" >> logs/driver.log
run_enum() {
  q0=$1; s=$2; tag=$3
  for i in 0 1 2 3 4 5 6 7; do
    lo=$(( (i*s)/8 + 1 )); hi=$(( ((i+1)*s)/8 ))
    out=chunks/${tag}-r$i.json
    if [ -f "$out" ]; then echo "$(date -u +%FT%TZ) ${tag} r$i SKIP" >> logs/driver.log; continue; fi
    node scripts/config_enum_chunk.js --q0 $q0 --s $s --uxlo $lo --uxhi $hi --blocks 8 --json $out > chunks/${tag}-r$i.log 2>&1
    echo "$(date -u +%FT%TZ) ${tag} r$i ux[$lo,$hi] rc=$? $(tail -c 200 chunks/${tag}-r$i.log)" >> logs/driver.log
  done
  node scripts/merge_chunks.js --q0 $q0 --s $s --json outputs/merged-${tag}.json chunks/${tag}-r0.json chunks/${tag}-r1.json chunks/${tag}-r2.json chunks/${tag}-r3.json chunks/${tag}-r4.json chunks/${tag}-r5.json chunks/${tag}-r6.json chunks/${tag}-r7.json > outputs/merge-${tag}.log 2>&1
  echo "$(date -u +%FT%TZ) merge ${tag}: $(cat outputs/merge-${tag}.log)" >> logs/driver.log
}
run_enum 103 278 q103m
S=$(jq '.minSpan5OverCircles' outputs/merged-q103m.json)
B=$((S-1))
echo "$(date -u +%FT%TZ) q103m minSpan5=$S -> bracket s=$B" >> logs/driver.log
run_enum 103 $B q103b
echo "$(date -u +%FT%TZ) Q103 done" >> logs/driver.log
