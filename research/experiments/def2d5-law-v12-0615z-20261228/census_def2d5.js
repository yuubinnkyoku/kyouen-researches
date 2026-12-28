'use strict';
// Census dump of DEF2-D5 point values: H(s-2, X, s-7), sum(X)=s, s=SMIN..SMAX.
// d=5, k=2: R=s-2, z=R-5=s-7. Domain s>=7 (z>=0).
// Output JSON lines: {s, X, v}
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
  for (const X of partitions(s)) console.log(JSON.stringify({ s, X: X.join(','), v: H(s - 2, X, s - 7) }));
}
