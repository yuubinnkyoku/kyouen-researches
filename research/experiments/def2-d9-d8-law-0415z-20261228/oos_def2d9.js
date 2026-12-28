'use strict';
// OOS dump of DEF2-D9 point values: H(s-2, X, s-11), single s (memory-safe).
const { H } = require('./engine.js');
const S = parseInt(process.argv[2], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
for (const X of partitions(S)) console.log(JSON.stringify({ s: S, X: X.join(','), v: H(S - 2, X, S - 11) }));
