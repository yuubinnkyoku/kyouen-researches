'use strict';
// DEF1-D7 census: H(s-1, X, s-8) for all families of s=SMIN..SMAX (deficit-1, offset -7).
const { H } = require('./engine.js');
const SMIN = parseInt(process.argv[2] || '11', 10);
const SMAX = parseInt(process.argv[3] || '30', 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, [], fams);
  return fams;
}
const rows = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) rows.push({ s, X: X.join(','), v: H(s - 1, X, s - 8) });
}
console.log(JSON.stringify(rows));
process.stderr.write('families=' + rows.length + '\n');
