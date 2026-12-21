#!/bin/bash
# driver_0445z.sh — main enumerations + adaptive brackets for q0=101,109,107,131
# (FIRSTHIT-scan witness spans 165/162/195/204; exact partition b(i)=floor(i*s/8)).
cd /home/user/work/oddminm
echo "$(date -u +%FT%TZ) DRIVER-0445Z start" >> driver.log
node scripts/verify_witness_0445z.js > outputs/witness-verify-0445z.txt 2>&1
echo "$(date -u +%FT%TZ) witness verify rc=$?" >> driver.log
run_enum() {
  q0=$1; s=$2; tag=$3
  for i in 0 1 2 3 4 5 6 7; do
    lo=$(( (i*s)/8 + 1 )); hi=$(( ((i+1)*s)/8 ))
    out=chunks/${tag}-r$i.json
    if [ -f "$out" ]; then echo "$(date -u +%FT%TZ) ${tag} r$i SKIP" >> driver.log; continue; fi
    node scripts/config_enum_chunk.js --q0 $q0 --s $s --uxlo $lo --uxhi $hi --blocks 8 --json $out > chunks/${tag}-r$i.log 2>&1
    echo "$(date -u +%FT%TZ) ${tag} r$i ux[$lo,$hi] rc=$? pairs=$(jq -r .pairs $out 2>/dev/null)" >> driver.log
  done
  node scripts/merge_chunks.js --q0 $q0 --s $s --json outputs/merged-${tag}.json chunks/${tag}-r0.json chunks/${tag}-r1.json chunks/${tag}-r2.json chunks/${tag}-r3.json chunks/${tag}-r4.json chunks/${tag}-r5.json chunks/${tag}-r6.json chunks/${tag}-r7.json > outputs/merge-${tag}.log 2>&1
  echo "$(date -u +%FT%TZ) merge ${tag}: $(cat outputs/merge-${tag}.log)" >> driver.log
}
run_enum 101 165 q101m
run_enum 109 162 q109m
run_enum 107 195 q107m
run_enum 131 204 q131m
for tag in q101m q109m q107m q131m; do
  S=$(jq '.minSpan5OverCircles // .minSpan5' outputs/merged-${tag}.json)
  B=$((S-1))
  q0=$(jq '.q0' outputs/merged-${tag}.json)
  echo "$(date -u +%FT%TZ) ${tag} minSpan5=$S -> bracket s=$B" >> driver.log
  run_enum $q0 $B ${tag/m/b}
done
echo "$(date -u +%FT%TZ) DRIVER-0445Z done" >> driver.log
