#!/bin/sh
# K1472 fresh run: rebuild both outputs from scratch, twice each, and
# check 2-run byte-identity.
set -e
cd "$(dirname "$0")"
rm -f out/probe_k1472.json out/verify_k1472.json
python3 probe_k1472.py > /tmp/k1472_probe_run1.log 2>&1
cp out/probe_k1472.json /tmp/k1472_probe_1.json
python3 probe_k1472.py > /tmp/k1472_probe_run2.log 2>&1
cmp out/probe_k1472.json /tmp/k1472_probe_1.json
echo "probe: 2 runs byte-identical"
python3 verify_k1472.py > /tmp/k1472_verify_run1.log 2>&1
cp out/verify_k1472.json /tmp/k1472_verify_1.json
python3 verify_k1472.py > /tmp/k1472_verify_run2.log 2>&1
cmp out/verify_k1472.json /tmp/k1472_verify_1.json
echo "verify: 2 runs byte-identical"
sha256sum out/probe_k1472.json out/verify_k1472.json
tail -1 /tmp/k1472_probe_run1.log
tail -1 /tmp/k1472_verify_run1.log
