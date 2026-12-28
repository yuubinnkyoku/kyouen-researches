'use strict';
// v2.1 vs v2.2 envelope equivalence: s=1..18 k<=30, s=19..23 k<=24, s=24 k<=20
const { d8claim: v21 } = require('./claims_d8_v21.js');
const { d8claim: v22 } = require('./claims_d8_v22.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
let bad = 0, c = 0; const diffs = [];
const zones = [[1, 18, 30], [19, 23, 24], [24, 24, 20]];
for (const [lo, hi, km] of zones) for (let s = lo; s <= hi; s++) for (const X of parts(s))
  for (let k = 1; k <= km; k++) { c++; if (v21(s, X, k) !== v22(s, X, k)) { bad++; if (diffs.length < 20) diffs.push(s + '|' + X.join(',') + '|k' + k); } }
console.log('points=' + c + ' diffs=' + bad);
diffs.forEach(d => console.log('DIFF ' + d));
