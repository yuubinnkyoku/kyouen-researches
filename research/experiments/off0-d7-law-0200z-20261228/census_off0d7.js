'use strict';
// OFF0-D7 census: H(s, X, s-7) for all families of s=1..SMAX (surplus 0, offset -7).
const { H } = require('./engine.js');
const SMAX = parseInt(process.argv[2] || '24', 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const rows = [];
for (let s = 1; s <= SMAX; s++) {
  for (const X of partitions(s)) rows.push({ s, X: X.join(','), v: H(s, X, s - 7) });
}
console.log(JSON.stringify(rows));
process.stderr.write('families=' + rows.length + '\n');
