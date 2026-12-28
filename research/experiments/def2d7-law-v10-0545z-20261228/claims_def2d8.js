'use strict';
// claims_def2d8.js — DEF2-D8 claim: H(s-2, X, s-10) for sum(X)=s>=10 (kappa=1).
// Empirical law extracted from DEF2-D8 census s=10..24 (7,241 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// parp(s) = 2 if s odd else 0 (same value function as the DEF2-D10 law, K3599).
// Copy of the K3601 canonical (sha256 299283c62be93eac3ebdb66d801d9da30e353b3c4e1310da9d0f54d4576b5eae).
const parp = (s) => 2 * (s % 2);

function def2d8claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 10.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return parp(s);                              // ones
  if (Y.length === 1) {                                            // m1
    const m = Y[0];
    if (m === 2) return 1;             // in-domain r>=8
    if (r === 1 || r === 3) return 1;
    if (m % 2 === 1 && (r === 0 || r === 2)) return 0;
    return parp(s);                    // r>=4 even m / r>=5 odd m
  }
  if (Y.every(y => y === 2)) {                                     // p2
    if (r === 3) return 1;
    return parp(s);
  }
  if (Y.every(y => y === 3)) {                                     // p3
    if (r === 3) return 1;
    if (r === 2 && s % 2 === 1) return 0;
    return parp(s);
  }
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                                   // mu5
    if (r === 0) return 0;
    if (r === 1 || r === 3) return 1;
    if (r === 2) return 0;
    return parp(s);                   // r >= 4
  }
  if (mu === 4) {                                                  // mu4
    if (r === 1 || r === 3) return 1;
    if (r === 2) return 0;
    return parp(s);                   // r=0, r>=4
  }
  if (mu === 3) {                                                  // mu3n1 + mu3R
    if (r === 0) {
      const n3 = Y.filter(y => y === 3).length;
      const R3 = Y.filter(y => y !== 3);
      if (n3 === 1 || R3.join(',') === '4') return 1;
      return parp(s);
    }
    if (r === 2) return 0;
    if (r === 3) return 1;
    return parp(s);                   // r=1, r>=4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  if (r === 3) return 1;
  if (r === 0) {
    if (j === 1) return mn >= 4 ? 1 : parp(s);
    const rk = R.join(',');
    if (rk === '5' || rk === '4,3' || rk === '3,3,3') return 2;  // tight: sum(R)=2|R|+3, parts>=3
    return 0;                        // j >= 2
  }
  if (r === 1) {
    if (j === 1) return 0;
    return parp(s);                  // j >= 2
  }
  return parp(s);                     // r=2, r>=4
}
module.exports = { def2d8claim, parp };
