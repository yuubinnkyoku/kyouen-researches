'use strict';
// Census dump of DEF3-D10 point values: H(s-3, X, s-13), sum(X)=s, s=SMIN..SMAX.
const { H } = require('./engine.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) console.log(JSON.stringify({ s, X: X.join(','), v: H(s - 3, X, s - 13) }));
}
