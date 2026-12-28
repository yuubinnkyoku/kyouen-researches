// claims_def1d8.js — DEF1-D8 claim: H(s-1, X, s-9) for sum(X)=s, s>=11 (kappa=1).
// Empirical law extracted from DEF1-D8 census s=11..24 (7,199 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
'use strict';
const par = (s) => 2 * (1 - (s % 2)); // 2 if s even else 0

function def1d8claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 11.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return par(s);                              // ones
  if (Y.length === 1) {                                           // m1
    const m = Y[0];
    if (m === 2) return 1;
    if (r <= 3) return r % 2;          // r=0,2 -> 0; r=1,3 -> 1
    return par(s);
  }
  const mu = Y[Y.length - 1];
  if (Y.every(y => y === 2)) {                                    // p2
    if (r === 0 || r === 1) return 0;
    if (r === 2) return 2;
    if (r === 3) return 1;
    return par(s);
  }
  if (Y.every(y => y === 3)) {                                    // p3
    if (r === 0 || r === 1) return par(s);
    if (r === 2) return 0;
    if (r === 3) return 1;
    return par(s);
  }
  if (r >= 4) return par(s);                                      // uniform tail
  if (mu >= 5) {                                                  // mu5
    return r % 2;                     // r=0,2 -> 0; r=1,3 -> 1
  }
  if (mu === 4) {                                                 // mu4
    if (r === 0) return par(s);
    return r % 2;                     // r=1,3 -> 1; r=2 -> 0
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    if (n3 === 1) {                                               // mu3n1
      if (r === 0) return 1;
      if (r === 1) return par(s);
      return r % 2;                   // r=2 -> 0; r=3 -> 1
    }
    // mu3R (n3 >= 2)
    const R = Y.filter(y => y !== 3);
    if (r === 0) return (R.length === 1 && R[0] === 4) ? 1 : par(s);
    if (r === 1) return par(s);
    return r % 2;                     // r=2 -> 0; r=3 -> 1
  }
  // mu2: min(Y) === 2
  const R = Y.filter(y => y !== 2);
  const k = Y.length - R.length;
  const minR = R[R.length - 1];
  if (r === 0) {
    if (k === 1) return minR === 3 ? par(s) : 1;
    return 0;
  }
  if (r === 1) {
    if (k === 1) return 0;
    if (R.length === 1 && R[0] === 3) return 0;                   // {3,2^k,1}
    return par(s);
  }
  if (r === 2) return par(s);
  return 1;                            // r === 3
}
module.exports = { def1d8claim, par };
