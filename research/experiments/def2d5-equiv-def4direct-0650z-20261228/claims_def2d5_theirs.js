'use strict';
// claims_def2d5.js — DEF2-D5 claim: H(s-2, X, s-7) for sum(X)=s>=7 (kappa=1).
// Empirical law extracted from DEF2-D5 census s=7..24 (7,308 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2 if s odd else 0 (DEF2 family parity function).
// D5 collapses most classes: default is r=1 -> 0, else 1; parp(s) survives
// only in m1(m=3), p2 (all-2s) and mu2 (mixed min=2) exception layers.
const parp = (s) => 2 * (s % 2);

function def2d5claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 7.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                                        // ones (r=s>=7)
  if (Y.length === 1) {                                                // m1
    if (Y[0] === 3) return parp(s);            // in-domain r >= 4
    return r === 1 ? 0 : 1;
  }
  if (Y.every(y => y === 2)) {                                         // p2 (j >= 2)
    const j = Y.length;
    if (j === 2) return parp(s);               // in-domain r >= 3
    return r <= 1 ? parp(s) : 1;               // j >= 3
  }
  const mu = Y[Y.length - 1];
  if (mu === 2) return r <= 1 ? parp(s) : 1;   // mu2 (mixed with parts >= 3)
  // p3 / mu5 / mu4 / mu3 (n1 and R): all unified to the default layer.
  return r === 1 ? 0 : 1;
}

module.exports = { parp, def2d5claim };
