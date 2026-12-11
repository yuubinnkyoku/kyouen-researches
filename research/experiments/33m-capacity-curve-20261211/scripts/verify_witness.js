// verify_witness.js — independent geometric verification of a column-mask witness.
// Usage: node verify_witness.js <m> <jsonfile>
// json: { m, witness: { k: [...], cols: [masks...] } }
// Checks: |S| = sum k_i = N, k_i <= 3, heights < m, all C(N,4) subsets safe
// with BOTH predicates (Ptolemy + rational circumcenter).
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./quadgen.js');

function masksToPoints(m, cols) {
  const pts = [];
  for (let c = 0; c < 9; c++) {
    for (let h = 0; h < m; h++) if (cols[c] & (1 << h)) pts.push([Math.floor(c / 3), c % 3, h]);
  }
  return pts;
}

function verify(m, witness) {
  const { k, cols } = witness;
  const issues = [];
  let total = 0;
  for (let c = 0; c < 9; c++) {
    let pc = 0, x = cols[c]; while (x) { pc++; x &= x - 1; }
    if (pc !== k[c]) issues.push(`col ${c}: popcount ${pc} != k ${k[c]}`);
    if (pc > 3) issues.push(`col ${c}: ${pc} > 3 stones`);
    if (cols[c] >> m !== 0) issues.push(`col ${c}: height >= m`);
    total += pc;
  }
  if (cols.length !== 9) issues.push('cols length != 9');
  const pts = masksToPoints(m, cols);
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
  return { m, size: total, checked, badPtolemy: bad1, badRational: bad2, issues, ok: issues.length === 0 && bad1 === 0 && bad2 === 0 };
}

if (require.main === module) {
  const m = parseInt(process.argv[2], 10);
  const data = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
  const w = data.witness || data;
  console.log(JSON.stringify(verify(m, w)));
}
module.exports = { verify, masksToPoints };
