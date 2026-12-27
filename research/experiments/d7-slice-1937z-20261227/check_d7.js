'use strict';
// D7 claim checker: census s=1..18 k=1..30, grouped mismatch report.
const { H } = require('./engine.js');
const { d7claim } = require('./claims_d7.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const sLo = +(process.argv[2] || 1), sHi = +(process.argv[3] || 18), KMAX = +(process.argv[4] || 30);
let bad = 0, c = 0;
const fails = [];
for (let s = sLo; s <= sHi; s++) for (const X of parts(s)) {
  for (let k = 1; k <= KMAX; k++) {
    const exp = H(s + k, X, s - 7);
    const got = d7claim(s, X, k);
    if (got !== exp) { bad++; if (fails.length < 400) fails.push({ s, X: X.join(','), k, got, exp }); }
    c++;
  }
}
console.log('checks=' + c + ' bad=' + bad);
const byS = {};
for (const f of fails) { (byS[f.s] = byS[f.s] || []).push(f); }
for (const s of Object.keys(byS).map(Number).sort((a, b) => a - b)) {
  console.log('--- s=' + s + ' (' + byS[s].length + ' mismatches) ---');
  const byX = {};
  for (const f of byS[s]) (byX[f.X] = byX[f.X] || []).push(f);
  for (const xs of Object.keys(byX)) {
    const fs = byX[xs];
    console.log('  [' + xs + '] base=' + (s % 2) + ' mism: ' + fs.map(f => 'k' + f.k + ':' + f.got + '!=' + f.exp).join(' '));
  }
}
