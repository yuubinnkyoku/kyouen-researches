'use strict';
// claims_def2d8.js — DEF2-D8 claim: H(s-2, X, s-10) for sum(X)=s>=10 (kappa=1).
// Empirical law extracted from DEF2-D8 census s=10..24 (7,241 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// parp(s) = 2 if s odd else 0 (same inverted value function as DEF2-D9/D10).
const parp = (s) => 2 * (s % 2);

function def2d8claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 10.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return parp(s);                                // ones
  if (Y.length === 1) {                                              // m1
    const m = Y[0];
    if (m === 2) return 1;              // in-domain r >= 8
    if (r === 1 || r === 3) return 1;
    if (r === 0 || r === 2) return 0;
    return parp(s);                      // r >= 4
  }
  if (Y.every(y => y === 2)) {                                      // p2
    if (r === 3) return 1;
    return parp(s);
  }
  if (Y.every(y => y === 3)) {                                      // p3
    if (r === 2) return 0;
    if (r === 3) return 1;
    return parp(s);
  }
  if (r >= 5) return parp(s);                                        // uniform tail
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                                    // mu5
    if (r === 0 || r === 2) return 0;
    if (r === 1 || r === 3) return 1;
    return parp(s);                     // r = 4
  }
  if (mu === 4) {                                                   // mu4
    if (r === 0 || r === 4) return parp(s);
    if (r === 1 || r === 3) return 1;
    return 0;                          // r = 2
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    const R = Y.filter(y => y !== 3);
    if (n3 === 1) {                                                  // mu3n1
      if (r === 0) return 1;
      if (r === 2) return 0;
      if (r === 3) return 1;
      return parp(s);                   // r = 1, 4
    }
    // mu3R (n3 >= 2)
    if (r === 0) {
      const rk = R.join(',');
      if (rk === '4') return 1;
      return parp(s);
    }
    if (r === 2) return 0;
    if (r === 3) return 1;
    return parp(s);                     // r = 1, 4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = R[R.length - 1];
  const rk = R.join(',');
  if (r === 0) {
    if (j === 1) {
      if (mn === 3) return sig === 0 ? 0 : 2;
      return 1;
    }
    // j >= 2
    if (sig === 0) return 0;
    return (rk === '3,3,3' || rk === '4,3' || rk === '5') ? 2 : 0;
  }
  if (r === 1) {
    if (sig === 1) return 0;
    return j === 1 ? 0 : 2;
  }
  if (r === 2) return parp(s);
  if (r === 3) return 1;
  return parp(s);                         // r = 4
}
module.exports = { def2d8claim, parp };
