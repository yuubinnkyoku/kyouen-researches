#!/bin/sh
# fresh_run.sh — full deterministic reproduction of the K1440 kit.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE"

# V7 calibration input: published K1439 official output (pinned commit on main).
curl -sL https://raw.githubusercontent.com/yuubinnkyoku/kyouen-researches/f3c034efb31c7e8e92a5d211bd2333b2973adab5/research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/out/probe_k1439.json -o probe_k1439_out.json
echo "1a644a7dc84a26a8a6027bac0604ba9f2d877d912cc07f202b7d84772dddecaa  probe_k1439_out.json" | sha256sum -c -

mkdir -p out
echo '--- probe run 1 ---'
node probe_k1440.js
cp out/probe_k1440.json out/probe_k1440_run1.json
echo '--- probe run 2 (determinism) ---'
node probe_k1440.js
cmp out/probe_k1440.json out/probe_k1440_run1.json && echo 'PROBE-DETERMINISM OK'
rm out/probe_k1440_run1.json

echo '--- verifier run 1 ---'
python3 verify_k1440.py
cp out/verify_k1440.json out/verify_k1440_run1.json
echo '--- verifier run 2 (determinism) ---'
python3 verify_k1440.py
cmp out/verify_k1440.json out/verify_k1440_run1.json && echo 'VERIFY-DETERMINISM OK'
rm out/verify_k1440_run1.json

echo 'FRESH-RUN OK'
