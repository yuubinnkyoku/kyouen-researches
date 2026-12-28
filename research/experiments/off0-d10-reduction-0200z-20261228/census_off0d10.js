'use strict';
// OFF0-D10 census: H(s; X; s-10) for all partition families of s.
// Usage: node census_off0d10.js SMAX > out.json
const { H } = require('./engine.js');

function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}

function classify(X) {
  const r = X.filter(x => x === 1).length;
  if (r === X.length) return { cls: 'ones', r, Y: [] };
  const Y = X.filter(x => x !== 1);
  const mu = Y[Y.length - 1];
  const n2 = Y.filter(y => y === 2).length;
  const n3 = Y.filter(y => y === 3).length;
  if (Y.length === 1) return { cls: 'm1', r, Y };
  if (Y.every(y => y === 2)) return { cls: 'p2', r, Y };
  if (Y.every(y => y === 3)) return { cls: 'p3', r, Y };
  if (mu >= 5) return { cls: 'mu5', r, Y };
  if (mu === 4) return { cls: 'mu4', r, Y };
  if (mu === 3) return { cls: n3 === 1 ? 'mu3n1' : 'mu3R', r, Y };
  // mu === 2
  const R = Y.filter(y => y !== 2);
  if (R.length === 1) return { cls: 'mu2a', r, Y };
  if (R.length === 2) return { cls: 'mu2ab', r, Y };
  return { cls: 'mu2R3', r, Y };
}

const SMAX = parseInt(process.argv[2] || '24', 10);
const rows = [];
let n = 0;
for (let s = 1; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    const v = H(s, X, s - 10);
    const c = classify(X);
    rows.push({ s, X: X.join(','), v, cls: c.cls, r: c.r });
    n++;
  }
}
console.log(JSON.stringify(rows));
process.stderr.write('families=' + n + '\n');
