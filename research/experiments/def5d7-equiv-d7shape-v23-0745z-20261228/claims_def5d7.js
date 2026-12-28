'use strict';
// claims_def5d7.js — DEF5-D7 claim: H(s-5, X, s-12) for sum(X)=s>=12 (kappa=5, D7).
// Empirical law extracted from DEF5-D7 census s=12..24 (7,143 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: par(s) = 2 if s even else 0 (DEF5=par).
const par = (s) => 2 * (1 - (s % 2));

function def5d7claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 12.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                                          // ones
  if (Y.length === 1) {                                                   // m1
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    if (Y[0] === 3) return 1;                                            // m=3 singularity (in-domain X=[3,1^r], r>=9)
    return par(s);                                                       // m=2 (r>=10) and m>=4
  }
  if (Y.every(y => y === 2)) {                                           // p2
    if (r <= 2) return 1;
    if (Y.length === 2) return 1;                                        // j=2 singularity (in-domain X=[2,2,1^r], r>=8)
    return par(s);                                                       // j >= 3
  }
  if (Y.every(y => y === 3)) {                                           // p3
    if (r === 0) return 0;
    if (r === 1) return par(s);
    if (r === 2) return 1;
    return par(s);                                                       // r >= 3
  }
  const mu = Y[Y.length - 1];                                            // min of non-one parts
  if (mu >= 4) {                                                         // mu4 / mu5 unified at D7
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return par(s);                                                       // r >= 3
  }
  if (mu === 3) {                                                        // mu3n1 / mu3R unified at D7
    if (r <= 1) return par(s);
    if (r === 2) return 1;
    return par(s);                                                       // r >= 3
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r >= 1) {
    if (r <= 2) return 1;
    return par(s);                                                       // r >= 3
  }
  // mu2, r === 0
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (j === 1) {
    if (Math.min(...R) === 3) return par(s);                             // X=[R...,2] with a 3
    return 0;                                                            // min(R) >= 4
  }
  // j >= 2 (in-domain)
  if (R.length === 2 && R[0] === 3 && R[1] === 3) return 2;              // X=[3,3,2^j], in-domain j>=3
  if (R.length === 1 && R[0] === 4) return 2;                             // X=[4,2^j], in-domain j>=4
  return 1;
}

module.exports = { def5d7claim };
