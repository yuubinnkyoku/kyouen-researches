'use strict';
// Three-way equivalence: my def3d7claim vs K3615 canonical def3d7claim vs
// pinned engine, over all families s=SMIN..SMAX. Counts:
//   n, disagree (mine != canon), badMine (mine != engine), badCanon (canon != engine).
const { H } = require('./engine.js');
const { def3d7claim: mine } = require('./claims_def3d7.js');
const { def3d7claim: canon } = require('./claims_def3d7_canon.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let n = 0, disagree = 0, badMine = 0, badCanon = 0;
const exD = [], exM = [], exC = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    const ev = H(s - 3, X, s - 10);
    const mv = mine(s, X);
    const cv = canon(s, X);
    n++;
    if (mv !== cv) { disagree++; if (exD.length < 10) exD.push(s + ':' + X.join(',') + ' mine=' + mv + ' canon=' + cv); }
    if (mv !== ev) { badMine++; if (exM.length < 10) exM.push(s + ':' + X.join(',') + ' engine=' + ev + ' mine=' + mv); }
    if (cv !== ev) { badCanon++; if (exC.length < 10) exC.push(s + ':' + X.join(',') + ' engine=' + ev + ' canon=' + cv); }
  }
  console.error('s=' + s + ' cum=' + n + ' disagree=' + disagree + ' badMine=' + badMine + ' badCanon=' + badCanon);
}
console.log('THREEWAY s=' + SMIN + '..' + SMAX + ' n=' + n + ' disagree=' + disagree + ' badMine=' + badMine + ' badCanon=' + badCanon);
for (const e of exD) console.log('D ' + e);
for (const e of exM) console.log('M ' + e);
for (const e of exC) console.log('C ' + e);
