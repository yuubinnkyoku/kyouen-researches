'use strict';
// Chunked far-OOS DEF3-D9 equivalence check (memory-bounded: fresh process
// per chunk). Usage: node equiv_faroos_def3d9.js <s> <chunkIndex> <chunkSize>
const { H } = require('./engine.js');
const mine = require('./claims_def3d9.js').def3d9claimFull;
const canon = require('./claims_def3d9_k3606.js').def3d9claim;
const s = parseInt(process.argv[2], 10);
const ci = parseInt(process.argv[3], 10);
const cs = parseInt(process.argv[4], 10);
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
let tot = 0, diff = 0, badMine = 0, badCanon = 0;
for (let i = lo; i < hi; i++) {
  const X = all[i];
  tot++;
  const v = H(s - 3, X, s - 12);
  if (mine(s, X) !== v) badMine++;
  if (canon(s, X) !== v) badCanon++;
  if (mine(s, X) !== canon(s, X)) diff++;
}
console.log('DEF3-D9 equiv far-OOS: s=' + s + ' chunk=' + ci + ' fams=' + tot +
  ' mine_bad=' + badMine + ' canon_bad=' + badCanon + ' diff=' + diff);
process.exit((diff + badMine + badCanon) === 0 ? 0 : 1);
