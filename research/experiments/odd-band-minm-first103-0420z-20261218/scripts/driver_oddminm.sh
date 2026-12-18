#!/bin/bash
# driver_oddminm.sh — odd-band minM FIRSTHIT scan (q0 odd 101..199, 50 targets
# + even anchors 78/82/112/164) over F=[1,4e8], then slab extension is NOT run
# here (part2 decides per-target). Runs in background via setsid nohup.
# Usage: driver_oddminm.sh WORKDIR
set -u
WD=$1
cd "$WD"
mkdir -p outputs logs
echo "$(date -u +%FT%TZ) ODDMINM start" >> logs/driver.log
# 1. corn cache [5,4e8] (segmented builder; byte-identical to scan4q inline)
if [ ! -f corn-4e8.bin ]; then
  node scripts/corn_build_seg.js --lo 5 --hi 400000000 --corn corn-4e8.bin > outputs/corn-4e8-build.log 2>&1
  echo "$(date -u +%FT%TZ) corn build rc=$? $(cat outputs/corn-4e8-build.log)" >> logs/driver.log
fi
# 2. witness verification (q103 K2603 sqMin witness, 4 classes)
node scripts/verify_witness_q103.js > outputs/witness-verify-q103.txt 2>&1
echo "$(date -u +%FT%TZ) witness q103 rc=$?" >> logs/driver.log
# 3. odd-band scan: 50 odd targets + 4 even anchors, [1,4e8]
T="101,103,105,107,109,111,113,115,117,119,121,123,125,127,129,131,133,135,137,139,141,143,145,147,149,151,153,155,157,159,161,163,165,167,169,171,173,175,177,179,181,183,185,187,189,191,193,195,197,199,78,82,112,164"
node scripts/scan4q.js --b 400000000 --targets "$T" --corn corn-4e8.bin --json outputs/scan-oddband-4e8.json > outputs/scan-oddband-4e8.log 2>&1
echo "$(date -u +%FT%TZ) scan rc=$? $(tail -c 400 outputs/scan-oddband-4e8.log)" >> logs/driver.log
echo "$(date -u +%FT%TZ) ODDMINM done" >> logs/driver.log
