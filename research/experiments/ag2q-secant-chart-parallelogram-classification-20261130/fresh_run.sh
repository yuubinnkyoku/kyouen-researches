#!/bin/bash
# K1443 fresh run: regenerate probe output and run the independent verifier.
set -e
cd "$(dirname "$0")"
rm -rf out
node probe_k1443.js > /dev/null
cp out/probe_k1443.json out/probe_run1.json
node probe_k1443.js > /dev/null
cmp out/probe_k1443.json out/probe_run1.json && echo "PROBE 2-RUN BYTE-IDENTICAL"
rm out/probe_run1.json
python3 verify_k1443.py > /dev/null
cp out/verify_k1443.json out/verify_run1.json
python3 verify_k1443.py > /dev/null
cmp out/verify_k1443.json out/verify_run1.json && echo "VERIFIER 2-RUN BYTE-IDENTICAL"
rm out/verify_run1.json
grep -o '"ok_all": true' out/verify_k1443.json
echo FRESH-RUN OK
