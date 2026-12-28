'use strict';
// Three-way equivalence chunk: chunk #k (1500 families) of s. Fresh process per chunk.
const { H } = require('./engine.js');
const { def3d7claim: mine } = require('./claims_def3d7.js');
const { def3d7claim: canon } = require('./claims_def3d7_canon.js');
const s = parseInt(process.argv[2], 10), k = parseInt(process.argv[3], 10);
function partitions(n) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(n, n, []);
  return fams;
}
const fams = partitions(s);
const lo = k * 1500, hi = Math.min(lo + 1500, fams.length);
let n = 0, disagree = 0, badMine = 0, badCanon = 0;
for (let i = lo; i < hi; i++) {
  const X = fams[i];
  const ev = H(s - 3, X, s - 10);
  const mv = mine(s, X);
  const cv = canon(s, X);
  n++;
  if (mv !== cv) disagree++;
  if (mv !== ev) badMine++;
  if (cv !== ev) badCanon++;
}
console.log('TW_CHUNK s=' + s + ' [' + lo + ',' + hi + ') n=' + n + ' disagree=' + disagree + ' badMine=' + badMine + ' badCanon=' + badCanon + (hi >= fams.length ? ' END' : ''));
