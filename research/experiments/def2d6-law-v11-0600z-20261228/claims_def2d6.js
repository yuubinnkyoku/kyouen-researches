'use strict';
// claims_def2d6.js — DEF2-D6 claim: H(s-2, X, s-8) for sum(X)=s>=8 (kappa=1).
// Empirical law extracted from DEF2-D6 census s=8..24 (7,293 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2 if s odd else 0 (DEF2 family parity function).
// Classification: r=#1s, Y=X minus 1s, mu=min(Y), R=Y minus 2s, j=#2s.
const parp = (s) => 2 * (s % 2);

function def2d6claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 8.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return parp(s);                                 // ones
  if (Y.length === 1) {                                               // m1
    const m = Y[0];
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    // r >= 3
    if (m === 2) return 0;              // in-domain r >= 6
    return parp(s);                      // m >= 3
  }
  if (Y.every(y => y === 2)) return parp(s);                          // p2 (uniform, all r)
  if (Y.every(y => y === 3)) {                                        // p3
    if (r === 1) return 1;
    if (r === 2) return 0;
    return parp(s);
  }
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                                      // mu5
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return parp(s);
  }
  if (mu === 4) {                                                     // mu4 (same law as mu5)
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return parp(s);
  }
  if (mu === 3) {                                                     // mu3 (n1 and R unified, same law as p3)
    if (r === 1) return 1;
    if (r === 2) return 0;
    return parp(s);
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (r === 0) {
    if (j === 1) return 1;
    // j >= 2
    if (R.length === 1 && R[0] === 3) return 1;   // X=[3,2^j], in-domain j >= 3
    return parp(s);
  }
  if (r === 1) return parp(s);
  if (r === 2) return 0;
  return parp(s);                              // r >= 3
}

module.exports = { parp, def2d6claim };
