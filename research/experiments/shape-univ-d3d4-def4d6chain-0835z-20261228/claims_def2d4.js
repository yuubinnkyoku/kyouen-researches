'use strict';
// claims_def2d4.js — DEF2-D4 claim: H(s-2, X, s-6) for sum(X)=s>=6 (kappa=2, D4).
// Empirical law extracted from DEF2-D4 census s=6..24 (7,319 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2 if s odd else 0 (DEF2 family parity function).
const parp = (s) => 2 * (s % 2);

function def2d4claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 6.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return parp(s);                                  // ones
  if (Y.length === 1) {                                                // m1
    if (Y[0] === 2) return 1;                                          // m=2 singularity (X=[2,1^r], r>=4)
    if (r === 0) return 0;
    if (r === 1) return 1;
    return parp(s);                                                    // r >= 2
  }
  if (Y.every(y => y === 2)) {                                         // p2
    return r === 1 ? 1 : parp(s);
  }
  const mu = Y[Y.length - 1];
  if (mu >= 3) {                                                       // p3 / mu3 (n1 and R unified) / mu4 / mu5
    return r === 0 ? 0 : (r === 1 ? 1 : parp(s));
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  return r === 1 ? 1 : parp(s);                                        // r = 0 and r >= 2 -> parp(s)
}

module.exports = { def2d4claim };
