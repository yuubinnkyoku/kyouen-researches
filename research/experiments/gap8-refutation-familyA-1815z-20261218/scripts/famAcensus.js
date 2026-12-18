'use strict';
// Complete family A census: W/D for ALL 64 Pell classes (k <= 3000, m <= 1e12).
// Establishes: within the scan range, exactly which classes are w2 and which have
// gap <= 6 (counterexamples). Cross-tabulates with N_beyond.
const { pointsOf, WDfast } = require('./core.js');
const fs = require('fs');
const results = JSON.parse(fs.readFileSync(__dirname + '/../outputs/famA_results.json', 'utf8'));
const out = [];
let ce = 0;
for (const cd of results) {
  const pts = pointsOf(cd.m);
  const [W, D] = WDfast(pts);
  const w2 = ((W % 4) + 4) % 4 === 2;
  const gap = D - W;
  const isCE = w2 && gap <= 6;
  if (isCE) ce++;
  out.push({ m: cd.m, k: cd.k, w: cd.w, nb: cd.nb, n: pts.length, W, D, gap, Wmod4: ((W % 4) + 4) % 4, w2, Weq2w: W === 2 * cd.w, COUNTEREXAMPLE: isCE });
  console.log(JSON.stringify(out[out.length - 1]));
}
console.log('total=' + out.length + ' counterexamples=' + ce);
fs.writeFileSync(__dirname + '/../outputs/famA-census-wd.jsonl', out.map(r => JSON.stringify(r)).join('\n') + '\n');
