'use strict';
// v1 vs v2 equivalence on the published envelope (no engine needed).
const { d8claim: v1 } = require('./claims_d8.js');
const { d8claim: v2 } = require('./claims_d8_v2.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
let bad = 0, c = 0;
const fails = [];
for (let s = 1; s <= 24; s++) {
  const KMAX = s <= 18 ? 30 : (s <= 23 ? 24 : 20);
  for (const X of parts(s)) for (let k = 1; k <= KMAX; k++) {
    const a = v1(s, X, k), b = v2(s, X, k);
    c++;
    if (a !== b) { bad++; if (fails.length < 60) fails.push({ s, X: X.join(','), k, a, b }); }
  }
}
console.log('regress checks=' + c + ' bad=' + bad);
for (const f of fails) console.log('  s=' + f.s + ' [' + f.X + '] k' + f.k + ' v1=' + f.a + ' v2=' + f.b);
