'use strict';
// DEF1-D9 census dump: H(s-1, X, s-10) for all families of s=SMIN..SMAX.
// Usage: node census_def1d9.js SMIN SMAX > out.json
const { H } = require('./engine.js');
const SMIN = parseInt(process.argv[2] || '10', 10);
const SMAX = parseInt(process.argv[3] || '30', 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const rows = [];
let n = 0;
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    rows.push({ s, X: X.join(','), v: H(s - 1, X, s - 10) });
    n++;
  }
}
console.log(JSON.stringify(rows));
process.stderr.write('families=' + n + '\n');
