'use strict';
// shape_d5.js — V24 cross-kappa D5 shape-universality check.
// Parametric shape law S5(s, X; P) for D5 points DEFk-D5 = H(s-k, X, s-k-5):
//   ones -> 1                                  (default-1 layer at D5)
//   m1:  r=1 -> 0; m=3 -> P(s); else -> 1       (r=0 -> 1, m=2/m>=4 -> 1)
//   p2:  r=0 -> 0 (kappa-INDEPENDENT exception, stays 0 for both parities);
//        r=1 -> P(s); j=2 -> P(s); j>=3 -> 1
//   mu>=3 unified (p3 / mu3 / mu4 / mu5): r=1 -> 0; else -> 1
//   mu2: r<=1 -> P(s); r>=2 -> 1
// Parity layer: P = par(s) if kappa odd, parp(s) if kappa even.
// Derived from DEF4-D5 (K3625, kappa=4) skeleton with P-substitution and the
// kappa-independent p2 r=0 -> 0 exception; verified kappa=2..12 here.
// CLAIM, not a theorem; envelope s<=24 per kappa.
// Usage: node shape_d5.js <kappa> [<kappa> ...]   (default: 2..12)
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function s5(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                       // ones
  if (Y.length === 1) {                               // m1
    if (r === 1) return 0;
    if (Y[0] === 3) return P(s);
    return 1;
  }
  if (Y.every(y => y === 2)) {                        // p2
    if (r === 0) return 0;                            // kappa-independent
    if (r === 1) return P(s);
    if (Y.length === 2) return P(s);                  // j=2
    return 1;                                         // j >= 3
  }
  const mu = Y[Y.length - 1];
  if (mu >= 3) {                                      // p3/mu3/mu4/mu5 unified
    if (r === 1) return 0;
    return 1;
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r <= 1) return P(s);
  return 1;                                           // r >= 2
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
const list = kaps.length ? kaps : [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
const SMAX = parseInt(process.env.SMAX ? process.env.SMAX : '24', 10);
let coreBad = 0;
for (const kap of list) {
  const P = kap % 2 === 1 ? par : parp;
  const smin = kap + 5;
  let tot = 0, bad = 0, first = null;
  for (let s = smin; s <= SMAX; s++) {
    for (const X of partitions(s)) {
      tot++;
      const v = H(s - kap, X, s - kap - 5);
      if (v !== s5(s, X, P)) {
        bad++;
        if (!first) first = 's=' + s + ' X=' + X.join(',') + ' v=' + v + ' shape=' + s5(s, X, P);
      }
    }
  }
  console.log('V24 shape DEF' + kap + '-D5 (P=' + (kap % 2 === 1 ? 'par' : 'parp') + '): s=' + smin + '..' + SMAX + ' fams=' + tot + ' bad=' + bad + (first ? ' first: ' + first : ''));
  coreBad += bad;
}
process.exit(coreBad === 0 ? 0 : 1);
