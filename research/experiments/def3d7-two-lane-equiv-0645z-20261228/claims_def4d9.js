'use strict';
// claims_def4d9.js — DEF4-D9 claim: H(s-4, X, s-13) for sum(X)=s>=13 (kappa=4, D9).
// Empirical law extracted from DEF4-D9 census s=13..24 (7,066 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Default 1; exception value parp(s) = 2*(s%2) (deficit-4 parity alternation).
const parp = (s) => 2 * (s % 2);

function def4d9claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 13.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                                        // ones
  if (Y.length === 1) {                                                // m1
    const m = Y[0];
    if (r === 1 || r === 3 || m === 3) return 0;
    return 1;
  }
  if (Y.every(y => y === 2)) {                                         // p2
    const j = Y.length;
    if (r === 2 || j === 2) return 0;
    if (r === 1 || r === 3) return parp(s);
    return 1;
  }
  if (Y.every(y => y === 3)) {                                         // p3
    return r === 3 ? 0 : 1;
  }
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                                       // mu5
    return (r === 1 || r === 3) ? 0 : 1;
  }
  if (mu === 4) {                                                      // mu4
    if (r === 0 || r === 1) return parp(s);
    return r === 3 ? 0 : 1;                    // r=2 -> 1, r>=4 -> 1
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    const R = Y.filter(y => y !== 3);          // non-3 parts
    if (n3 === 1) {                                                    // mu3n1
      if (r === 0) return R.includes(4) ? parp(s) : 0;
      return r === 3 ? 0 : 1;                  // r=1,2,>=4 -> 1
    }
    // mu3R (n3 >= 2)
    if (r === 0) {
      const rk = R.join(',');
      return (rk === '5' || rk === '4,4') ? parp(s) : 1;
    }
    return r === 3 ? 0 : 1;                    // r=1,2,>=4 -> 1
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  if (r === 0) {
    if (j === 1) {
      if (mn === 3) return 1;
      if (mn === 4) return parp(s);
      return 0;                                // mn >= 5
    }
    return 1;                                  // j >= 2
  }
  if (r === 1) {
    if (j === 1) return 1;
    if (R.reduce((a, b) => a + b, 0) % 2 === 1) return 0;      // sig=1 -> 0 (=parp, s even)
    const rk = R.join(',');
    return (rk === '4' || rk === '3,3') ? 1 : parp(s);          // sig=0 tight set
  }
  if (r === 2 || r === 3) return parp(s);
  return 1;                                    // r >= 4
}
module.exports = { def4d9claim, parp };
