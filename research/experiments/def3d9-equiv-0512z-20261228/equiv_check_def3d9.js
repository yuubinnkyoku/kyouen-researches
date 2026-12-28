'use strict';
// Independent equivalence check (K3607): this lane's DEF3-D9 extraction
// (claims_def3d9.js, derived from raw census mining WITHOUT reading K3606)
// vs the K3606 canonical extraction (claims_def3d9_k3606.js,
// def3d9-law-v7-0500z-20261228, sha256 c45897b6...).
// Both laws are compared against the raw engine census, regenerated
// in-process. Usage: node equiv_check_def3d9.js SMIN SMAX
const { H } = require('./engine.js');
const mine = require('./claims_def3d9.js').def3d9claimFull;
const canon = require('./claims_def3d9_k3606.js').def3d9claim;
const SMIN = parseInt(process.argv[2], 10) || 12;
const SMAX = parseInt(process.argv[3], 10) || 24;
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0, diff = 0, badMine = 0, badCanon = 0;
const bads = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    tot++;
    const v = H(s - 3, X, s - 12);
    const pm = mine(s, X), pc = canon(s, X);
    if (pm !== pc) { diff++; if (bads.length < 10) bads.push('DIFF s=' + s + ' X=' + X.join(',') + ' mine=' + pm + ' canon=' + pc); }
    if (pm !== v) badMine++;
    if (pc !== v) badCanon++;
  }
}
console.log('DEF3-D9 equiv check: s=' + SMIN + '..' + SMAX + ' fams=' + tot +
  ' mine_bad=' + badMine + ' canon_bad=' + badCanon + ' mine_vs_canon_diff=' + diff);
bads.forEach(b => console.log('  ' + b));
process.exit((diff + badMine + badCanon) === 0 ? 0 : 1);
