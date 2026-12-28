'use strict';
// claims_def5d6.js — DEF5-D6 claim: H(s-5, X, s-11) for sum(X)=s>=11 (kappa=5, D6).
// Empirical law extracted from DEF5-D6 census s=11..24 (7,199 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: par(s) = 2 if s even else 0 (kappa=5 odd -> par, the
// deficit-parity alternation of the D6 family: DEF4-D6 uses parp, K3621).
// Skeleton identical to DEF4-D6 (K3621) with the parp->par value flip;
// equivalently the S6 shape law of K3628 instantiated at kappa=5
// (cross-lane equivalence verified on 28,490 families, s=11..30).
// Law summary (X descending; r = #1s, Y = non-1 parts, mu = min(Y),
// R = parts > 2 of Y, j = #2s):
//  ones      -> par(s) (default layer)
//  m1 (Y=[m]): m=2 -> 0 uniformly (in-domain X=[2,1^r], r>=9); m>=3:
//              r=0->0, r=1->1, r=2->0, r>=3->par(s) (m=3 NOT a singularity)
//  p2 (all 2s): r=2 -> 0, else par(s) (no j-threshold singularity)
//  p3 (all 3s): r=1->1, r=2->0, else par(s)
//  mu4/mu5 (unified): r=0->0, r=1->1, r=2->0, r>=3->par(s)
//  mu3 (n1/R unified, same law as p3): r=1->1, r=2->0, else par(s)
//  mu2 (min=2, mixed): r=1->par(s), r=2->0, r>=3->par(s); r=0:
//      j=1 -> 1 uniformly; j>=2: R=[3] -> 1 (in-domain X=[3,2^j], j>=4),
//      else par(s)
const par = (s) => 2 * (1 - (s % 2));

function def5d6claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 11.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return par(s);                                  // ones: default
  if (Y.length === 1) {                                                // m1
    const m = Y[0];
    if (m === 2) return 0;
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return par(s);                                                    // r >= 3
  }
  if (Y.every(y => y === 2)) {                                        // p2
    if (r === 2) return 0;
    return par(s);
  }
  if (Y.every(y => y === 3)) {                                        // p3
    if (r === 1) return 1;
    if (r === 2) return 0;
    return par(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (mu >= 4) {                                                       // mu4 / mu5 (unified)
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return par(s);                                                    // r >= 3
  }
  if (mu === 3) {                                                      // mu3n1 / mu3R (unified, same as p3)
    if (r === 1) return 1;
    if (r === 2) return 0;
    return par(s);                                                    // r = 0, r >= 3
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 1) return par(s);
  if (r === 2) return 0;
  if (r >= 3) return par(s);
  // r === 0
  if (j === 1) return 1;
  if (R.length === 1 && R[0] === 3) return 1;                          // R=[3] exception
  return par(s);
}
module.exports = { def5d6claim, par };
