// coef_extract.js: universal per-(profile,span) coefficient table from class dumps.
// For each class: per-U counts cu_i = c_i/n. Per span: gamma_i = sum of cu_i
// over classes at that span. Verify: (a) cu integer, (b) gamma m-independent,
// (c) per-span totals = gamma*(m-span).
'use strict';
const fs = require('fs');
const ms = [30, 50, 54];
const data = {}; // data[m][prof][span] = {classes, U, c:[4]}
for (const m of ms) {
  const arr = JSON.parse(fs.readFileSync(`output/classes_${m}.json`, 'utf8'));
  data[m] = {};
  for (const e of arr) {
    const rows = e.cls.split('|');
    const prof = rows.map(r => r.length ? r.split(',').length : 0).join(',');
    const span = e.span;
    // per-U integrality
    for (let i = 0; i < 4; i++) {
      if (e.c[i] % e.n !== 0) { console.log(`NONINT m=${m} ${e.cls} c${i}=${e.c[i]} n=${e.n}`); }
    }
    const d = (data[m][prof] || (data[m][prof] = {}));
    const o = d[span] || (d[span] = { classes: 0, U: 0, c: [0, 0, 0, 0] });
    o.classes++; o.U += e.n;
    for (let i = 0; i < 4; i++) o.c[i] += e.c[i];
  }
}
// gamma table with m-independence check
const gamma = {}; // gamma[prof][span] = {g:[4], ms:[...], mismatch:bool}
for (const m of ms) {
  for (const prof of Object.keys(data[m])) {
    for (const span of Object.keys(data[m][prof])) {
      const o = data[m][prof][span];
      const g = o.c.map(x => x / (m - span));
      const G = (gamma[prof] || (gamma[prof] = {}));
      const e = G[span] || (G[span] = { g: null, ms: [], bad: false });
      if (e.g === null) e.g = g;
      else { for (let i = 0; i < 4; i++) if (e.g[i] !== g[i]) e.bad = true; }
      e.ms.push(m);
    }
  }
}
// report
let allOK = true;
for (const prof of ['2,2,2', '1,2,2', '2,1,2', '2,2,1']) {
  const G = gamma[prof]; if (!G) continue;
  console.log(`=== profile ${prof}`);
  const spans = Object.keys(G).map(Number).sort((a, b) => a - b);
  for (const s of spans) {
    const e = G[s];
    if (e.bad) allOK = false;
    console.log(`  span ${s}: gamma=[${e.g.join(',')}] seen@m=${e.ms.join(',')}${e.bad ? '  *** MISMATCH ***' : ''}`);
  }
}
console.log(allOK ? 'GAMMA M-INDEPENDENCE: ALL PASS' : 'GAMMA MISMATCHES FOUND');
