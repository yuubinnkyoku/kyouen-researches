'use strict';
// claims_def2d7.js — DEF2-D7 claim: H(s-2, X, s-9) for sum(X)=s>=9 (kappa=1).
// [K3610 kit] Verbatim copy of the 0545z lane's claims_def2d7.js as published
// in research/experiments/def2d7-law-v10-0545z-20261228/ (K3609, commit f75f82b4).
// Empirical law extracted from DEF2-D7 census s=9..24 (7,271 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2 if s odd else 0 (DEF2 family parity function).
// Classification: r=#1s, Y=X minus 1s, mu=min(Y), R=Y minus 2s, j=#2s,
//                 mn=min(R), sig=sum(R).
const parp = (s) => 2 * (s % 2);

function def2d7claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 9.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                                      // ones
  if (Y.length === 1) {                                              // m1
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    // r >= 3
    if (Y[0] === 3) return 1;
    return parp(s);                    // m = 2 (r>=7 in domain) or m >= 4
  }
  const mu = Y[Y.length - 1];
  if (Y.every(y => y === 2)) {                                      // p2
    const j = Y.length;
    if (j === 2) return 1;             // in-domain r >= 5
    // j >= 3
    if (r <= 2) return 1;
    return parp(s);
  }
  if (Y.every(y => y === 3)) {                                      // p3
    if (r === 0) return 0;
    if (r === 2) return 1;
    return parp(s);
  }
  if (mu >= 5) {                                                    // mu5
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return parp(s);
  }
  if (mu === 4) {                                                   // mu4
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return parp(s);
  }
  // mu === 3 (p3 handled above; here mixed 3s and >=4)
  if (mu === 3) {                                                   // mu3 (n1 and R unified)
    if (r === 2) return 1;
    return parp(s);
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (r >= 3) return parp(s);
  if (r === 1 || r === 2) return 1;
  // r === 0
  if (j === 1) {
    const sig = R.reduce((a, b) => a + b, 0);
    return (R[R.length - 1] === 3 && sig % 2 === 1) ? 2 : 0;
  }
  // j >= 2
  const rk = R.join(',');
  if (rk === '3,3' || rk === '4') return 0;
  return 1;
}

module.exports = { parp, def2d7claim };
