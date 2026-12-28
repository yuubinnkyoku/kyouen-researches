'use strict';
// OOS check of DEF3-D10 claim vs engine: H(s-3, X, s-13), s=SMIN..SMAX.
const { H } = require('./engine.js');
const { def3d10claim } = require('./claims_def3d10.js');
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
for (let S = SMIN; S <= SMAX; S++) {
  for (const X of partitions(S)) {
    tot++;
    if (def3d10claim(S, X) !== H(S - 3, X, S - 13)) {
      bad++;
      if (bad <= 10) console.log('BAD s=' + S + ' ' + X.join(','));
    }
  }
}
console.log('oos_def3d10 s=' + SMIN + '..' + SMAX + ': tot=' + tot + ' bad=' + bad);
