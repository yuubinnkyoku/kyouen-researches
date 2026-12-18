#!/bin/bash
# driver_main.sh — sequential main enumerations for q0=168 s=336 and q0=176 s=352
cd /home/user/work
run_target() {
  q0=$1; s=$2; tag=$3; nch=$4; w=$((s/nch))
  for i in $(seq 0 $((nch-1))); do
    lo=$((1+i*w)); hi=$(((i+1)*w))
    out=chunks/${tag}-r$i.json
    if [ -f "$out" ]; then echo "$(date -u +%FT%TZ) ${tag} r$i SKIP exists" >> driver.log; continue; fi
    node scripts/config_enum_chunk.js --q0 $q0 --s $s --uxlo $lo --uxhi $hi --blocks 8 --json $out > chunks/${tag}-r$i.log 2>&1
    rc=$?
    echo "$(date -u +%FT%TZ) ${tag} r$i ux[$lo,$hi] rc=$rc $(tail -c 200 chunks/${tag}-r$i.log | head -1)" >> driver.log
  done
}
echo "$(date -u +%FT%TZ) DRIVER-MAIN start" >> driver.log
run_target 168 336 q168m 8
echo "$(date -u +%FT%TZ) q168m chunks done" >> driver.log
run_target 176 352 q176m 8
echo "$(date -u +%FT%TZ) DRIVER-MAIN done" >> driver.log
