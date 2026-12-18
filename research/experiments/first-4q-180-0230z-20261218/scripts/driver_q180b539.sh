#!/bin/bash
# driver_q180b539.sh — determination run for q0=180 at s=539 (0230z pivot).
# The s=810 grind was stopped at 02:42Z: probe data contains a machine-
# verified non-square-M witness with minSpan5=540 (g=(1530,-53839),
# M=2,900,978,821, denomExact, 6 box points), so first(180) <= 541 << 811
# (K2603 sqMin witness slack >= 270). The s=539 one-shot enumeration either
# finishes the campaign (NO_CONFIG => first(180)=541, boundary-exact) or
# yields the true global min (<540) for a cheaper next rung.
# 20 chunks: r0..r18 cover 27 rows each (rows 1..513), r19 covers 514..539.
# blocks=27 => 1 ux row per internal block (OOM lesson from s=810 probes).
cd /home/user/work
for i in $(seq 19 -1 0); do
  lo=$((1+i*27)); hi=$(((i+1)*27)); if [ $hi -gt 539 ]; then hi=539; fi
  out=chunks/q180b539-r$i.json
  if [ -f "$out" ]; then echo "$(date -u +%FT%TZ) r$i ux[$lo,$hi] SKIP exists" >> driver-b539.log; continue; fi
  node --max-old-space-size=700 scripts/config_enum_chunk.js --q0 180 --s 539 --uxlo $lo --uxhi $hi --blocks 27 --json $out > chunks/q180b539-r$i.log 2>&1
  rc=$?
  echo "$(date -u +%FT%TZ) r$i ux[$lo,$hi] rc=$rc $(head -c 300 chunks/q180b539-r$i.log)" >> driver-b539.log
done
echo "$(date -u +%FT%TZ) DRIVER-Q180-B539 done" >> driver-b539.log
