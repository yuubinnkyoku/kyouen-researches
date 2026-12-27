'use strict';
// OFF0-D8 claim checker: H(s; X; s-8) vs off0d8claim, s=1..24, all partitions.
const { H } = require('./engine.js');
const { off0d8claim } = require('./claims_d7.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const sHi = +(process.argv[2] || 24);
let bad = 0, c = 0;
const fails = [];
for (let s = 1; s <= sHi; s++) for (const X of parts(s)) {
  const exp = H(s, X, s - 8);
  const got = off0d8claim(s, X);
  if (got !== exp) { bad++; if (fails.length < 300) fails.push({ s, X: X.join(','), got, exp }); }
  c++;
}
console.log('checks=' + c + ' bad=' + bad);
const byS = {};
for (const f of fails) (byS[f.s] = byS[f.s] || []).push(f);
for (const s of Object.keys(byS).map(Number).sort((a, b) => a - b)) {
  console.log('--- s=' + s + ' (' + byS[s].length + ') ---');
  for (const f of byS[s].slice(0, 40)) console.log('  [' + f.X + '] got=' + f.got + ' exp=' + f.exp);
}
