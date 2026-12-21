#!/bin/bash
# driver_q180b359.sh — bracket run for q0=180 at s=359 (= minSpan5 360 minus 1,
# 0230z determination). One-shot certification lemma: a NO_CONFIG here proves
# no denomExact circle has 5 points in any 359-span window (boundary sharp).
# 14 chunks: r0..r12 cover 27 rows each (rows 1..351), r13 covers 352..359 (8).
# blocks=27 => 1 ux row per internal block (OOM lesson).
cd /home/user/work
for i in $(seq 13 -1 0); do
  lo=$((1+i*27)); hi=$(((i+1)*27)); if [ $hi -gt 359 ]; then hi=359; fi
  out=chunks/q180b359-r$i.json
  if [ -f "$out" ]; then echo "$(date -u +%FT%TZ) r$i ux[$lo,$hi] SKIP exists" >> driver-b359.log; continue; fi
  node --max-old-space-size=700 scripts/config_enum_chunk.js --q0 180 --s 359 --uxlo $lo --uxhi $hi --blocks 27 --json $out > chunks/q180b359-r$i.log 2>&1
  rc=$?
  echo "$(date -u +%FT%TZ) r$i ux[$lo,$hi] rc=$rc $(head -c 300 chunks/q180b359-r$i.log)" >> driver-b359.log
done
echo "$(date -u +%FT%TZ) DRIVER-Q180-B359 done" >> driver-b359.log
