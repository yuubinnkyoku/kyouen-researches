'use strict';
// equiv_chunk.js — far-range three-way equivalence in fresh node per chunk.
// Usage: node equiv_chunk.js SMIN SMAX CHUNK  (partitions of s in [SMIN,SMAX], CHUNK families per run)
const { H } = require('./engine.js');
const { def5d7claim: mine } = require('./claims_def5d7.js');
const { def5d7claim: canon } = require('./canon_claims_def5d7.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10), CHUNK = parseInt(process.argv[4], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0, dMC = 0, dME = 0, dCE = 0;
outer:
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    tot++;
    const e = H(s - 5, X, s - 12);
    const m = mine(s, X);
    const c = canon(s, X);
    if (m !== c) dMC++;
    if (m !== e) dME++;
    if (c !== e) dCE++;
    if (tot >= CHUNK) break outer;
  }
}
console.log('EQUIV-FAR def5d7: s>=' + SMIN + ' fams=' + tot + ' mineVsCanon=' + dMC + ' mineVsEngine=' + dME + ' canonVsEngine=' + dCE);
process.exit((dMC + dME + dCE) === 0 ? 0 : 1);
