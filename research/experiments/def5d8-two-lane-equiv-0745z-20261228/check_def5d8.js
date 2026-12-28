'use strict';
// Census/OOS check: def5d8claim vs engine over s range.
// Usage: node check_def5d8.js SMIN SMAX
const { H } = require('./engine.js');
const { def5d8claim } = require('./claims_def5d8.js');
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
    const v = def5d8claim(s, X), e = H(s - 5, X, s - 13);
    if (v !== e) { bad++; if (bads.length < 10) bads.push('s=' + s + ' X=' + X.join(',') + ' claim=' + v + ' eng=' + e); }
  }
}
console.log('DEF5-D8 check: s=' + SMIN + '..' + SMAX + ' fams=' + tot + ' bad=' + bad);
bads.forEach(b => console.log('  ' + b));
process.exit(bad === 0 ? 0 : 1);
