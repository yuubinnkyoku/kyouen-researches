#!/bin/bash
# battery_odd4.sh — post-driver verification battery (determinism + mutations).
# Runs after driver_odd4.sh completes. Uses 2-way parallelism.
cd /home/user/work/odd4
echo "$(date -u +%FT%TZ) BATTERY-ODD4 start" >> battery.log

# 1. determinism re-runs (chunk r0 of each main, byte-identical expected)
node scripts/config_enum_chunk.js --q0 199 --s 402 --uxlo 1 --uxhi 50 --blocks 8 --json chunks/o199m-r0-det.json > chunks/o199m-r0-det.log 2>&1 &
p0=$!
node scripts/config_enum_chunk.js --q0 191 --s 418 --uxlo 1 --uxhi 52 --blocks 8 --json chunks/o191m-r0-det.json > chunks/o191m-r0-det.log 2>&1 &
p1=$!
wait $p0; rc0=$?; wait $p1; rc1=$?
echo "$(date -u +%FT%TZ) det o199m-r0 rc=$rc0 / o191m-r0 rc=$rc1" >> battery.log

# 2. m2 mutations (minSpan5 off-by-one)
node scripts/mut-m2.js --q0 199 --s 402 --uxlo 1 --uxhi 50 --blocks 8 --json chunks/o199m-r0-m2.json > chunks/o199m-r0-m2.log 2>&1 &
p0=$!
node scripts/mut-m2.js --q0 191 --s 418 --uxlo 1 --uxhi 52 --blocks 8 --json chunks/o191m-r0-m2.json > chunks/o191m-r0-m2.log 2>&1 &
p1=$!
wait $p0; rc0=$?; wait $p1; rc1=$?
echo "$(date -u +%FT%TZ) m2 o199m-r0 rc=$rc0 / o191m-r0 rc=$rc1" >> battery.log

# 3. m3odd mutations (denomExact fully relaxed)
node scripts/mut-m3odd.js --q0 199 --s 402 --uxlo 1 --uxhi 50 --blocks 8 --json chunks/o199m-r0-m3.json > chunks/o199m-r0-m3.log 2>&1 &
p0=$!
node scripts/mut-m3odd.js --q0 191 --s 418 --uxlo 1 --uxhi 52 --blocks 8 --json chunks/o191m-r0-m3.json > chunks/o191m-r0-m3.log 2>&1 &
p1=$!
wait $p0; rc0=$?; wait $p1; rc1=$?
echo "$(date -u +%FT%TZ) m3 o199m-r0 rc=$rc0 / o191m-r0 rc=$rc1" >> battery.log

# 4. summarize mutation battery
node scripts/summarize_mut_odd4.js > outputs/mut-odd4-spot.log 2>&1
echo "$(date -u +%FT%TZ) mut summarize rc=$?" >> battery.log

# 5. determinism sha256 record
{
  echo "determinism-odd4: re-run of chunk r0 (same seed/args) byte-identical to driver chunk"
  echo "date: 2026-12-18 (0235z session, post-reset reconstruction)"
  echo
  sha256sum chunks/o199m-r0.json chunks/o199m-r0-det.json chunks/o191m-r0.json chunks/o191m-r0-det.json
  echo
  if cmp -s chunks/o199m-r0.json chunks/o199m-r0-det.json && cmp -s chunks/o191m-r0.json chunks/o191m-r0-det.json; then
    echo "verdict: DETERMINISTIC 2/2 (byte-identical)"
  else
    echo "verdict: MISMATCH DETECTED"
  fi
} > outputs/determinism-odd4-sha256.txt
echo "$(date -u +%FT%TZ) BATTERY-ODD4 done" >> battery.log
