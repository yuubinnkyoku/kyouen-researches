'use strict';
// Chunked 3-way far-OOS equivalence: engine vs mine vs theirs.
const { H } = require('./engine.js');
const kap = parseInt(process.argv[2], 10), D = parseInt(process.argv[3], 10);
const mine = require(process.argv[4]);
const theirs = require(process.argv[5]);
const myClaim = mine[Object.keys(mine).find(k => k.endsWith('claim'))];
const theirClaim = theirs[Object.keys(theirs).find(k => k.endsWith('claim'))];
const s = parseInt(process.argv[6], 10);
const ci = parseInt(process.argv[7], 10), cs = parseInt(process.argv[8], 10);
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
  const v = H(s - kap, X, s - kap - D);
  const p1 = myClaim(s, X);
  const p2 = theirClaim(s, X);
  if (v !== p1) badMine++;
  if (v !== p2) badTheirs++;
  if (p1 !== p2) disagree++;
}
console.log('EQUIV far-OOS: s=' + s + ' chunk=' + ci + ' fams=' + tot + ' badMine=' + badMine + ' badTheirs=' + badTheirs + ' disagree=' + disagree);
process.exit((badMine + badTheirs + disagree) === 0 ? 0 : 1);
