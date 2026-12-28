'use strict';
// claims_def3d7.js — DEF3-D7 claim: H(s-3, X, s-10) for sum(X)=s>=10 (kappa=1).
// Empirical law extracted from DEF3-D7 census s=10..24 (7,241 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: par(s) = 2 if s even else 0 (DEF3 family parity function,
// parity inverted vs DEF2's parp).
// Law summary (X descending; r = #1s, Y = non-1 parts, mu = min(Y)):
//  ones            -> 0 uniformly (unlike DEF2-D5/D6/D8, NOT the default layer)
//  m1 (Y=[m]):     m=2 -> par(s) (in-domain r>=8); m=3 -> 1 (in-domain r>=7);
//                  m>=4: r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> par(s)
//  p2 (all 2s):    j=2 -> 1 (in-domain r>=6); j>=3: r<=2 -> 1, r>=3 -> par(s)
//  p3 (all 3s):    r=0 -> 0, r=2 -> 1, else par(s)
//  mu4/mu5:        r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> par(s)
//  mu3 (n1 and R): r=2 -> 1, else par(s)
//  mu2 (min=2, mixed): r=1,r=2 -> 1; r>=3 -> par(s); r=0 split by j=#2s:
//      j=1:  min(R)=3 and s even -> 2, else 0
//      j>=2: R=[3,3] or R=[4] -> 2, else 1   (R = parts > 2, descending)
const par = (s) => (s % 2 === 0 ? 2 : 0);

function def3d7claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 10.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                                        // ones
  if (Y.length === 1) {                                                // m1
    const m = Y[0];
    if (m === 2) return par(s);                // in-domain r >= 8
    if (m === 3) return 1;                      // in-domain r >= 7
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return par(s);                              // r >= 3
  }
  if (Y.every(y => y === 2)) {                                         // p2 (j >= 2)
    const j = Y.length;
    if (j === 2) return 1;                      // in-domain r >= 6
    return r <= 2 ? 1 : par(s);                 // j >= 3
  }
  if (Y.every(y => y === 3)) {                                         // p3
    if (r === 0) return 0;
    if (r === 2) return 1;
    return par(s);
  }
  const mu = Y[Y.length - 1];
  if (mu >= 4) {                                                       // mu4 / mu5
    if (r === 0) return 1;
    if (r === 1) return 0;
    if (r === 2) return 1;
    return par(s);                              // r >= 3
  }
  if (mu === 3) return r === 2 ? 1 : par(s);    // mu3n1 / mu3R
  // mu2: min non-1 part is 2, mixed with parts >= 3.
  if (r === 1 || r === 2) return 1;
  if (r >= 3) return par(s);
  // r === 0
  const R = Y.filter(y => y !== 2);              // parts > 2, descending
  const j = Y.length - R.length;                 // #2s
  if (j === 1) {
    const mn = R[R.length - 1];
    return (mn === 3 && s % 2 === 0) ? 2 : 0;
  }
  if (R.length === 1 && R[0] === 4) return 2;
  if (R.length === 2 && R[0] === 3 && R[1] === 3) return 2;
  return 1;
}

module.exports = { par, def3d7claim };
