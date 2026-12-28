'use strict';
// shape_d6.js — V25 cross-kappa D6 shape-universality check.
// Parametric shape law S6(s, X; P) for D6 points DEFk-D6 = H(s-k, X, s-k-6):
//   ones -> P(s)                                (default layer restored at D6)
//   m1:  m=2 -> 0; m>=3: r=0 -> 0, r=1 -> 1, r=2 -> 0, r>=3 -> P(s)
//        (m=3 is NOT a singularity at D6; the m=3 -> 1 singularity is D7-specific)
//   p2:  r=2 -> 0 (kappa-INDEPENDENT exception, stays 0 for both parities;
//        consistent with kappa=4 law since s=2j+2 is even there, parp=0);
//        else -> P(s)
//   p3:  r=1 -> 1, r=2 -> 0, else -> P(s)
//   mu4/mu5 (unified): r=0 -> 0, r=1 -> 1, r=2 -> 0, r>=3 -> P(s)
//   mu3 (n1/R unified): r=1 -> 1, r=2 -> 0, else -> P(s)
//   mu2: r=1 -> P(s), r=2 -> 0, r>=3 -> P(s); r=0: j=1 -> 1,
//        R=[3] -> 1, else -> P(s)
// Parity layer: P = par(s) if kappa odd, parp(s) if kappa even.
// Derived from DEF4-D6 (K3617-line, kappa=4) skeleton with P-substitution and
// the kappa-independent p2 r=2 -> 0 exception; verified kappa=2..12 here.
// CLAIM, not a theorem; envelope s<=24 per kappa.
// Usage: node shape_d6.js <kappa> [<kappa> ...]   (default: 2..12)
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function s6(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return P(s);                    // ones
  if (Y.length === 1) {                               // m1
    const m = Y[0];
    if (m === 2) return 0;
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);                                      // r >= 3
  }
  if (Y.every(y => y === 2)) {                        // p2
    if (r === 2) return 0;                            // kappa-independent
    return P(s);
  }
  if (Y.every(y => y === 3)) {                        // p3
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (mu >= 4) {                                      // mu4/mu5 unified
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  if (mu === 3) {                                     // mu3 unified
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 1) return P(s);
  if (r === 2) return 0;
  if (r >= 3) return P(s);
  // r === 0
  if (j === 1) return 1;
  if (R.length === 1 && R[0] === 3) return 1;          // R=[3] exception
  return P(s);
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
  const smin = kap + 6;
  let tot = 0, bad = 0, first = null;
  for (let s = smin; s <= SMAX; s++) {
    for (const X of partitions(s)) {
      tot++;
      const v = H(s - kap, X, s - kap - 6);
      if (v !== s6(s, X, P)) {
        bad++;
        if (!first) first = 's=' + s + ' X=' + X.join(',') + ' v=' + v + ' shape=' + s6(s, X, P);
      }
    }
  }
  console.log('V25 shape DEF' + kap + '-D6 (P=' + (kap % 2 === 1 ? 'par' : 'parp') + '): s=' + smin + '..' + SMAX + ' fams=' + tot + ' bad=' + bad + (first ? ' first: ' + first : ''));
  coreBad += bad;
}
process.exit(coreBad === 0 ? 0 : 1);
