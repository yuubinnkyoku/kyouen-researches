'use strict';
// claims_def4d8.js — DEF4-D8 claim: H(s-4, X, s-12) for sum(X)=s>=12 (kappa=4 point, D9).
// Empirical law extracted from DEF4-D8 census s=12..24 (7,143 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2*(s%2) — deficit-4 parity alternation DEF4=parp at D9 level.
const parp = (s) => 2 * (s % 2);

function def4d8claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 12.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return parp(s);                                 // ones: pure default
  if (Y.length === 1) {                                               // m1
    const m = Y[0];
    if (r === 0 || r === 2) return 0;
    if (r === 1 || r === 3) return 1;
    if (m === 2) return 1;
    return parp(s);
  }
  if (Y.every(y => y === 2)) {                                       // p2
    return r === 3 ? 1 : parp(s);
  }
  if (Y.every(y => y === 3)) {                                       // p3
    if (r === 2) return 0;
    if (r === 3) return 1;
    return parp(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = R[R.length - 1];
  if (mu >= 5) {                                                     // mu5
    if (r === 0 || r === 2) return 0;
    if (r === 1 || r === 3) return 1;
    return parp(s);
  }
  if (mu === 4) {                                                    // mu4
    if (r === 1 || r === 3) return 1;
    if (r === 2) return 0;
    return parp(s);                            // r = 0, r >= 4
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    if (n3 === 1) {                                                  // mu3n1
      if (r === 0) return 1;
      if (r === 2) return 0;
      if (r === 3) return 1;
      return parp(s);                          // r = 1, r >= 4
    }
    // mu3R (n3 >= 2); here "R" of the taxonomy = non-3 parts of Y
    if (r === 0) {
      const Rn3 = Y.filter(y => y !== 3);
      return (Rn3.length === 1 && Rn3[0] === 4) ? 1 : parp(s);   // R=[4] (in-domain n3>=3)
    }
    if (r === 2) return 0;
    if (r === 3) return 1;
    return parp(s);                            // r = 1, r >= 4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 0) {
    if (j === 1) return mn === 3 ? parp(s) : 1;
    const sumR = R.reduce((a, b) => a + b, 0);
    return (sumR === 2 * R.length + 3) ? 2 : 0;
  }
  if (r === 1) return j === 1 ? 0 : parp(s);
  if (r === 3) return 1;
  return parp(s);                              // r = 2, r >= 4
}
module.exports = { def4d8claim, parp };
