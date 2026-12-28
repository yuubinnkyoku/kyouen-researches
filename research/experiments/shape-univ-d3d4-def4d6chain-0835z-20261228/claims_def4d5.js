'use strict';
// claims_def4d5.js — DEF4-D5 claim: H(s-4, X, s-9) for sum(X)=s>=9 (kappa=4, D5).
// Empirical law extracted from DEF4-D5 census s=9..24 (7,271 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Default value 1 (D9-type default-1 structure at the D5 level), exceptions parp(s).
const parp = (s) => 2 * (s % 2);

function def4d5claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 9.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                                          // ones
  if (Y.length === 1) {                                                  // m1
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (Y[0] === 3) return parp(s);                                      // m=3 singularity (in-domain X=[3,1^r], r>=6)
    return 1;                                                            // m=2 (r>=7) and m>=4
  }
  if (Y.every(y => y === 2)) {                                           // p2
    if (r === 0) return 0;
    if (r === 1) return 2;
    if (Y.length === 2) return parp(s);                                  // j=2 singularity (in-domain X=[2,2,1^r], r>=5)
    return 1;                                                            // j >= 3
  }
  const mu = Y[Y.length - 1];
  if (mu >= 3) {                                                         // p3 / mu3 (n1+R) / mu4 / mu5 unified at D5
    if (r === 0) return 1;
    if (r === 1) return 0;
    return 1;                                                            // r >= 2
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r <= 1) return parp(s);
  return 1;                                                              // r >= 2
}

module.exports = { def4d5claim };
