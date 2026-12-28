'use strict';
// claims_def2d10.js — DEF2-D10 claim: H(s-2, X, s-12) for sum(X)=s>=12 (kappa=1).
// Empirical law extracted from DEF2-D10 census s=12..24 (7,143 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// parp(s) = 2 if s odd else 0 (NOTE: inverted vs the DEF1 laws' par(s)).
const parp = (s) => 2 * (s % 2);

function def2d10claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 12.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return parp(s);                              // ones
  if (Y.length === 1) {                                            // m1
    const m = Y[0];
    if (m === 2) return 0;             // in-domain r>=10
    if (m === 4) return 1;             // in-domain r>=8
    if (r === 0 || r === 2 || r === 4) return 0;
    if (r === 1 || r === 3) return 1;
    return parp(s);                   // r >= 5
  }
  const mu = Y[Y.length - 1];
  if (Y.every(y => y === 2)) {                                     // p2
    const j = Y.length;
    if (j === 3) return 1;             // in-domain r>=6
    if (r === 0 || r === 2 || r === 4) return 0;
    if (r === 1) return 1;
    if (r === 3) return 2;
    return parp(s);                    // r >= 5
  }
  if (Y.every(y => y === 3)) {                                     // p3
    if (r === 0 || r === 4) return 0;
    if (r === 3) return 1;
    return parp(s);                    // r=1,2 and r>=5
  }
  if (r >= 5) {                                                    // uniform tail
    if (mu === 2) {
      const R0 = Y.filter(y => y !== 2);
      if (R0.length === 1 && R0[0] === 3 && Y.length - R0.length === 1) return 1; // [3,2,1^r]
    }
    return parp(s);
  }
  if (mu >= 5) {                                                   // mu5
    if (r === 0) return (s % 2 === 1 && mu === 5) ? 2 : 0;
    if (r === 1 || r === 3) return 1;
    return 0;                          // r=2,4
  }
  if (mu === 4) {                                                  // mu4
    if (r === 0) {
      const n4 = Y.filter(y => y === 4).length;
      const R4 = Y.filter(y => y !== 4);
      if (n4 === 1) return 1;
      if (R4.length === 1 && R4[0] === 5) return 1;               // [5,4^k]
      if (Y.length === 3 && Y.every(y => y === 4)) return 1;      // [4,4,4]
      return parp(s);
    }
    if (r === 1) return parp(s);
    if (r === 3) return 1;
    return 0;                          // r=2,4
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    if (n3 === 1) {                                                // mu3n1
      const R = Y.filter(y => y !== 3);
      if (r === 0) {
        if (R.length === 2 && R[0] === 5 && R[1] === 4) return 1;  // [5,4,3]
        return R.some(x => x === 4) ? parp(s) : 1;
      }
      if (r === 1) return 0;
      if (r === 3) return 1;
      if (r === 2) return parp(s);
      return 0;                        // r=4
    }
    // mu3R (n3 >= 2)
    const R = Y.filter(y => y !== 3);
    const rk = R.join(',');
    if (r === 0) {
      if (rk === '6' || rk === '5,4' || rk === '4,4,4') return parp(s);
      return 0;
    }
    if (r === 1) {
      if (rk === '4' && n3 >= 4) return 0;
      return parp(s);
    }
    if (r === 3) return 1;
    if (r === 2) return parp(s);
    return 0;                          // r=4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = R[R.length - 1];
  const rk = R.join(',');
  if (r === 3) return parp(s);
  if (r === 4) return 0;
  // r in {0,1,2}: (sig, j, mn) table
  if (sig === 0) {
    if (j === 1) {
      if (mn === 3) return [0, 2, 1][r];
      if (mn === 4) return [0, 0, 1][r];
      return [1, 0, 1][r];
    }
    return [0, 1, 0][r];               // j >= 2
  }
  // sig === 1
  if (j === 1) {
    if (mn === 3) return [0, 0, 1][r];
    if (mn === 4) return [2, 0, 1][r];
    return [1, 0, 1][r];
  }
  if (j === 2) {
    if (r === 1 && mn === 3 && (rk === '4,3' || rk === '3,3,3')) return 0; // r=1 exception
    return [0, 1, 2][r];
  }
  // j >= 3
  if (r === 1) {
    if (mn === 3 && (rk === '4,3' || rk === '3,3,3')) return 0;
    if (mn === 5 && rk === '5') return 0;
    return 1;
  }
  if (r === 2) {
    if (mn === 3 && rk === '3' && j >= 4) return 1;
    return 2;
  }
  return 2;                              // r === 0
}
module.exports = { def2d10claim, parp };
