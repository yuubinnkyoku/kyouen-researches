'use strict';
// DEF1-D9 census: H(s-1, X, s-10) for all families of s=11..SMAX (sum(X)=s, surplus 1, offset -9).
const { H } = require('./engine.js');
const SMAX = parseInt(process.argv[2] || '30', 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const rows = [];
for (let s = 11; s <= SMAX; s++) {
  for (const X of partitions(s)) rows.push({ s, X: X.join(','), v: H(s - 1, X, s - 10) });
}
console.log(JSON.stringify(rows));
process.stderr.write('families=' + rows.length + '\n');
