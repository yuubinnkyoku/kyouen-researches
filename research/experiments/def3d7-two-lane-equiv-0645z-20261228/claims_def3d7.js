'use strict';
// claims_def3d7.js — DEF3-D7 claim: H(s-3, X, s-10) for sum(X)=s>=10 (kappa=1).
// Empirical law extracted from DEF3-D7 census s=10..24 (7,241 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: par(s) = 2*(1-(s%2)) — deficit-3 parity (DEF3=par).
const par = (s) => 2 * (1 - (s % 2));

function def3d7claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 10.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                                         // ones: constant 0
  if (Y.length === 1) {                                                  // m1
    const m = Y[0];
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    if (m === 3) return 1;
    return par(s);                            // m=2 (r>=8 in-domain), m>=4
  }
  if (Y.every(y => y === 2)) {                                          // p2
    const j = Y.length;
    if (j === 2) return 1;                    // in-domain r>=6
    if (r <= 2) return 1;
    return par(s);
  }
  if (Y.every(y => y === 3)) {                                          // p3
    if (r === 0) return 0;
    if (r === 2) return 1;
    return par(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  if (mu >= 5) {                                                        // mu5
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return par(s);
  }
  if (mu === 4) {                                                       // mu4
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return par(s);
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {                                                       // mu3n1 / mu3R
    if (r === 2) return 1;
    return par(s);                              // r=0,1,>=4  (hypothesis)
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 0) {
    if (j === 1) return mn === 3 ? par(s) : 0;
    const Rk = R.join(',');
    return (Rk === '3,3' || Rk === '4') ? 2 : 1;
  }
  if (r === 1 || r === 2) return 1;
  return par(s);                                // r >= 3
}
module.exports = { def3d7claim, par };
