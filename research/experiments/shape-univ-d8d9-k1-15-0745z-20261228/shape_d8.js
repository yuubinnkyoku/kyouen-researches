'use strict';
// shape_d8.js — V26 cross-kappa D8 shape-universality check.
// Parametric shape law S8(s, X; P) for D8 points DEFk-D8 = H(s-k, X, s-k-8),
// merged from the published DEF3-D8 (kappa=3, P=par; def4d8 kit) and
// DEF4-D8 (kappa=4, P=parp; def4d8 kit) laws by P-substitution, with the
// kappa-independent constants identified from the kappa=3/kappa=4 pair:
//   def(r) = r%2 for r<4, P(s) for r>=4
//   ones -> def(r)
//   m1:  m=2 -> 1; else def(r)
//   p2:  r=0 -> 0 (kappa-indep, parp-coincidence at even kappa);
//        r=3 -> 1 (kappa-indep); else P(s)
//   p3:  r=2 -> 0, r=3 -> 1, else P(s)
//   mu5: def(r)
//   mu4: r=1 -> 1, r=3 -> 1, r=2 -> 0, else P(s)  (r=0, r>=4)
//   mu3n1 (n3=1): r=0 -> 1, r=1 -> P(s), r=2 -> 0, r=3 -> 1, r>=4 -> P(s)
//   mu3R (n3>=2, R = non-3 parts): r=0: R=[4] -> 1, else P(s);
//        r=1 -> P(s), r=2 -> 0, r=3 -> 1, r>=4 -> P(s)
//   mu2 (R = non-2 parts, j = #2s, mn = min(R), sumR = sum(R)):
//        r=0: j=1: mn=3 -> P(s), else 1; j>=2: sumR = 2|R|+3 (tight) -> P(s),
//             else 0
//        r=1: j=1 -> 0; j>=2: R=[3] -> 0 (kappa-indep), else P(s)
//        r=2 -> P(s); r=3 -> 1; r>=4 -> P(s)
// Parity layer: P = par(s) if kappa odd, parp(s) if kappa even.
// CLAIM, not a theorem; envelope s<=SMAX per kappa.
// Usage: node shape_d8.js <kappa> [...]   (default 2..12; SMAX env, default 24)
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function s8(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const def = r < 4 ? (r % 2) : P(s);
  if (Y.length === 0) return def;                       // ones
  if (Y.length === 1) {                                 // m1
    if (Y[0] === 2) return 1;
    return def;
  }
  if (Y.every(y => y === 2)) {                          // p2
    if (Y.length <= 3) return P(s);                     // j<=3 (in-domain r>=4 at kappa>=3)
    if (r === 0) return 0;                              // kappa-indep (j>=4)
    if (r === 3) return 1;                              // kappa-indep (j>=4)
    return P(s);                                        // r=1,2,>=4, j>=4
  }
  if (Y.every(y => y === 3)) {                          // p3
    if (Y.length === 3 && r === 0) return 1;            // single-family exception (s=9, in-domain only at kappa=1)
    if (r === 2) return 0;
    if (r === 3) return 1;
    return P(s);
  }
  const mu = Y[Y.length - 1];
  if (mu >= 5) return def;                              // mu5
  if (mu === 4) {                                       // mu4
    if (r === 1 || r === 3) return 1;
    if (r === 2) return 0;
    return P(s);                                        // r=0, r>=4
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    if (n3 === 1) {                                     // mu3n1
      if (r === 0) return 1;
      if (r === 1) return P(s);
      if (r === 2) return 0;
      if (r === 3) return 1;
      return P(s);
    }
    const R = Y.filter(y => y !== 3);                   // mu3R
    if (r === 0) return (R.length === 1 && R[0] === 4) ? 1 : P(s);
    if (r === 1) return P(s);
    if (r === 2) return 0;
    if (r === 3) return 1;
    return P(s);
  }
  // mu2
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  const sumR = R.reduce((a, b) => a + b, 0);
  if (r === 0) {
    if (j === 1) {
      if (R.length === 2 && R[0] === 4 && R[1] === 3) return 1; // single-family exception (s=9, kappa=1 only in-domain)
      return mn === 3 ? P(s) : 1;
    }
    return sumR === 2 * R.length + 3 ? P(s) : 0;        // tight set
  }
  if (r === 1) {
    if (j === 1) return 0;
    return (R.length === 1 && R[0] === 3) ? 0 : P(s);   // R=[3] kappa-indep
  }
  if (r === 2) return P(s);
  if (r === 3) return 1;
  return P(s);                                          // r >= 4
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
  const smin = kap + 8;
  let tot = 0, bad = 0; const bads = [];
  for (let s = smin; s <= SMAX; s++) {
    for (const X of partitions(s)) {
      tot++;
      const v = H(s - kap, X, s - kap - 8);
      if (v !== s8(s, X, P)) {
        bad++;
        if (bads.length < 8) bads.push('s=' + s + ' X=[' + X.join(',') + '] v=' + v + ' shape=' + s8(s, X, P));
      }
    }
  }
  console.log('V26 shape DEF' + kap + '-D8 (P=' + (kap % 2 === 1 ? 'par' : 'parp') + '): s=' + smin + '..' + SMAX + ' fams=' + tot + ' bad=' + bad);
  bads.forEach(b => console.log('  ' + b));
  coreBad += bad;
}
process.exit(coreBad === 0 ? 0 : 1);
