'use strict';
// claims_def5d8.js — DEF5-D8 claim: H(s-5, X, s-13) for sum(X)=s>=13 (kappa=5, D8).
// Empirical law extracted from DEF5-D8 census s=13..24 (7,066 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: par(s) = 2 if s even else 0.
const par = (s) => 2 * (1 - (s % 2));

function def5d8claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 13.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return par(s);                                  // ones
  if (Y.length === 1) {                                                // m1
    if (Y[0] === 2) return 1;                                         // m=2 singularity (in-domain X=[2,1^r], r>=11)
    if (r <= 3) return r % 2;                                         // r=0->0, r=1->1, r=2->0, r=3->1
    return par(s);                                                     // r >= 4
  }
  if (Y.every(y => y === 2)) {                                         // p2
    if (r === 0 || r === 1) return 0;
    if (r === 3) return 1;
    return par(s);                                                     // r=2 and r>=4
  }
  const mu = Y[Y.length - 1];
  if (mu >= 3) {
    if (mu >= 5) {                                                     // mu5
      if (r <= 3) return r % 2;                                       // r=0->0, r=1->1, r=2->0, r=3->1
      return par(s);
    }
    if (mu === 4) {                                                    // mu4
      if (r === 1 || r === 3) return 1;
      if (r === 2) return 0;
      return par(s);                                                   // r=0 and r>=4
    }
    // mu === 3
    if (Y.every(y => y === 3)) {                                       // p3
      if (r === 2) return 0;
      if (r === 3) return 1;
      return par(s);
    }
    const n3 = Y.filter(y => y === 3).length;
    const R3 = Y.filter(y => y !== 3);
    if (n3 === 1) {                                                    // mu3n1
      if (r === 0) return 1;
      if (r === 2) return 0;
      if (r === 3) return 1;
      return par(s);                                                   // r=1 and r>=4
    }
    // mu3R (n3 >= 2)
    if (r === 0) {
      if (R3.length === 1 && R3[0] === 4) return 1;                     // R=[4] -> 1 (in-domain n3>=3)
      return par(s);
    }
    if (r === 2) return 0;
    if (r === 3) return 1;
    return par(s);                                                     // r=1 and r>=4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (r === 0) {
    if (j === 1) {
      const mn = Math.min(...R);
      if (mn === 3) return par(s);
      return 1;                                                        // mn >= 4
    }
    return 0;                                                          // j >= 2
  }
  if (r === 1) {
    if (j === 1) return 0;
    if (R.length === 1 && R[0] === 3) return 0;                        // X=[3,2^j,1] -> 0
    return par(s);
  }
  if (r === 2) return par(s);
  if (r === 3) return 1;
  return par(s);                                                       // r >= 4
}

module.exports = { def5d8claim };
