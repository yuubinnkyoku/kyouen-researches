'use strict';
// claims_def5d8.js — DEF5-D8 claim: H(s-5, X, s-13) for sum(X)=s>=13 (kappa=5, D8).
// Empirical law extracted from DEF5-D8 census s=13..24 (7,066 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: par(s) = 2*(1-(s%2)) — deficit-5 parity alternation DEF5=par.
// Law summary (X descending; r = #1s, Y = non-1 parts, mu = min(Y),
// R = parts > 2 of Y, j = #2s, mn = min(R), n3 = #3s in R):
//  ones      -> par(s) (default layer)
//  m1 (Y=[m]): m=2 -> 1 uniformly (in-domain r>=11); m>=3: r=0->0, r=1->1,
//              r=2->0, r=3->1, r>=4->par(s)  (m=3 is NOT a singularity at D8)
//  p2 (all 2s): r=0->0, r=3->1, else par(s)
//  p3 (all 3s): r=2->0, r=3->1, else par(s)
//  mu4 (mu>=4, j=0): r=0: mn=4->par(s), mn>=5->0; r=1->1, r=2->0, r=3->1,
//              r>=4->par(s)
//  mu3 (mu=3, j=0, |R|>=2): r=0: n3=1->1, Q=[4]->1 (Q=R minus 3s), else
//              par(s); r=1->par(s), r=2->0, r=3->1, r>=4->par(s)
//  mu2 (mu=2): r=0: j=1 & mn>=4 -> 1, j=1 & mn=3 -> par(s), j>=2 -> 0;
//              r=1: j=1 -> 0, R=[3] -> 0, else par(s);
//              r=2 -> par(s), r=3 -> 1, r>=4 -> par(s)
const par = (s) => 2 * (1 - (s % 2));

function def5d8claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 13.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return par(s);                                  // ones: default
  if (Y.length === 1) {                                                // m1
    const m = Y[0];
    if (m === 2) return 1;
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    if (r === 3) return 1;
    return par(s);                                                    // r >= 4
  }
  if (Y.every(y => y === 2)) {                                        // p2
    if (r === 0) return 0;
    if (r === 3) return 1;
    return par(s);
  }
  if (Y.every(y => y === 3)) {                                        // p3
    if (r === 2) return 0;
    if (r === 3) return 1;
    return par(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (mu >= 4) {                                                      // mu4
    if (r === 0) return R[R.length - 1] === 4 ? par(s) : 0;             // mn=4 vs mn>=5
    if (r === 1) return 1;
    if (r === 2) return 0;
    if (r === 3) return 1;
    return par(s);                                                    // r >= 4
  }
  if (mu === 3) {                                                     // mu3 (j=0, |R|>=2)
    if (r === 0) {
      const n3 = R.filter(y => y === 3).length;
      if (n3 === 1) return 1;
      const Q = R.filter(y => y !== 3);
      if (Q.length === 1 && Q[0] === 4) return 1;                      // R=[4,3^n], n>=2
      return par(s);
    }
    if (r === 2) return 0;
    if (r === 3) return 1;
    return par(s);                                                    // r = 1, r >= 4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 0) {
    if (j === 1) {
      const mn = R[R.length - 1];
      return mn >= 4 ? 1 : par(s);                                    // mn === 3
    }
    return 0;                                                         // j >= 2
  }
  if (r === 1) {
    if (j === 1) return 0;
    if (R.length === 1 && R[0] === 3) return 0;                        // R=[3] exception
    return par(s);
  }
  if (r === 2) return par(s);
  if (r === 3) return 1;
  return par(s);                                                       // r >= 4
}
module.exports = { def5d8claim, par };
