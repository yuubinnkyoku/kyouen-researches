#!/bin/bash
# driver_q180.sh — sequential chunk grind for q0=180 s=810 main enumeration.
# 30 equal-width chunks (810 = 30*27), chunk i covers ux [27i+1, 27(i+1)].
# Chunks whose output JSON already exists are SKIPped (resume across sessions).
# Descending order: the memory-critical heavy chunks (high ux) are banked first.
# blocks=27 (1 ux row per internal block): blocks=6 OOM'd at the V8 default
# heap (~512MB) on chunk r29 (gList of ~17M unique g per 4.5-row block);
# 1-row blocks peak at ~3.8M unique g (probe ux=810) which fits.
# --max-old-space-size=700 gives headroom under the 1.04GB cgroup.
cd /home/user/work
for i in $(seq 29 -1 0); do
  lo=$((1+i*27)); hi=$(((i+1)*27))
  out=chunks/q180m-r$i.json
  if [ -f "$out" ]; then echo "$(date -u +%FT%TZ) r$i ux[$lo,$hi] SKIP exists" >> driver.log; continue; fi
  node --max-old-space-size=700 scripts/config_enum_chunk.js --q0 180 --s 810 --uxlo $lo --uxhi $hi --blocks 27 --json $out > chunks/q180m-r$i.log 2>&1
  rc=$?
  echo "$(date -u +%FT%TZ) r$i ux[$lo,$hi] rc=$rc $(head -c 300 chunks/q180m-r$i.log)" >> driver.log
done
echo "$(date -u +%FT%TZ) DRIVER-Q180-MAIN done" >> driver.log
