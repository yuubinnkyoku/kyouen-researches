'use strict';
// shape_d4.js — S4 cross-kappa D4 shape-universality check (0835z lane).
// Parametric shape law S4(s, X; P) for D4 points DEFk-D4 = H(s-k, X, s-k-4):
//   ones -> P(s)
//   m1:  m=2 -> 1 (singularity); else r=0 -> 0, r=1 -> 1, r>=2 -> P(s)
//   p2:  r=1 -> 1, else -> P(s)
//   mu>=3 (p3 / mu3 n1+R / mu4 / mu5 unified, five-class): r=0 -> 0, r=1 -> 1,
//        r>=2 -> P(s)
//   mu2 (min=2, mixed): r=1 -> 1, else -> P(s)
// Parity layer: P = par(s) if kappa odd, parp(s) if kappa even.
// Extracted by the K3629 merged-skeleton method: the DEF2-D4 canon (K3622,
// kappa=2, parp) and the DEF4-D4 law (this kit, kappa=4, parp) are
// branch-by-branch IDENTICAL including all constants, so the merged skeleton
// is the skeleton itself; the only kappa degree of freedom is the parity
// layer, set by kappa parity per the D5..D9 program (K3627/K3628/K3629).
// CLAIM, not a theorem; envelope s<=30 per kappa.
// Usage: node shape_d4.js <kappa> [<kappa> ...]   (default: 1..15)
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function s4(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return P(s);                    // ones
  if (Y.length === 1) {                               // m1
    const m = Y[0];
    if (m === 2) return 1;                            // m=2 singularity
    if (r === 0) return 0;
    if (r === 1) return 1;
    return P(s);                                      // r >= 2
  }
  if (Y.every(y => y === 2)) {                        // p2
    return r === 1 ? 1 : P(s);
  }
  const mu = Y[Y.length - 1];
  if (mu >= 3) {                                      // p3/mu3/mu4/mu5 unified
    return r === 0 ? 0 : (r === 1 ? 1 : P(s));
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  return r === 1 ? 1 : P(s);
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
  const smin = kap + 4;
  let tot = 0, bad = 0, first = null;
  for (let s = smin; s <= SMAX; s++) {
    for (const X of partitions(s)) {
      tot++;
      const v = H(s - kap, X, s - kap - 4);
      if (v !== s4(s, X, P)) {
        bad++;
        if (!first) first = 's=' + s + ' X=' + X.join(',') + ' v=' + v + ' shape=' + s4(s, X, P);
      }
    }
  }
  console.log('S4 shape DEF' + kap + '-D4 (P=' + (kap % 2 === 1 ? 'par' : 'parp') + '): s=' + smin + '..' + SMAX + ' fams=' + tot + ' bad=' + bad + (first ? ' first: ' + first : ''));
  coreBad += bad;
}
process.exit(coreBad === 0 ? 0 : 1);
