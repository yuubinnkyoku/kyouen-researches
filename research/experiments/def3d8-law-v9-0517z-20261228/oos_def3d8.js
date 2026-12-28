'use strict';
// OOS check of DEF3-D8 claim vs engine, s=25..30 (fresh process per range to avoid OOM).
const { H } = require('./engine.js');
const { def3d8claim } = require('./claims_def3d8.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let bad = 0, n = 0;
const badex = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    const v = def3d8claim(s, X);
    const e = H(s - 3, X, s - 11);
    n++;
    if (v !== e) { bad++; if (badex.length < 10) badex.push(s + ' ' + X.join(',') + ' eng=' + e + ' claim=' + v); }
  }
}
console.log('s=' + SMIN + '..' + SMAX + ' n=' + n + ' bad=' + bad);
for (const b of badex) console.log('  ' + b);
