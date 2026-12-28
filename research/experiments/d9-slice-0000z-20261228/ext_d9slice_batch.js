'use strict';
// Batched D9 stabilization check: node ext_d9slice_batch.js S FLO FHI
// checks families of parts(S) indexed [FLO, FHI) at k=31..60 in a fresh process.
const { H } = require('./engine.js');
const { d9claim } = require('./claims_d9slice.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const S = +process.argv[2], FLO = +process.argv[3], FHI = +process.argv[4];
const fams = parts(S);
let tot = 0, bad = 0;
const lines = [];
for (let i = FLO; i < FHI && i < fams.length; i++) {
  const X = fams[i];
  let mism = [];
  for (let k = 31; k <= 60; k++) {
    const v = H(S + k, X, S - 9);
    const p = d9claim(S, X, k);
    tot++;
    if (v !== p) { bad++; mism.push(k + ':p' + p + '!=e' + v); }
  }
  if (mism.length) lines.push('[' + X.join(',') + '] s=' + S + '  ' + mism.join(' '));
}
console.log(JSON.stringify({ S, FLO, FHI: Math.min(FHI, fams.length), tot, bad, lines }));
