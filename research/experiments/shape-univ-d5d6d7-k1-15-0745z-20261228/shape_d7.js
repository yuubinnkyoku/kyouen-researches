'use strict';
// shape_d7.js — V23 cross-kappa D7 shape-universality check.
// Parametric shape law S7(s, X; P) for D7 points DEFk-D7 = H(s-k, X, s-k-7):
//   ones -> 0
//   m1:  m=3 -> 1; r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> P(s)
//   p2:  j=2 -> 1; r<=2 -> 1, r>=3 -> P(s)
//   p3:  r=0 -> 0, r=2 -> 1, else P(s)
//   mu45: r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> P(s)
//   mu3:  r=2 -> 1, else P(s)
//   mu2:  r=1,2 -> 1, r>=3 -> P(s); r=0: j=1: mn(R)=3 -> P(s), mn(R)>=4 -> 0;
//         j>=2: R=[4] or R=[3,3] -> P(s) (s even on these families), else 1
// Parity layer: P = par if kappa odd, parp if kappa even (DEF family value
// function alternation, known from kappa=2..5 laws; here verified to kappa=12).
// Result (this kit): S7 reproduces the engine EXACTLY for kappa=2..12
// (in-domain census s=k+7..24 each, bad=0). Re-derives DEF2-D7 (K3609),
// DEF3-D7 (K3615), DEF4-D7 (K3619), DEF5-D7 (this kit); NEW laws for
// DEF6-D7 .. DEF12-D7. CLAIM, not a theorem; envelope s<=24 per kappa.
// Usage: node shape_d7.js <kappa> [<kappa> ...]   (default: 2..12)
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function s7(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;
  if (Y.length === 1) {
    if (Y[0] === 3) return 1;
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return P(s);
  }
  if (Y.every(y => y === 2)) {
    if (Y.length === 2) return 1;
    return r <= 2 ? 1 : P(s);
  }
  if (Y.every(y => y === 3)) {
    if (r === 0) return 0;
    if (r === 2) return 1;
    return P(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = Math.min(...R);
  if (mu >= 4) {
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return P(s);
  }
  if (mu === 3) {
    if (r === 2) return 1;
    return P(s);
  }
  // mu2
  if (r >= 1) return r <= 2 ? 1 : P(s);
  if (j === 1) return mn === 3 ? P(s) : 0;
  if (R.length === 1 && R[0] === 4) return P(s);       // s even in-domain
  if (R.length === 2 && R[0] === 3 && R[1] === 3) return P(s); // s even in-domain
  return 1;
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
  const smin = kap + 7;
  let tot = 0, bad = 0, first = null;
  for (let s = smin; s <= SMAX; s++) {
    for (const X of partitions(s)) {
      tot++;
      const v = H(s - kap, X, s - kap - 7);
      if (v !== s7(s, X, P)) {
        bad++;
        if (!first) first = 's=' + s + ' X=' + X.join(',') + ' v=' + v + ' shape=' + s7(s, X, P);
      }
    }
  }
  console.log('V23 shape DEF' + kap + '-D7 (P=' + (kap % 2 === 1 ? 'par' : 'parp') + '): s=' + smin + '..' + SMAX + ' fams=' + tot + ' bad=' + bad + (first ? ' first: ' + first : ''));
  coreBad += bad;
}
process.exit(coreBad === 0 ? 0 : 1);
