// claims_def1d7.js — DEF1-D7 claim: H(s-1, X, s-8) for sum(X)=s, s>=11 (kappa=1).
// Empirical law extracted from DEF1-D7 census s=11..24 (7,199 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
'use strict';
const par = (s) => 2 * (1 - (s % 2)); // 2 if s even else 0

function def1d7claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 11.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                                    // ones
  if (Y.length === 1) {                                            // m1
    const m = Y[0];
    if (m === 3) return 1;   // {3,1^r} -> 1 (in-domain r>=8)
    if (r === 0 || r === 2) return 1;
    if (r === 1) return 0;
    return par(s); // r >= 3
  }
  const mu = Y[Y.length - 1];
  if (Y.every(y => y === 2)) {                                     // p2
    const j = Y.length;
    if (j === 2) return 1;
    if (r <= 2) return 1;
    return par(s);
  }
  if (Y.every(y => y === 3)) {                                     // p3
    if (r === 0) return 0;
    if (r === 1) return par(s);
    if (r === 2) return 1;
    return par(s);
  }
  if (mu >= 5 || mu === 4) {                                       // mu5, mu4 (same law)
    if (r === 0 || r === 2) return 1;
    if (r === 1) return 0;
    return par(s); // r >= 3
  }
  if (mu === 3) {                                                  // mu3n1, mu3R (same law)
    if (r === 2) return 1;
    return par(s); // r = 0, 1, r >= 3
  }
  // mu2: min(Y) === 2
  const R = Y.filter(y => y !== 2);
  const k = Y.length - R.length;
  const minR = R[R.length - 1];
  if (r === 0) {
    if (k === 1) return minR === 3 ? par(s) : 0;
    if (R.length === 1 && R[0] === 4) return par(s);               // {4,2^k}
    if (R.length === 2 && R[0] === 3 && R[1] === 3) return par(s); // {3,3,2^k}
    return 1;
  }
  if (r === 1 || r === 2) return 1;
  return par(s); // r >= 3
}
module.exports = { def1d7claim, par };
