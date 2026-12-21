#!/bin/sh
# K1475 fresh-run: two full passes of probe (S1..S5) and verify (V1..V5),
# byte-comparing all outputs across passes.
set -e
cd "$(dirname "$0")"
mkdir -p out
for pass in 1 2; do
  echo "== pass $pass: probe =="
  python3 probe_k1475.py S1
  python3 probe_k1475.py S2
  python3 probe_k1475.py S3
  python3 probe_k1475.py S4
  python3 probe_k1475.py S5
  cp out/s1.json out/s1.p$pass.json
  cp out/s2.json out/s2.p$pass.json
  cp out/s3.json out/s3.p$pass.json
  cp out/s4.json out/s4.p$pass.json
  cp out/probe_k1475.json out/probe.p$pass.json
  echo "== pass $pass: verify =="
  python3 verify_k1475.py ALL
done
cmp out/s1.p1.json out/s1.p2.json
cmp out/s2.p1.json out/s2.p2.json
cmp out/s3.p1.json out/s3.p2.json
cmp out/s4.p1.json out/s4.p2.json
cmp out/probe.p1.json out/probe.p2.json
echo FRESH_RUN_OK
