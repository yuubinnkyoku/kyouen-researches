// truncation_analysis.js — for each witness, list stones by height, and check
// whether removing stones at heights >= m' yields a valid witness for m'.
'use strict';
const fs = require('fs');
const path = require('path');
const { verify } = require('./verify_witness_ab.js');

const dir = '/home/user/kyouen_34m_cap/output/witnesses';
const files = fs.readdirSync(dir).filter(f => f.endsWith('.json')).sort();
for (const f of files) {
  const data = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
  const { a, b, m, witness } = data;
  const C = a * b;
  const heightCount = new Array(m).fill(0);
  for (let c = 0; c < C; c++) {
    for (let h = 0; h < m; h++) if (witness.cols[c] & (1 << h)) heightCount[h]++;
  }
  const total = heightCount.reduce((x, y) => x + y, 0);
  // suffix counts: stones at height >= t
  const suffix = [];
  let s = 0;
  for (let t = m; t >= 0; t--) { suffix[t] = s; s += (heightCount[t - 1] || 0); }
  console.log(`${f}: m=${m} N=${total} heights[h]=${heightCount.join(',')} | stones>=h: ${suffix.slice(1).map((v,t)=>`h${t+1}:${v}`).join(' ')}`);
  // try truncations m' < m where suffix[m'] = N - target
  for (let mp = 1; mp < m; mp++) {
    const removed = suffix[mp];
    const kept = total - removed;
    if (kept <= 0) continue;
    const cols2 = witness.cols.map(v => v & ((1 << mp) - 1));
    const k2 = cols2.map(v => { let c = 0, x = v; while (x) { c++; x &= x - 1; } return c; });
    const r = verify(a, b, mp, { k: k2, cols: cols2 });
    if (r.ok) console.log(`  -> TRUNCATION VALID: m'=${mp} N'=${kept} (removed ${removed}) budget=${r.budget} budgetPerfect=${r.budgetPerfect}`);
  }
}
