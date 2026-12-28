'use strict';
// OOS check of DEF4-D8 claim vs engine: H(s-4, X, s-12), s=SMIN..SMAX.
const { H } = require('./engine.js');
const { def4d8claim } = require('./claims_def4d8.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let n = 0, bad = 0; const badEx = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    const ev = H(s - 4, X, s - 12);
    const cv = def4d8claim(s, X);
    n++;
    if (ev !== cv) { bad++; if (badEx.length < 20) badEx.push(s + ':' + X.join(',') + ' engine=' + ev + ' claim=' + cv); }
  }
  console.error('s=' + s + ' done, cum n=' + n + ' bad=' + bad);
}
console.log('OOS s=' + SMIN + '..' + SMAX + ' n=' + n + ' bad=' + bad);
for (const e of badEx) console.log(e);
