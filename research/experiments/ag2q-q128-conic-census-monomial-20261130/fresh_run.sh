#!/bin/sh
# K1474 fresh double-run reproducibility check (no cached state).
# usage: sh fresh_run.sh   (run in this directory on a clean checkout)
set -e
echo "== probe run 1 =="
python3 probe_k1474.py
sha256sum out/probe_k1474.json
cp out/probe_k1474.json out/probe_k1474.run1.json
echo "== probe run 2 =="
python3 probe_k1474.py
sha256sum out/probe_k1474.json
cmp out/probe_k1474.json out/probe_k1474.run1.json
echo "probe: byte-identical"
echo "== verify run 1 =="
python3 verify_k1474.py
sha256sum out/verify_k1474.json
cp out/verify_k1474.json out/verify_k1474.run1.json
echo "== verify run 2 =="
python3 verify_k1474.py
sha256sum out/verify_k1474.json
cmp out/verify_k1474.json out/verify_k1474.run1.json
echo "verify: byte-identical"
rm out/probe_k1474.run1.json out/verify_k1474.run1.json
echo "FRESH_RUN_OK"
