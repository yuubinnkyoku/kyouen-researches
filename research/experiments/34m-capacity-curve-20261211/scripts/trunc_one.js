'use strict';
const fs = require('fs');
const { verify } = require('./verify_witness_ab.js');
const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const { a, b, m, witness } = data;
const C = a * b;
const hc = new Array(m).fill(0);
for (let c = 0; c < C; c++) for (let h = 0; h < m; h++) if (witness.cols[c] & (1 << h)) hc[h]++;
console.log('heights:', hc.join(','));
for (let mp = 1; mp < m; mp++) {
  const cols2 = witness.cols.map(v => v & ((1 << mp) - 1));
  let kept = 0; for (const v of cols2) { let x = v; while (x) { kept++; x &= x - 1; } }
  const k2 = cols2.map(v => { let c = 0, x = v; while (x) { c++; x &= x - 1; } return c; });
  const r = verify(a, b, mp, { k: k2, cols: cols2 });
  console.log(`m'=${mp} N'=${kept} ok=${r.ok} budget=${r.budget} pairs=${r.pairs}`);
  if (r.ok && kept >= 30) fs.writeFileSync(`/home/user/kyouen_34m_cap/output/witnesses/trunc_m${mp}_${kept}.json`, JSON.stringify({ a, b, m: mp, witness: { k: k2, cols: cols2 } }) + '\n');
}
