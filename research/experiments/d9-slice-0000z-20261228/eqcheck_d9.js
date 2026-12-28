'use strict';
// eqcheck: dump JS d9claim over the full verified envelope for Python-port comparison.
const fs = require('fs');
const { d9claim } = require('./claims_d9slice.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const spec = [];
for (let s = 1; s <= 18; s++) spec.push([s, 30]);
spec.push([19,24],[20,24],[21,24],[22,24],[23,24],[24,20],[25,8],[26,8]);
const dump = {};
let n = 0;
for (const [s, kmax] of spec) {
  for (const X of parts(s)) {
    const key = s + '|' + JSON.stringify(X);
    const row = [];
    for (let k = 1; k <= kmax; k++) { row.push(d9claim(s, X, k)); n++; }
    dump[key] = row;
  }
}
fs.writeFileSync('d9claim_js_dump.json', JSON.stringify(dump));
console.log('dumped', Object.keys(dump).length, 'families', n, 'points');
