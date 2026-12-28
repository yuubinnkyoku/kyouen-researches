'use strict';
// Chunked far-OOS check: node faroos_chunk.js <kappa> <D> <claimModule> <s> <chunkIndex> <chunkSize>
const { H } = require('./engine.js');
const kap = parseInt(process.argv[2], 10), D = parseInt(process.argv[3], 10);
const claimMod = require(process.argv[4]);
const claim = claimMod[Object.keys(claimMod).find(k => k.endsWith('claim'))];
const s = parseInt(process.argv[5], 10);
const ci = parseInt(process.argv[6], 10), cs = parseInt(process.argv[7], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const all = partitions(s);
const lo = ci * cs, hi = Math.min(all.length, (ci + 1) * cs);
let tot = 0, bad = 0;
for (let i = lo; i < hi; i++) {
  const X = all[i];
  tot++;
  if (H(s - kap, X, s - kap - D) !== claim(s, X)) bad++;
}
console.log('far-OOS: s=' + s + ' chunk=' + ci + ' fams=' + tot + ' bad=' + bad);
process.exit(bad === 0 ? 0 : 1);
