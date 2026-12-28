'use strict';
// Direct independent verification of parallel-lane laws K3613 (DEF4-D8) and K3614 (DEF4-D9):
// claim vs raw engine over ALL partition families in s-range, incl. OOS s>24.
// Usage: node direct_check_def4.js SMIN SMAX
const { H } = require('./engine.js');
const { def4d8claim } = require('./claims_def4d8.js');
const { def4d9claim } = require('./claims_def4d9.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot8 = 0, bad8 = 0, tot9 = 0, bad9 = 0;
const bads = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    if (s >= 12) {
      tot8++;
      const v = def4d8claim(s, X), e = H(s - 4, X, s - 12);
      if (v !== e) { bad8++; if (bads.length < 10) bads.push('D8 s=' + s + ' X=' + X.join(',') + ' claim=' + v + ' eng=' + e); }
    }
    if (s >= 13) {
      tot9++;
      const v = def4d9claim(s, X), e = H(s - 4, X, s - 13);
      if (v !== e) { bad9++; if (bads.length < 10) bads.push('D9 s=' + s + ' X=' + X.join(',') + ' claim=' + v + ' eng=' + e); }
    }
  }
}
console.log('direct DEF4-D8 (K3613): s=' + Math.max(SMIN,12) + '..' + SMAX + ' fams=' + tot8 + ' bad=' + bad8);
console.log('direct DEF4-D9 (K3614): s=' + Math.max(SMIN,13) + '..' + SMAX + ' fams=' + tot9 + ' bad=' + bad9);
bads.forEach(b => console.log('  ' + b));
process.exit((bad8 + bad9) === 0 ? 0 : 1);
