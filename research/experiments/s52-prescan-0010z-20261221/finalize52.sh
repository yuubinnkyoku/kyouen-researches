#!/bin/bash
# finalize52.sh — post-ALL-DONE verification & number extraction
set -e
cd /home/user/s52
echo "=== determinism52 ==="
node determinism52.js > outputs/determinism52-raw.json 2>determinism52.err
cat outputs/determinism52-raw.json
echo "=== analyze52 ==="
node analyze52.js > outputs/analyze52.txt 2>analyze52.err
cat outputs/analyze52.txt
echo "=== compare52 ==="
node compare52.js > outputs/compare52.txt 2>compare52.err
cat outputs/compare52.txt
echo "=== always-increment ==="
node always-increment.js > outputs/always-increment.txt 2>always-increment.err
cat outputs/always-increment.txt
echo "=== gapforms (stderr recap) ==="
cat gapforms52.err 2>/dev/null | tail -4
echo "=== singleprobe allOK check ==="
grep -o '"allOK":[a-z]*' outputs/singleprobe-0010z.json || python3 -c "import json; d=json.load(open('outputs/singleprobe-0010z.json')); print('allOK', d['allOK'])"
echo "=== prescan allOK ==="
grep -o '"allOK":[a-z]*' outputs/prescan52.json | head -1
echo "=== FINALIZE-DONE ==="
