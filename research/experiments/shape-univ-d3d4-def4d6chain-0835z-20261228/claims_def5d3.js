'use strict';
// claims_def5d3.js — DEF5-D3 claim: H(s-5, X, s-8) for sum(X)=s>=8 (kappa=5, D3).
// Empirical law extracted from DEF5-D3 census s=8..24 (7,293 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// COMPLETE COLLAPSE law — the lowest D-level law extracted so far (D3):
// the entire class structure (m1/p2/p3/mu2/mu3/mu4/mu5) collapses; the value
// depends only on r = #1s, with a uniform ones rule:
//   ones (r = s)          -> 0 uniformly
//   non-ones, r = 0       -> 1 uniformly (every class, no m/j/R/mu dependence)
//   non-ones, r >= 1      -> par(s) = 2 if s even else 0 (no exceptions)
// Discovered by accident: a sed slip while building the DEF4-D4 census
// (R argument left at s-5 while z was set to s-8) enumerated H(s-5,X,s-8)
// instead; the Python xcheck against the intended DEF4-D4 points returned
// bad=7284, exposing the mis-enumeration, whose values were then identified
// and verified as the DEF5-D3 point.
const par = (s) => 2 * (1 - (s % 2));

function def5d3claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 8.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;                                        // ones -> 0 uniformly
  if (r === 0) return 1;                                               // no 1s -> 1 uniformly
  return par(s);                                                      // r >= 1 -> par(s)
}

module.exports = { def5d3claim, par };
