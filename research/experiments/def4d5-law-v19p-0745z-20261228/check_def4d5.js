'use strict';
// Census/OOS check: def4d5claim vs engine over s range.
// Usage: node check_def4d5.js SMIN SMAX
const { H } = require('./engine.js');
const { def4d5claim } = require('./claims_def4d5.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let tot = 0, bad = 0;
const bads = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    tot++;
    const v = def4d5claim(s, X), e = H(s - 4, X, s - 9);
    if (v !== e) { bad++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' claim=' + v + ' eng=' + e); }
  }
}
console.log('DEF4-D5 check: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' bad=' + bad);
bads.forEach(b => console.log('  ' + b));
process.exit(bad === 0 ? 0 : 1);
