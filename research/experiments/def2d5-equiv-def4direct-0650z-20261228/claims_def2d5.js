'use strict';
// claims_def2d5.js — DEF2-D5 claim: H(s-2, X, s-7) for sum(X)=s>=7 (kappa=1).
// Empirical law extracted from DEF2-D5 census s=7..24 (7,308 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Default value 1 (D5 level is default-1, unlike D6/D7/D8 parp-default).
// Classification: r=#1s, Y=X minus 1s, mu=min(Y), R=Y minus 2s, j=#2s.
const parp = (s) => 2 * (s % 2);

function def2d5claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 7.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                                         // ones -> 1
  if (Y.length === 1) {                                                  // m1
    if (r === 1) return 0;
    if (Y[0] === 3) return parp(s);       // in-domain r >= 4
    return 1;
  }
  if (Y.every(y => y === 2)) {                                           // p2
    const j = Y.length;
    if (j === 2) return parp(s);         // in-domain r >= 3
    if (r <= 1) return parp(s);          // r=0 (j>=4, s even -> 0), r=1 (j>=3, s odd -> 2)
    return 1;
  }
  if (Y.every(y => y === 3)) {                                           // p3
    if (r === 1) return 0;
    return 1;
  }
  const mu = Y[Y.length - 1];
  if (mu >= 3) {                                                         // mu5/mu4/mu3 (n1/R unified)
    if (r === 1) return 0;
    return 1;
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r <= 1) return parp(s);
  return 1;
}

module.exports = { parp, def2d5claim };
