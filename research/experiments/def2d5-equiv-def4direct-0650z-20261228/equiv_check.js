'use strict';
// Two-lane equivalence check: engine vs my claim vs their claim.
// Usage: node equiv_check.js <kappa> <D> <myModule> <theirModule> <SMIN> <SMAX>
const { H } = require('./engine.js');
const kap = parseInt(process.argv[2], 10), D = parseInt(process.argv[3], 10);
const mine = require(process.argv[4]);
const theirs = require(process.argv[5]);
const myClaim = mine[Object.keys(mine).find(k => k.endsWith('claim'))];
const theirClaim = theirs[Object.keys(theirs).find(k => k.endsWith('claim'))];
const SMIN = parseInt(process.argv[6], 10), SMAX = parseInt(process.argv[7], 10);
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
    const v = H(s - kap, X, s - kap - D);
    const p1 = myClaim(s, X);
    const p2 = theirClaim(s, X);
    if (v !== p1) badMine++;
    if (v !== p2) badTheirs++;
    if (p1 !== p2) { disagree++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' engine=' + v + ' mine=' + p1 + ' theirs=' + p2); }
  }
}
console.log('EQUIV: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' badMine=' + badMine + ' badTheirs=' + badTheirs + ' claimDisagree=' + disagree);
bads.forEach(b => console.log('  ' + b));
process.exit((badMine + badTheirs + disagree) === 0 ? 0 : 1);
