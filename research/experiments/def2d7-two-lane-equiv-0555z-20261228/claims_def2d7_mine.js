'use strict';
// claims_def2d7.js — DEF2-D7 claim: H(s-2, X, s-9) for sum(X)=s>=9 (kappa=1).
// Empirical law extracted from DEF2-D7 census s=9..24 (7,271 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2 if s odd else 0 (deficit-2 parity-inverse).
const parp = (s) => 2 * (s % 2);

function def2d7claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 9.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                                       // ones (r>=9)
  if (Y.length === 1) {                                              // m1: X=[m,1^r]
    const m = Y[0];
    if (m === 3) return 1;
    if (r <= 2) return (r === 1) ? 0 : 1;                            // r=0,2->1, r=1->0
    return parp(s);                                                  // r>=3
  }
  if (Y.every(y => y === 2)) {                                      // p2 (j>=2)
    const j = Y.length;
    if (j === 2) return 1;
    if (r <= 2) return 1;                                            // r=0,1,2 (in-domain j>=4)
    return parp(s);                                                  // r>=3
  }
  if (Y.every(y => y === 3)) {                                      // p3 (k>=2)
    if (r === 0) return 0;
    if (r === 2) return 1;
    return parp(s);                                                  // r=1, r>=3
  }
  const mu = Y[Y.length - 1];                                       // min part
  if (mu >= 5) {                                                     // mu5
    if (r <= 2) return (r === 1) ? 0 : 1;
    return parp(s);
  }
  if (mu === 4) {                                                    // mu4
    if (r <= 2) return (r === 1) ? 0 : 1;
    return parp(s);
  }
  if (mu === 3) {                                                    // mu3 (n1 and R unified)
    if (r === 2) return 1;
    return parp(s);                                                  // r=0,1 and r>=3
  }
  // mu2: min part 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  if (r === 0) {
    if (j === 1) return (mn === 3) ? parp(s) : 0;
    if (R.length === 1 && R[0] === 4) return 0;                     // R=[4]
    if (R.length === 2 && R[0] === 3 && R[1] === 3) return 0;        // R=[3,3]
    return 1;
  }
  if (r <= 2) return 1;                                              // r=1,2
  return parp(s);                                                    // r>=3
}
module.exports = { def2d7claim, parp };
