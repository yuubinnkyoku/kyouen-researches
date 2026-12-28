'use strict';
// equiv_def5d7.js — DEF5-D7 two-lane independent extraction equivalence, three-way:
//   this lane's claims_def5d7.js (0745z, extracted independently of K3626)
//   vs K3626 canon claims_def5d7.js (0835z lane, commit 5625ced8)
//   vs pinned engine H(s-5, X, s-12).
// Usage: node equiv_def5d7.js SMIN SMAX   (in-process, all partitions of each s)
const { H } = require('./engine.js');
const { def5d7claim: mine } = require('./claims_def5d7.js');
const { def5d7claim: canon } = require('./canon_claims_def5d7.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0, dMC = 0, dME = 0, dCE = 0;
const bads = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    tot++;
    const e = H(s - 5, X, s - 12);
    const m = mine(s, X);
    const c = canon(s, X);
    if (m !== c) { dMC++; if (bads.length < 5) bads.push('s=' + s + ' X=' + X.join(',') + ' mine=' + m + ' canon=' + c); }
    if (m !== e) { dME++; if (bads.length < 5) bads.push('s=' + s + ' X=' + X.join(',') + ' mine=' + m + ' engine=' + e); }
    if (c !== e) { dCE++; if (bads.length < 5) bads.push('s=' + s + ' X=' + X.join(',') + ' canon=' + c + ' engine=' + e); }
  }
}
console.log('EQUIV def5d7: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' mineVsCanon=' + dMC + ' mineVsEngine=' + dME + ' canonVsEngine=' + dCE);
bads.forEach(b => console.log('  ' + b));
process.exit((dMC + dME + dCE) === 0 ? 0 : 1);
