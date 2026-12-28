'use strict';
// Generic census dump: node census.js <kappa> <D> <SMIN> <SMAX>
// DEFk-D point: H(s-kappa, X, s-kappa-D), sum(X)=s, s>=kappa+D (z>=0).
const { H } = require('./engine.js');
const kap = parseInt(process.argv[2], 10), D = parseInt(process.argv[3], 10);
const SMIN = parseInt(process.argv[4], 10), SMAX = parseInt(process.argv[5], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) console.log(JSON.stringify({ s, X: X.join(','), v: H(s - kap, X, s - kap - D) }));
}
