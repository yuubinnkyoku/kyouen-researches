'use strict';
// claims_def4d4.js — DEF4-D4 claim: H(s-4, X, s-8) for sum(X)=s>=8 (kappa=4, D4).
// Empirical law extracted from DEF4-D4 census s=8..24 (7,293 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: parp(s) = 2 if s odd else 0 (DEF4 family parity function,
// matching DEF2-D4: both even kappa share parp at D4).
// The class/r-layer skeleton is IDENTICAL to the DEF2-D4 canon (K3622,
// git-blob 00b3fc261a): same value function, same m=2 singularity, same
// five-class mu>=3 unification — a cross-kappa same-skeleton pair at D4
// with NO value-function flip (unlike the D7 pairs DEF2/DEF3 and DEF4/DEF5).
// Law summary (X descending; r = #1s, Y = non-1 parts, mu = min(Y)):
//  ones      -> parp(s) (default layer)
//  m1 (Y=[m]): m=2 -> 1 (singularity, in-domain X=[2,1^r], r>=6);
//              else r=0 -> 0, r=1 -> 1, r>=2 -> parp(s)
//  p2 (all 2s): r=1 -> 1, else parp(s)
//  mu>=3 (p3 / mu3 n1+R / mu4 / mu5 unified, five-class): r=0 -> 0,
//              r=1 -> 1, r>=2 -> parp(s)
//  mu2 (min=2, mixed): r=1 -> 1, else parp(s)  (no j/R dependence)
const parp = (s) => 2 * (s % 2);

function def4d4claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 8.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return parp(s);                                  // ones
  if (Y.length === 1) {                                                // m1
    if (Y[0] === 2) return 1;                                           // m=2 singularity (X=[2,1^r], r>=6)
    if (r === 0) return 0;
    if (r === 1) return 1;
    return parp(s);                                                    // r >= 2
  }
  if (Y.every(y => y === 2)) {                                         // p2
    return r === 1 ? 1 : parp(s);
  }
  const mu = Y[Y.length - 1];
  if (mu >= 3) {                                                       // p3 / mu3 (n1 and R unified) / mu4 / mu5
    return r === 0 ? 0 : (r === 1 ? 1 : parp(s));
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  return r === 1 ? 1 : parp(s);                                        // r = 0 and r >= 2 -> parp(s)
}

module.exports = { def4d4claim, parp };
