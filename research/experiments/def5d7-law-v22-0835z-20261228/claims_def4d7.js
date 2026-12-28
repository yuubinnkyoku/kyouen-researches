'use strict';
// claims_def4d7.js — DEF4-D7 claim: H(s-4, X, s-11) for sum(X)=s>=11 (kappa=4, D7).
// Empirical law extracted from DEF4-D7 census s=11..24 (7,199 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2*(s%2) — deficit-4 parity alternation DEF4=parp.
// Law summary (X descending; r = #1s, Y = non-1 parts, mu = min(Y),
// R = parts > 2 of Y, j = #2s, mn = min(R)):
//  ones      -> 0 uniformly (NOT the default layer, same as DEF3-D7)
//  m1 (Y=[m]): m=3 -> 1 (singularity, echoes DEF3-D7); m=2/m>=4:
//              r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> parp(s)
//              (m=2..8 force r>=3 in-domain, so only the parp layer is visible)
//  p2 (all 2s): j=2 -> 1 (in-domain r>=7); j>=3: r<=2 -> 1, r>=3 -> parp(s)
//  p3 (all 3s): r=0 -> 0, r=2 -> 1, else parp(s)  (identical to DEF3-D7 p3)
//  mu4/mu5 (unified): r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> parp(s)
//  mu3 (n1 and R unified, NO R=[4] exception at D7): r=2 -> 1, else parp(s)
//  mu2 (min=2, mixed): r=1,r=2 -> 1; r>=3 -> parp(s); r=0 split by j:
//      j=1:  mn=3 and s odd -> 2, else 0
//      j>=2: R=[4] or R=[3,3] -> 0, else 1   (tight set, value 0 not 2)
const parp = (s) => 2 * (s % 2);

function def4d7claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 11.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                                       // ones: uniform 0
  if (Y.length === 1) {                                               // m1
    const m = Y[0];
    if (m === 3) return 1;                                            // m=3 singularity
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return parp(s);                                                  // r >= 3
  }
  if (Y.every(y => y === 2)) {                                       // p2
    const j = Y.length;
    if (j === 2) return 1;
    return r <= 2 ? 1 : parp(s);                                     // j >= 3
  }
  if (Y.every(y => y === 3)) {                                       // p3
    if (r === 0) return 0;
    if (r === 2) return 1;
    return parp(s);                                                  // r = 1, r >= 3
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  if (mu >= 4) {                                                     // mu4 / mu5 (unified)
    if (r === 0 || r === 2) return 1;
    if (r === 1) return 0;
    return parp(s);                                                  // r >= 3
  }
  // mu === 3 (mu3n1 and mu3R unified, no R=[4] exception at D7)
  if (r === 2) return 1;
  if (mu === 3) return parp(s);                                      // r = 0, 1, >= 3
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 1 || r === 2) return 1;
  if (r >= 3) return parp(s);
  // r === 0
  if (j === 1) return (mn === 3 && (s % 2) === 1) ? 2 : 0;
  // j >= 2
  const tight = (R.length === 1 && R[0] === 4) || (R.length === 2 && R[0] === 3 && R[1] === 3);
  return tight ? 0 : 1;
}
module.exports = { def4d7claim, parp };
