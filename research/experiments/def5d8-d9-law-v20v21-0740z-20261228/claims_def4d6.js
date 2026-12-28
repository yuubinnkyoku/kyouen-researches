'use strict';
// claims_def4d6.js — DEF4-D6 claim: H(s-4, X, s-10) for sum(X)=s>=10 (kappa=4, D6).
// Empirical law extracted from DEF4-D6 census s=10..24 (7,241 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2*(s%2) — deficit-4 parity alternation DEF4=parp.
// Law summary (X descending; r = #1s, Y = non-1 parts, mu = min(Y),
// R = parts > 2 of Y, j = #2s):
//  ones      -> parp(s) (default layer RESTORED at D6; D7/D8/D9 differ)
//  m1 (Y=[m]): m=2 -> 0 uniformly (in-domain r>=8); m>=3: r=0->0, r=1->1,
//              r=2->0, r>=3->parp(s)  (m=3 is NOT a singularity at D6:
//              the m=3->1 singularity is D7-specific, kappa=2,3,4)
//  p2 (all 2s) -> parp(s) uniformly (in-domain j>=5 for r=0)
//  p3 (all 3s): r=1->1, r=2->0, else parp(s)
//  mu4/mu5 (unified): r=0->0, r=1->1, r=2->0, r>=3->parp(s)
//  mu3 (n1/R unified): r=1->1, r=2->0, else parp(s)
//  mu2 (min=2, mixed): r=1->parp(s), r=2->0, r>=3->parp(s); r=0:
//      j=1 -> 1 uniformly; j>=2: R=[3] -> 1, else parp(s)
const parp = (s) => 2 * (s % 2);

function def4d6claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 10.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return parp(s);                                  // ones: default
  if (Y.length === 1) {                                                // m1
    const m = Y[0];
    if (m === 2) return 0;
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return parp(s);                                                    // r >= 3
  }
  if (Y.every(y => y === 2)) return parp(s);                           // p2
  if (Y.every(y => y === 3)) {                                         // p3
    if (r === 1) return 1;
    if (r === 2) return 0;
    return parp(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (mu >= 4) {                                                       // mu4 / mu5 (unified)
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return parp(s);                                                    // r >= 3
  }
  if (mu === 3) {                                                      // mu3n1 / mu3R (unified)
    if (r === 1) return 1;
    if (r === 2) return 0;
    return parp(s);                                                    // r = 0, r >= 3
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 1) return parp(s);
  if (r === 2) return 0;
  if (r >= 3) return parp(s);
  // r === 0
  if (j === 1) return 1;
  if (R.length === 1 && R[0] === 3) return 1;                          // R=[3] exception
  return parp(s);
}
module.exports = { def4d6claim, parp };
