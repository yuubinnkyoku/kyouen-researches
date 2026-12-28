'use strict';
// shape_d3.js — S3 cross-kappa D3 shape-universality check (0835z lane).
// Parametric shape law S3(s, X; P) for D3 points DEFk-D3 = H(s-k, X, s-k-3),
// generalizing the DEF5-D3 complete-collapse law (this kit, kappa=5):
//   ones (r = s)     -> 0   (kappa-independent constant)
//   non-ones, r = 0  -> 1   (kappa-independent constant, all classes)
//   non-ones, r >= 1 -> P(s)
// Parity layer: P = par(s) if kappa odd, parp(s) if kappa even.
// The DEF5-D3 law is the kappa=5 instance with P=par. The constants 0/1 are
// probed for kappa-independence by the census itself (kappa=1..15, s<=30):
// any deviation appears as bad rows with their families listed.
// CLAIM, not a theorem; envelope s<=30 per kappa.
// Usage: node shape_d3.js <kappa> [<kappa> ...]   (default: 1..15)
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function s3(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                       // ones -> 0
  if (r === 0) return 1;                              // no 1s -> 1
  return P(s);                                        // r >= 1
}
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const kaps = process.argv.slice(2).map(Number).filter(k => k >= 1);
const list = kaps.length ? kaps : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15];
const SMAX = parseInt(process.env.SMAX ? process.env.SMAX : '30', 10);
let coreBad = 0;
for (const kap of list) {
  const P = kap % 2 === 1 ? par : parp;
  const smin = kap + 3;
  let tot = 0, bad = 0, first = null, allBad = [];
  for (let s = smin; s <= SMAX; s++) {
    for (const X of partitions(s)) {
      tot++;
      const v = H(s - kap, X, s - kap - 3);
      if (v !== s3(s, X, P)) {
        bad++;
        if (allBad.length < 30) allBad.push('s=' + s + ' X=' + X.join(',') + ' v=' + v + ' shape=' + s3(s, X, P));
        if (!first) first = allBad[allBad.length - 1];
      }
    }
  }
  console.log('S3 shape DEF' + kap + '-D3 (P=' + (kap % 2 === 1 ? 'par' : 'parp') + '): s=' + smin + '..' + SMAX + ' fams=' + tot + ' bad=' + bad);
  allBad.forEach(e => console.log('  ' + e));
  coreBad += bad;
}
process.exit(coreBad === 0 ? 0 : 1);
