#!/bin/sh
# hunt_chain_v2_r28.sh — round28 master chain (cold+warm, cap cells first).
# Idempotent-ish: each phase skips itself if its flush file already has a witness.
cd /home/user/knowledge/kyouen-research/_dimcirc-worklist-lane
have() { [ -s "witness_$1.json" ]; }

# Phase 1: m=13 T=35 (cap cell {32,35}) — cold seeds 777,31337 then warm s1..s3 x 2 SA seeds
if ! have 2_8_13_35; then
  sh scripts/hunt_warm_r28.sh cat_2_8_13.json 35 2_8_13_35 8000000 - 777 31337
fi
for ws in 1 2 3; do
  if ! have 2_8_13_35; then
    sh scripts/hunt_warm_r28.sh cat_2_8_13.json 35 2_8_13_35 8000000 warm_2_8_13_35_s${ws}.json 12345 777
  fi
done

# Phase 2: m=12 T=34 (cap cell {32,34}) — cold 12345,777 then warm s1..s3
if ! have 2_8_12_34; then
  sh scripts/hunt_warm_r28.sh cat_2_8_12.json 34 2_8_12_34 8000000 - 12345 777
fi
for ws in 1 2 3; do
  if ! have 2_8_12_34; then
    sh scripts/hunt_warm_r28.sh cat_2_8_12.json 34 2_8_12_34 8000000 warm_2_8_12_34_s${ws}.json 12345 777
  fi
done

# Phase 3: m=11 T=33 (cap cell {29,33}) — cold 12345,777 then warm s1..s3
if ! have 2_8_11_33; then
  sh scripts/hunt_warm_r28.sh cat_2_8_11.json 33 2_8_11_33 8000000 - 12345 777
fi
for ws in 1 2 3; do
  if ! have 2_8_11_33; then
    sh scripts/hunt_warm_r28.sh cat_2_8_11.json 33 2_8_11_33 8000000 warm_2_8_11_33_s${ws}.json 12345 777
  fi
done

# Phase 4: m=13 T=34 — cold 12345,777,31337 then warm s1..s3
if ! have 2_8_13_34; then
  sh scripts/hunt_warm_r28.sh cat_2_8_13.json 34 2_8_13_34 8000000 - 12345 777 31337
fi
for ws in 1 2 3; do
  if ! have 2_8_13_34; then
    sh scripts/hunt_warm_r28.sh cat_2_8_13.json 34 2_8_13_34 8000000 warm_2_8_13_34_s${ws}.json 12345 777
  fi
done

# Phase 5: m=13 T=33 — cold 12345,777,31337 then warm s1..s3
if ! have 2_8_13_33; then
  sh scripts/hunt_warm_r28.sh cat_2_8_13.json 33 2_8_13_33 8000000 - 12345 777 31337
fi
for ws in 1 2 3; do
  if ! have 2_8_13_33; then
    sh scripts/hunt_warm_r28.sh cat_2_8_13.json 33 2_8_13_33 8000000 warm_2_8_13_33_s${ws}.json 12345 777
  fi
done

echo "[$(date -u +%H:%M:%SZ)] chain v2 complete" >> chain_v2_r28.log
