'use strict';
// shape_d10.js — S10 cross-kappa D10 shape-universality law.
// S10(s, X; P) for DEFk-D10 = H(s-k, X, s-k-10), P = par(s) if kappa odd, parp(s) if kappa even.
// Skeleton merged from the published DEF1-D10 (K3593), DEF2-D10 (K3599), DEF3-D10 (K3605)
// laws; the mu2 r in {0,1,2} table was re-derived mechanically from engine values at
// kappa=1,2,3 (P-slots vs kappa-independent constants separated, 0 conflicts).
// CLAIM, not a theorem; envelope s<=SMAX per kappa.
const par = (s) => 2 * ((s + 1) % 2);
const parp = (s) => 2 * (s % 2);

function s10(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return P(s);                                // ones
  if (Y.length === 1) {                                           // m1
    const m = Y[0];
    if (m === 2) return 0;
    if (m === 4) return 1;
    if (r < 5) return r % 2;
    return P(s);
  }
  if (Y.every(y => y === 2)) {                                    // p2
    const j = Y.length;
    if (j === 3) return 1;
    if (r === 1) return 1;
    if (r === 4) return 0;
    return P(s);
  }
  if (Y.every(y => y === 3)) {                                    // p3
    if (r === 0) return 0;
    if (r === 3) return 1;
    if (r === 4) return 0;
    return P(s);
  }
  const mu = Y[Y.length - 1];
  if (r >= 5) {                                                   // uniform tail
    if (mu === 2) {
      const R0 = Y.filter(y => y !== 2);
      if (R0.length === 1 && R0[0] === 3 && Y.length - R0.length === 1) return 1; // [3,2,1^r]
    }
    return P(s);
  }
  if (mu >= 5) {                                                  // mu5
    if (r === 0) return mu === 5 ? P(s) : 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    if (r === 3) return 1;
    return 0; // r === 4
  }
  if (mu === 4) {                                                 // mu4
    if (r === 0) {
      const n4 = Y.filter(y => y === 4).length;
      const R = Y.filter(y => y !== 4);
      if (n4 === 1) return 1;
      if (R.length === 1 && R[0] === 5) return 1;
      if (R.length === 0 && n4 === 3) return 1;                  // [4,4,4] s=12 (k<=2 only in-domain)
      return P(s);
    }
    if (r === 2) return 0;
    if (r === 3) return 1;
    if (r === 4) return 0;
    return P(s); // r = 1
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    const R = Y.filter(y => y !== 3);
    if (n3 === 1) {                                               // mu3n1
      if (r === 0) {
        const rk = R.join(',');
        if (rk === '4,4' || rk === '5,4') return 1;               // s=11/12 boundary (k<=2 only in-domain)
        return R.includes(4) ? P(s) : 1;
      }
      if (r === 1) return 0;
      if (r === 3) return 1;
      if (r === 4) return 0;
      return P(s); // r = 2
    }
    // mu3R (n3 >= 2)
    const rk = R.join(',');
    if (r === 0) {
      if (rk === '5' && n3 === 2) return 1;                      // [5,3,3] s=11 boundary (k=1 only)
      if (rk === '6' || rk === '5,4' || rk === '4,4,4') return P(s);
      return 0;
    }
    if (r === 1) {
      if (rk === '4') return 0;
      return P(s);
    }
    if (r === 3) return 1;
    if (r === 4) return 0;
    return P(s); // r = 2
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  // Merged table: P-slots vs kappa-independent constants separated mechanically from
  // engine values at kappa=1,2,3 (derive3.js, 0 conflicts); parametric exception
  // families R=[5,4] (r=0 j=1), R=[3,3], R=[4] (r=0 j>=3), R=[4,3], R=[3,3,3],
  // R=[5] (r=1), R=[3] (r=2).
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = R[R.length - 1];
  const rk = R.join(',');
  if (r === 3) return P(s);
  if (r === 4) return 0;
  if (r === 0) {
    if (j === 1) {
      if (mn === 3) return 0;
      if (mn === 4) {
        if (rk === '5,4') return 1;              // [5,4,2] s=11 (k=1 only in-domain)
        return P(s);
      }
      return 1;
    }
    if (j === 2) return 0;
    if (rk === '3,3') return 0;                  // [3,3,2^j] j>=3
    if (rk === '4') return 0;                    // [4,2^j] j>=3
    return P(s);
  }
  if (r === 1) {
    if (j === 1) {
      if (mn === 3) return P(s);
      return 0;
    }
    if (sig === 1 && mn === 3 && (rk === '4,3' || rk === '3,3,3')) return P(s);
    if (sig === 1 && mn === 5 && rk === '5') return P(s);
    return 1;
  }
  // r === 2
  if (j === 1) return 1;
  if (rk === '3') return 1;                      // [3,2^j,1,1] j>=3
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

module.exports = { s10, partitions, par, parp };
