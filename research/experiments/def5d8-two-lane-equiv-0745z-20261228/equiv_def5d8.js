'use strict';
// Three-way equivalence: my def5d8claim (independent extraction, 0745z lane)
// vs K3623 canonical def5d8claim (0740z lane) vs pinned engine H(s-5,X,s-13).
// Usage: node equiv_def5d8.js SMIN SMAX
const { H } = require('./engine.js');
const { def5d8claim } = require('./claims_def5d8.js');          // mine
const canon = require('./canon_claims_def5d8.js');
const canonClaim = canon[Object.keys(canon).find(k => k.endsWith('claim'))];
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0, badMine = 0, badTheirs = 0, disagree = 0;
const bads = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    tot++;
    const e = H(s - 5, X, s - 13);
    const m = def5d8claim(s, X);
    const t = canonClaim(s, X);
    if (m !== e) badMine++;
    if (t !== e) badTheirs++;
    if (m !== t) { disagree++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' mine=' + m + ' canon=' + t + ' eng=' + e); }
  }
}
console.log('DEF5-D8 equiv: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' badMine=' + badMine + ' badTheirs=' + badTheirs + ' disagree=' + disagree);
bads.forEach(b => console.log('  ' + b));
process.exit((badMine + badTheirs + disagree) === 0 ? 0 : 1);
