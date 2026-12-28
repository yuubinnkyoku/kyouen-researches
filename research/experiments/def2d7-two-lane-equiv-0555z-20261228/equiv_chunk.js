'use strict';
// equiv_chunk.js — two-lane DEF2-D7 equivalence over far-OOS partitions[lo..hi) of s.
const { H } = require('./engine.js');
const { def2d7claim: mine } = require('./claims_def2d7_mine.js');
const { def2d7claim: theirs } = require('./claims_def2d7_k3609.js');
const s = parseInt(process.argv[2], 10), lo = parseInt(process.argv[3], 10), hi = parseInt(process.argv[4], 10);
function partitions(n) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(n, n, []);
  return fams;
}
const fams = partitions(s);
let n = 0, disagree = 0, badMine = 0, badTheirs = 0;
const ex = [];
for (let i = lo; i < hi && i < fams.length; i++) {
  const X = fams[i];
  const mv = mine(s, X), tv = theirs(s, X), ev = H(s - 2, X, s - 9);
  n++;
  if (mv !== tv) { disagree++; if (ex.length < 5) ex.push(s + ':' + X.join(',') + ' mine=' + mv + ' theirs=' + tv); }
  if (mv !== ev) badMine++;
  if (tv !== ev) badTheirs++;
}
console.log('EQUIV-CHUNK s=' + s + ' [' + lo + ',' + Math.min(hi, fams.length) + ') n=' + n + ' claimDisagree=' + disagree + ' badMine=' + badMine + ' badTheirs=' + badTheirs);
for (const e of ex) console.log(e);
