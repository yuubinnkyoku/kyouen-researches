'use strict';
// equiv_check.js — two-lane equivalence of DEF2-D7 claims (0536z lane vs
// 0545z lane K3609). Compares claim-vs-claim and both-vs-engine over the
// census dump (s=9..24) and live OOS ranges (s=25..30).
const fs = require('fs');
const { H } = require('./engine.js');
const { def2d7claim: mine } = require('./claims_def2d7_mine.js');
const { def2d7claim: theirs } = require('./claims_def2d7_k3609.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let n = 0, disagree = 0, badMine = 0, badTheirs = 0;
const exD = [], exM = [], exT = [];
if (SMIN <= 24) {
  const lines = fs.readFileSync('/tmp/cens_d2d7_9_24.jsonl', 'utf8').trim().split('\n');
  for (const ln of lines) {
    const o = JSON.parse(ln);
    if (!(SMIN <= o.s && o.s <= Math.min(SMAX, 24))) continue;
    const X = o.X.split(',').map(Number);
    const mv = mine(o.s, X), tv = theirs(o.s, X);
    n++;
    if (mv !== tv) { disagree++; if (exD.length < 5) exD.push(o.s + ':' + o.X + ' mine=' + mv + ' theirs=' + tv); }
    if (mv !== o.v) { badMine++; if (exM.length < 5) exM.push(o.s + ':' + o.X); }
    if (tv !== o.v) { badTheirs++; if (exT.length < 5) exT.push(o.s + ':' + o.X); }
  }
}
for (let s = Math.max(SMIN, 25); s <= SMAX; s++) {
  for (const X of partitions(s)) {
    const mv = mine(s, X), tv = theirs(s, X), ev = H(s - 2, X, s - 9);
    n++;
    if (mv !== tv) { disagree++; if (exD.length < 5) exD.push(s + ':' + X.join(',') + ' mine=' + mv + ' theirs=' + tv); }
    if (mv !== ev) { badMine++; if (exM.length < 5) exM.push(s + ':' + X.join(',')); }
    if (tv !== ev) { badTheirs++; if (exT.length < 5) exT.push(s + ':' + X.join(',')); }
  }
}
console.log('EQUIV s=' + SMIN + '..' + SMAX + ' n=' + n + ' claimDisagree=' + disagree + ' badMine=' + badMine + ' badTheirs=' + badTheirs);
for (const e of exD.concat(exM).concat(exT).slice(0, 10)) console.log('  ' + e);
