'use strict';
// check_d9slice.js — self-contained checker for D9-SLICE LAW (d9claim).
// (1) census s=1..18 k=1..30 (d9slice_census.json) vs d9claim;
// (2) OOS s=19..24 + holdout s=25,26 k<=8, engine H(s+k;X;s-9) vs d9claim.
// Exit 0 iff every checked point matches. Any mismatch => FAIL (exit 1).
const fs = require('fs');
const { H } = require('./engine.js');
const { d9claim } = require('./claims_d9slice.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}

// ---- census ----
const census = JSON.parse(fs.readFileSync('d9slice_census.json'));
let bad = 0, tot = 0;
for (const row of census) {
  const s = row.s, X = row.X, prof = row.prof;
  const base = s % 2;
  for (let k = 0; k < prof.length; k++) {
    tot++;
    const want = prof[k] === '.' ? base : +prof[k];
    const got = d9claim(s, X, k + 1);
    if (got !== want) { bad++; console.log('CENSUS MISS', s, JSON.stringify(X), 'k=' + (k+1), 'want', want, 'got', got); }
  }
}
console.log('census: points=' + tot + ' bad=' + bad);

// ---- OOS incl. holdout ----
const spec = [[19, 24], [20, 24], [21, 24], [22, 24], [23, 24], [24, 20], [25, 8], [26, 8]];
let otot = 0, obad = 0, ofam = 0;
for (const [s, kMax] of spec) {
  for (const X of parts(s)) {
    ofam++;
    for (let k = 1; k <= kMax; k++) {
      otot++;
      const want = H(s + k, X, s - 9);
      const got = d9claim(s, X, k);
      if (got !== want) { obad++; console.log('OOS MISS', s, JSON.stringify(X), 'k=' + k, 'want', want, 'got', got); }
    }
  }
  process.stderr.write('s=' + s + ' done (bad=' + (bad + obad) + ')\n');
}
console.log('oos+holdout: families=' + ofam + ' points=' + otot + ' bad=' + obad);
if (bad + obad !== 0) { console.log('FAIL'); process.exit(1); }
console.log('ALL PASS');
