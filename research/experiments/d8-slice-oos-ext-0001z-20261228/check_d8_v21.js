'use strict';
// D8 claim checker: engine-direct, s=1..18 k=1..30 default, grouped mismatch report.
// Usage: node check_d8.js [sLo] [sHi] [KMAX]   (OOS example: node check_d8.js 19 23 24)
const { H } = require('./engine.js');
const { d8claim } = require('./claims_d8_v21.js');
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
    const exp = H(s + k, X, s - 8);
    const got = d8claim(s, X, k);
    if (got !== exp) { bad++; if (fails.length < 400) fails.push({ s, X: X.join(','), k, got, exp }); }
    c++;
  }
}
console.log('checks=' + c + ' bad=' + bad);
const byS = {};
for (const f of fails) { (byS[f.s] = byS[f.s] || []).push(f); }
const keys = Object.keys(byS).map(Number).sort((a, b) => a - b);
for (const s of keys) {
  console.log('--- s=' + s + ' (' + byS[s].length + ' mismatches) ---');
  const byX = {};
  for (const f of byS[s]) (byX[f.X] = byX[f.X] || []).push(f);
  const xs = Object.keys(byX);
  xs.sort();
  for (const x of xs) {
    const fs2 = byX[x];
    console.log('  [' + x + '] base=' + (s % 2) + ' mism: ' + fs2.map(f => 'k' + f.k + ':' + f.got + '!=' + f.exp).join(' '));
  }
}
