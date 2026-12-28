'use strict';
// claims_def5d9.js — DEF5-D9 claim: H(s-5, X, s-14) for sum(X)=s>=14 (kappa=5, D9).
// Empirical law extracted from DEF5-D9 census s=14..24 (6,965 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: default 1 with par(s) = 2*(1-(s%2)) exception layers.
// Law summary (X descending; r = #1s, Y = non-1 parts, mu = min(Y),
// R = parts > 2 of Y, j = #2s, mn = min(R), n3 = #3s in R, Q = R minus 3s):
//  ones      -> 1 (uniform; default-1 layer as in DEF4-D9)
//  m1 (Y=[m]): m=2 -> 1 (in-domain r>=12); m=3 -> 0 (in-domain r>=11,
//              D9 singularity); m>=4: r=0->1, r=1->0, r=2->1, r=3->0, r>=4->1
//  p2 (all 2s, j>=2): j=2 -> 0 (in-domain r>=10); j>=3: r=0->1,
//              r=1/2/3->0, r>=4->1
//  p3 (all 3s): r=3->0, else 1
//  mu4 (mu>=4, j=0): r=0: mn=4 & R=[4^k] -> 0, mn=4 else -> par(s),
//              mn>=5 -> 1; r=1: mn=4 -> par(s), mn>=5 -> 0;
//              r=2->1, r=3->0, r>=4->1
//  mu3 (mu=3, j=0, |R|>=2): r=0: n3=1: min(Q)=4 -> par(s), min(Q)>=5 -> 0;
//              n3>=2: Q=[4,4] or Q=[5] -> par(s), else -> 1;
//              r=1->1, r=2->1, r=3->0, r>=4->1
//  mu2 (mu=2): r=0: j=1: mn=3 -> 1, mn=4 -> par(s), mn>=5 -> 0; j>=2 -> 1;
//              r=1: j=1 -> 1, j>=2: R=[4] or R=[3,3] -> 1, else par(s);
//              r=2 -> par(s), r=3 -> par(s), r>=4 -> 1
const par = (s) => 2 * (1 - (s % 2));

function def5d9claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 14.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                                          // ones: default 1
  if (Y.length === 1) {                                                  // m1
    const m = Y[0];
    if (m === 2) return 1;
    if (m === 3) return 0;
    if (r === 1 || r === 3) return 0;
    return 1;                                                            // r = 0, 2, >= 4
  }
  if (Y.every(y => y === 2)) {                                          // p2 (j >= 2)
    const j = Y.length;
    if (j === 2) return 0;
    if (r === 1 || r === 2 || r === 3) return 0;
    return 1;                                                            // r = 0, >= 4
  }
  if (Y.every(y => y === 3)) {                                          // p3
    if (r === 3) return 0;
    return 1;
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  if (mu >= 4) {                                                         // mu4
    if (r === 0) {
      if (mn === 4) return R.every(y => y === 4) ? 0 : par(s);
      return 1;                                                          // mn >= 5
    }
    if (r === 1) return mn === 4 ? par(s) : 0;
    if (r === 2) return 1;
    if (r === 3) return 0;
    return 1;                                                            // r >= 4
  }
  if (mu === 3) {                                                        // mu3 (j=0, |R|>=2)
    if (r === 0) {
      const n3 = R.filter(y => y === 3).length;
      const Q = R.filter(y => y !== 3);
      if (n3 === 1) return Q[Q.length - 1] === 4 ? par(s) : 0;          // min(Q)=4 vs >=5
      if (Q.length === 2 && Q[0] === 4 && Q[1] === 4) return par(s);     // Q=[4,4]
      if (Q.length === 1 && Q[0] === 5) return par(s);                   // Q=[5]
      return 1;
    }
    if (r === 3) return 0;
    return 1;                                                            // r = 1, 2, >= 4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 0) {
    if (j === 1) {
      if (mn === 3) return 1;
      if (mn === 4) return par(s);
      return 0;                                                          // mn >= 5
    }
    return 1;                                                            // j >= 2
  }
  if (r === 1) {
    if (j === 1) return 1;
    if (R.length === 1 && R[0] === 4) return 1;                          // R=[4] exception
    if (R.length === 2 && R[0] === 3 && R[1] === 3) return 1;            // R=[3,3] exception
    return par(s);                                                       // j >= 2
  }
  if (r === 2) return par(s);
  if (r === 3) return par(s);
  return 1;                                                              // r >= 4
}
module.exports = { def5d9claim, par };
