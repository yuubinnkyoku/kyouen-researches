#!/usr/bin/env bash
# K1452 fresh run: executes probe and verify twice each, checks byte-identity.
set -euo pipefail
cd "$(dirname "$0")"
echo "== probe run 1 =="
python3 probe_delta_forms.py > /tmp/k1452_p1.txt 2>&1 || { cat /tmp/k1452_p1.txt; exit 1; }
cp out/probe_delta_forms.json /tmp/k1452_p1.json
echo "== probe run 2 =="
python3 probe_delta_forms.py > /tmp/k1452_p2.txt 2>&1 || { cat /tmp/k1452_p2.txt; exit 1; }
cmp /tmp/k1452_p1.json out/probe_delta_forms.json && echo "PROBE-JSON-BYTE-IDENTICAL"
cmp /tmp/k1452_p1.txt /tmp/k1452_p2.txt && echo "PROBE-STDOUT-BYTE-IDENTICAL"
echo "== verify run 1 =="
python3 verify_delta_forms.py > /tmp/k1452_v1.txt 2>&1 || { cat /tmp/k1452_v1.txt; exit 1; }
cp out/verify_delta_forms.json /tmp/k1452_v1.json
echo "== verify run 2 =="
python3 verify_delta_forms.py > /tmp/k1452_v2.txt 2>&1 || { cat /tmp/k1452_v2.txt; exit 1; }
cmp /tmp/k1452_v1.json out/verify_delta_forms.json && echo "VERIFY-JSON-BYTE-IDENTICAL"
cmp /tmp/k1452_v1.txt /tmp/k1452_v2.txt && echo "VERIFY-STDOUT-BYTE-IDENTICAL"
echo "FRESH-RUN OK"
