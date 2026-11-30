#!/bin/sh
# fresh_run.sh — full deterministic reproduction of the K1441 kit.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE"

# W5 calibration input: published K1440 official output (pinned commit on main).
curl -sL https://raw.githubusercontent.com/yuubinnkyoku/kyouen-researches/b9f38437818af87ad6e4d381bd050df3fca100e3/research/experiments/ag2q-regular-secant-maxu-closed-form-20261130/out/probe_k1440.json -o probe_k1440_out.json
echo "6a694ca3184a7bdac43f05e6457b1a2b993036543f1f72174c89dc170b5ea738  probe_k1440_out.json" | sha256sum -c -

mkdir -p out
echo '--- probe run 1 ---'
node probe_k1441.js
cp out/probe_k1441.json out/probe_k1441_run1.json
echo '--- probe run 2 (determinism) ---'
node probe_k1441.js
cmp out/probe_k1441.json out/probe_k1441_run1.json && echo 'PROBE-DETERMINISM OK'
rm out/probe_k1441_run1.json

echo '--- verifier run 1 ---'
python3 verify_k1441.py
cp out/verify_k1441.json out/verify_k1441_run1.json
echo '--- verifier run 2 (determinism) ---'
python3 verify_k1441.py
cmp out/verify_k1441.json out/verify_k1441_run1.json && echo 'VERIFY-DETERMINISM OK'
rm out/verify_k1441_run1.json

echo 'FRESH-RUN OK'
