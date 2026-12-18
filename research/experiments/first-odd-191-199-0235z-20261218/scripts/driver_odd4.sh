#!/bin/bash
# driver_odd4.sh — main enumerations + adaptive brackets for q0=199,191
# (K2603 witness spans 402/418; exact partition b(i)=floor(i*s/8); 2-way chunk parallelism).
cd /home/user/work/odd4
echo "$(date -u +%FT%TZ) DRIVER-ODD4 start" >> driver.log
node scripts/verify_witness_odd4.js > outputs/witness-verify-odd4.txt 2>&1
echo "$(date -u +%FT%TZ) witness verify4 rc=$?" >> driver.log
run_enum() {
  q0=$1; s=$2; tag=$3
  for i in 0 2 4 6; do
    j=$((i+1))
    lo0=$(( (i*s)/8 + 1 )); hi0=$(( ((i+1)*s)/8 ))
    lo1=$(( (j*s)/8 + 1 )); hi1=$(( ((j+1)*s)/8 ))
    out0=chunks/${tag}-r$i.json; out1=chunks/${tag}-r$j.json
    if [ ! -f "$out0" ] && [ ! -f "$out1" ]; then
      node scripts/config_enum_chunk.js --q0 $q0 --s $s --uxlo $lo0 --uxhi $hi0 --blocks 8 --json $out0 > chunks/${tag}-r$i.log 2>&1 &
      p0=$!
      node scripts/config_enum_chunk.js --q0 $q0 --s $s --uxlo $lo1 --uxhi $hi1 --blocks 8 --json $out1 > chunks/${tag}-r$j.log 2>&1 &
      p1=$!
      wait $p0; rc0=$?; wait $p1; rc1=$?
      echo "$(date -u +%FT%TZ) ${tag} r$i ux[$lo0,$hi0] rc=$rc0 / r$j ux[$lo1,$hi1] rc=$rc1" >> driver.log
    else
      echo "$(date -u +%FT%TZ) ${tag} r$i/r$j SKIP" >> driver.log
    fi
  done
  node scripts/merge_chunks.js --q0 $q0 --s $s --json outputs/merged-${tag}.json chunks/${tag}-r0.json chunks/${tag}-r1.json chunks/${tag}-r2.json chunks/${tag}-r3.json chunks/${tag}-r4.json chunks/${tag}-r5.json chunks/${tag}-r6.json chunks/${tag}-r7.json > outputs/merge-${tag}.log 2>&1
  echo "$(date -u +%FT%TZ) merge ${tag}: $(cat outputs/merge-${tag}.log)" >> driver.log
}
run_enum 199 402 o199m
run_enum 191 418 o191m
for tag in o199m o191m; do
  S=$(jq '.minSpan5OverCircles' outputs/merged-${tag}.json)
  B=$((S-1))
  q0=$(jq '.q0' outputs/merged-${tag}.json)
  echo "$(date -u +%FT%TZ) ${tag} minSpan5=$S -> bracket s=$B" >> driver.log
  run_enum $q0 $B ${tag/m/b}
done
echo "$(date -u +%FT%TZ) DRIVER-ODD4 done" >> driver.log
