'use strict';
// claims_def3d6.js — DEF3-D6 claim: H(s-3, X, s-9) for sum(X)=s>=9 (kappa=3, D6).
// Empirical law extracted from DEF3-D6 census s=9..24 (7,271 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: par(s) = 2 if s even else 0 (DEF3 family parity function).
const par = (s) => 2 * (1 - (s % 2));

function def3d6claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 9.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return par(s);                                  // ones
  if (Y.length === 1) {                                               // m1
    if (Y[0] === 2) return 0;                                         // m=2 singularity (X=[2,1^r], r>=7)
    if (r === 1) return 1;
    if (r === 2) return 0;
    if (r === 0) return 0;
    return par(s);                                                    // r >= 3
  }
  if (Y.every(y => y === 2)) {                                        // p2
    return r === 2 ? 0 : par(s);
  }
  if (Y.every(y => y === 3) || Y[Y.length - 1] === 3) {                // p3 / mu3 (n1 and R unified)
    return r === 1 ? 1 : (r === 2 ? 0 : par(s));
  }
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                                      // mu5
    return r === 0 ? 0 : (r === 1 ? 1 : (r === 2 ? 0 : par(s)));
  }
  if (mu === 4) {                                                     // mu4
    return r === 0 ? 0 : (r === 1 ? 1 : (r === 2 ? 0 : par(s)));
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (r === 0) {
    if (j === 1) return 1;
    if (R.length === 1 && R[0] === 3) return 1;                       // X = [3, 2^j], in-domain j >= 3
    return par(s);
  }
  if (r === 1) return par(s);
  if (r === 2) return 0;
  return par(s);                                                      // r >= 3
}

module.exports = { def3d6claim };
