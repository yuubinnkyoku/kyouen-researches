// comp3_closed.js: published (2,2,2) comp3 (= chord triples, three 220s)
// should equal sum_S n_m(S)^3 where n_m(S) = # pairs {a,b}, 0<=a<b<=m-1, a+b=S.
// Verify against valdata.json m=4..30. Also delta3 leading term check:
// 216*comp3/(m^3(m-1)^3) ~ (27/2)/m^2.
'use strict';
const fs = require('fs');
const val = JSON.parse(fs.readFileSync('valdata.json', 'utf8'));
let allOK = true;
for (const r of val) {
  const m = r.m, pub = Number(r.P['2,2,2'].comp[3]);
  let s = 0;
  for (let S = 1; S <= 2 * m - 2; S++) {
    let n = 0;
    for (let a = 0; a < m; a++) { const b = S - a; if (b > a && b <= m - 1) n++; }
    s += n * n * n;
  }
  if (s !== pub) { allOK = false; console.log(`m=${m}: closed=${s} pub=${pub} MISMATCH`); }
}
console.log('comp3 = sum_S n_m(S)^3 vs published m=4..30: ' + (allOK ? 'ALL PASS' : 'FAIL'));
// leading term at m=30: 216*comp3/(m^3(m-1)^3) vs 13.5/m^2
const m = 30, pub = Number(val.find(r => r.m === 30).P['2,2,2'].comp[3]);
const contrib = 216 * pub / (m ** 3 * (m - 1) ** 3);
console.log(`m=30: comp3=${pub}, chord-block delta3 contribution=${contrib.toExponential(4)}, 13.5/m^2=${(13.5 / 900).toExponential(4)}`);
