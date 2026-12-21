// verify_witness_ab.js — independent geometric verification of a column-mask
// witness for B(a,b,m). Generalized from verify_witness.js (33m kit).
// Usage: node verify_witness_ab.js <witnessJson>
// json: { a, b, m, witness: { k: [...], cols: [masks...] } }  (col = x*b + y)
// Checks: |S| = sum k_i = N, k_i <= 3, heights < m, all C(N,4) subsets safe
// with BOTH predicates (Ptolemy + rational circumcenter), and pair-sum
// injectivity across columns (K2150 Theorem A) + budget usage stats.
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./quadgen_ab.js');

function masksToPoints(a, b, m, cols) {
  const pts = [];
  for (let c = 0; c < a * b; c++) {
    for (let h = 0; h < m; h++) if (cols[c] & (1 << h)) pts.push([Math.floor(c / b), c % b, h]);
  }
  return pts;
}

function verify(a, b, m, witness) {
  const C = a * b;
  const { k, cols } = witness;
  const issues = [];
  let total = 0;
  for (let c = 0; c < C; c++) {
    let pc = 0, x = cols[c]; while (x) { pc++; x &= x - 1; }
    if (pc !== k[c]) issues.push(`col ${c}: popcount ${pc} != k ${k[c]}`);
    if (pc > 3) issues.push(`col ${c}: ${pc} > 3 stones`);
    if (cols[c] >> m !== 0) issues.push(`col ${c}: height >= m`);
    total += pc;
  }
  if (cols.length !== C) issues.push(`cols length ${cols.length} != ${C}`);
  const sumSeen = new Map();
  let pairs = 0, pairSumMin = Infinity, pairSumMax = -Infinity;
  for (let c = 0; c < C; c++) {
    const hs = [];
    for (let h = 0; h < m; h++) if (cols[c] & (1 << h)) hs.push(h);
    for (let i = 0; i < hs.length; i++) for (let j = i + 1; j < hs.length; j++) {
      const s = hs[i] + hs[j]; pairs++;
      pairSumMin = Math.min(pairSumMin, s); pairSumMax = Math.max(pairSumMax, s);
      if (sumSeen.has(s)) issues.push(`pair-sum collision: ${s} (col ${sumSeen.get(s)} and col ${c})`);
      else sumSeen.set(s, c);
    }
  }
  const pts = masksToPoints(a, b, m, cols);
  let bad1 = 0, bad2 = 0, checked = 0;
  const n = pts.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let kk = j + 1; kk < n; kk++) for (let l = kk + 1; l < n; l++) {
    checked++;
    const f1 = forbidden4(pts[i], pts[j], pts[kk], pts[l]);
    const f2 = forbidden4_rat(pts[i], pts[j], pts[kk], pts[l]);
    if (f1) bad1++;
    if (f2) bad2++;
    if (f1 !== f2) issues.push(`predicate disagreement at ${i},${j},${kk},${l}`);
  }
  const budget = Math.max(0, 2 * m - 3);
  return { a, b, m, size: total, checked, badPtolemy: bad1, badRational: bad2,
    pairs, distinctSums: sumSeen.size, budget, budgetPerfect: pairs === budget && sumSeen.size === pairs,
    sumRange: pairs ? [pairSumMin, pairSumMax] : null,
    issues, ok: issues.length === 0 && bad1 === 0 && bad2 === 0 };
}

if (require.main === module) {
  const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const w = data.witness || data;
  console.log(JSON.stringify(verify(data.a, data.b, data.m, w)));
}
module.exports = { verify, masksToPoints };
