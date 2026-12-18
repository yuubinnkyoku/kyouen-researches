#!/bin/bash
# driver_mut2.sh — mutation battery (post-reset re-run) on q0=168 s=336 ux[127,168]
# (chunk that contains the span-278 witness circles) + q0=176 s=352 ux[133,176].
cd /home/user/work
node scripts/mut-m2.js --q0 168 --s 336 --uxlo 127 --uxhi 168 --blocks 8 --json outputs/mut-m2-spot.json > outputs/mut-m2-spot.log 2>&1
echo "$(date -u +%FT%TZ) mut-m2 rc=$?" >> driver.log
node scripts/mut-m3.js --q0 168 --s 336 --uxlo 127 --uxhi 168 --blocks 8 --json outputs/mut-m3-spot.json > outputs/mut-m3-spot.log 2>&1
echo "$(date -u +%FT%TZ) mut-m3 rc=$?" >> driver.log
echo "$(date -u +%FT%TZ) DRIVER-MUT2 done" >> driver.log
