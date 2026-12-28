'use strict';
// shape_d9.js — V27 cross-kappa D9 shape-universality check.
// Parametric shape law S9(s, X; P) for D9 points DEFk-D9 = H(s-k, X, s-k-9),
// merged from the published DEF3-D9 (kappa=3, P=par) and DEF4-D9
// (kappa=4, P=parp) laws by P-substitution, with kappa-independent
// constants identified from the pair:
//   ones -> 1
//   m1:  m=2 -> 1, m=3 -> 0, m=4..8 -> 1; m>=9: r=1 -> 0, r=3 -> 0, else 1
//   p2:  j=2 -> 0; r=2 -> 0 (both kappa-indep); r=1 -> P(s), r=3 -> P(s);
//        r=0 -> 1, r>=4 -> 1
//   p3:  r=3 -> 0, else 1
//   mu5: r=1 -> 0, r=3 -> 0, else 1
//   mu4: r=0: all parts 4 -> 0 (kappa-indep), else P(s); r=1 -> P(s);
//        r=3 -> 0; else 1 (r=2, r>=4)
//   mu3n1 (n3=1, R = non-3 parts): r=0: R contains 4 -> P(s), else 0;
//        r=3 -> 0; else 1
//   mu3R (n3>=2): r=0: R=[5] or R=[4,4] -> P(s), else 1; r=3 -> 0; else 1
//   mu2 (R = non-2 parts, j = #2s, mn = min(R), sig = sum(R)%2):
//        r=0: j=1: mn=3 -> 1, mn=4 -> P(s) (dead: s=6 out of domain),
//             mn>=5 -> 0 (kappa-indep); j>=2 -> 1
//        r=1: j=1 -> 1; j>=2: R=[4] or R=[3,3] -> 1, else P(s)
//        r=2 -> P(s), r=3 -> P(s), r>=4 -> 1
// Parity layer: P = par(s) if kappa odd, parp(s) if kappa even.
// CLAIM, not a theorem; envelope s<=SMAX per kappa.
// Usage: node shape_d9.js <kappa> [...]   (default 2..12; SMAX env, default 24)
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function s9(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                        // ones
  if (Y.length === 1) {                                // m1
    const m = Y[0];
    if (m === 2) return 1;
    if (m === 3) return 0;
    if (r === 1 || r === 3) return 0;
    return 1;
  }
  if (Y.every(y => y === 2)) {                         // p2
    const j = Y.length;
    if (j === 2) return 0;
    if (r === 2) return j >= 5 ? 0 : P(s);             // j<=4 -> P(s) (in-domain j=4 only at kappa<=2)
    if (r === 1 || r === 3) return P(s);
    return 1;                                          // r=0, r>=4
  }
  if (Y.every(y => y === 3)) {                         // p3
    if (r === 3) return 0;
    return 1;
  }
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                       // mu5
    if (r === 1 || r === 3) return 0;
    return 1;
  }
  if (mu === 4) {                                       // mu4
    if (r === 0) {
      const Rg = Y.filter(y => y > 4);
      if (Rg.length === 0) return 0;                   // all 4s (kappa-indep)
      return P(s);
    }
    if (r === 1) return P(s);
    if (r === 3) return 0;
    return 1;                                          // r=2, r>=4
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    const R = Y.filter(y => y !== 3);                  // non-3 parts
    if (n3 === 1) {                                    // mu3n1
      if (r === 0) {
        if (R.length === 2 && R[0] === 4 && R[1] === 4) return 0; // exception R=[4,4] (const 0, kappa=2-witnessed)
        return R.includes(4) ? P(s) : 0;
      }
      if (r === 3) return 0;
      return 1;
    }
    // mu3R (n3 >= 2)
    if (r === 0) {
      if (R.length === 1 && R[0] === 4 && n3 === 2) return 0; // exception X=[4,3,3] (s=10, kappa=1 only in-domain)
      const rk = R.join(',');
      return (rk === '5' || rk === '4,4') ? P(s) : 1;
    }
    if (r === 3) return 0;
    return 1;
  }
  // mu2
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  const rk = R.join(',');
  if (r === 0) {
    if (j === 1) {
      if (mn === 3) {
        if (R.length === 2 && R[0] === 5 && R[1] === 3) return P(s); // exception R=[5,3] (s=10, kappa=1 only in-domain)
        return 1;
      }
      if (mn === 4) {
        if (R.length === 2 && R[0] === 4 && R[1] === 4) return 0; // exception R=[4,4] (s=10, kappa=1 only in-domain)
        return P(s);
      }
      return 0;                                        // mn >= 5 (kappa-indep)
    }
    return 1;                                          // j >= 2
  }
  if (r === 1) {
    if (j === 1) return 1;
    return (rk === '4' || rk === '3,3') ? 1 : P(s);
  }
  if (r === 2 || r === 3) return P(s);
  return 1;                                            // r >= 4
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
  const smin = kap + 9;
  let tot = 0, bad = 0; const bads = [];
  for (let s = smin; s <= SMAX; s++) {
    for (const X of partitions(s)) {
      tot++;
      const v = H(s - kap, X, s - kap - 9);
      if (v !== s9(s, X, P)) {
        bad++;
        if (bads.length < 10) bads.push('s=' + s + ' X=[' + X.join(',') + '] v=' + v + ' shape=' + s9(s, X, P));
      }
    }
  }
  console.log('V27 shape DEF' + kap + '-D9 (P=' + (kap % 2 === 1 ? 'par' : 'parp') + '): s=' + smin + '..' + SMAX + ' fams=' + tot + ' bad=' + bad);
  bads.forEach(b => console.log('  ' + b));
  coreBad += bad;
}
process.exit(coreBad === 0 ? 0 : 1);
