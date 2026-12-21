#!/bin/bash
# V4 mutation battery: 3 single-line mutations of canon65.js, each must be KILLED
# MUT-A: dpCount need off-by-one -> root DP count check fires
# MUT-B: slice prefix bit-reversal -> aggregate leaves=0 vs published record
# MUT-C: tailDom off-by-one -> undefined domain entry crash
set -e
mkdir -p mut
sed 's/return xr2Count(tailDom, floN, need - skips, Number(effBound) - sF);/return xr2Count(tailDom, floN, need - skips + 1, Number(effBound) - sF);/' canon65.js > mut/canon65-mutA.js
sed 's/for (let q = L; q < nF; q++) tailDom.push(DOM65B\[order\[q\]\]);/for (let q = L; q < nF; q++) tailDom.push(DOM65B[order[q+1]]);/' canon65.js > mut/canon65-mutC.js
sed "s/const prefix = w.s === '' ? \[\] : w.s.split('').map(Number);/const prefix = w.s === '' ? [] : w.s.split('').map(Number).map(b => 1 - b);/" canon65.js > mut/canon65-mutB.js
node --check mut/canon65-mutA.js; node --check mut/canon65-mutB.js; node --check mut/canon65-mutC.js
echo "--- MUT-A (expect root DP count KILL):"
rm -f mutA.jsonl; node mut/canon65-mutA.js canon-slice65 --plan plan65.jsonl --rep 271602 --out mutA.jsonl --thresh 200000000 --budget-ms 240000 2>&1 | grep -E "root DP count" | head -1
echo "--- MUT-C (expect crash KILL):"
rm -f mutC.jsonl; node mut/canon65-mutC.js canon-slice65 --plan plan65.jsonl --rep 271602 --out mutC.jsonl --thresh 200000000 --budget-ms 240000 2>&1 | grep -E "TypeError" | head -1
echo "--- MUT-B (expect aggregate leaves=0 KILL):"
rm -f mutB.jsonl; node mut/canon65-mutB.js canon-slice65 --plan plan65.jsonl --rep 271602 --out mutB.jsonl --thresh 200000000 --budget-ms 240000 2>/dev/null | grep -E '"leaves"'
