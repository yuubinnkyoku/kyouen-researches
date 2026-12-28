'use strict';
// Chunked far-OOS three-way equivalence: node equiv_chunk.js <s> <chunkIndex> <chunkSize>
const { H } = require('./engine.js');
const { def5d8claim } = require('./claims_def5d8.js');
const canon = require('./canon_claims_def5d8.js');
const canonClaim = canon[Object.keys(canon).find(k => k.endsWith('claim'))];
const s = parseInt(process.argv[2], 10);
const ci = parseInt(process.argv[3], 10), cs = parseInt(process.argv[4], 10);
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
let tot = 0, badMine = 0, badTheirs = 0, disagree = 0;
for (let i = lo; i < hi; i++) {
  const X = all[i];
  tot++;
  const e = H(s - 5, X, s - 13);
  if (def5d8claim(s, X) !== e) badMine++;
  if (canonClaim(s, X) !== e) badTheirs++;
  if (def5d8claim(s, X) !== canonClaim(s, X)) disagree++;
}
console.log('far-OOS equiv: s=' + s + ' chunk=' + ci + ' fams=' + tot + ' badMine=' + badMine + ' badTheirs=' + badTheirs + ' disagree=' + disagree);
process.exit((badMine + badTheirs + disagree) === 0 ? 0 : 1);
