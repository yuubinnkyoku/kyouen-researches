'use strict';
// claims_def3d9.js — DEF3-D9 claim: H(s-3, X, s-12) for sum(X)=s>=12 (kappa=1).
// Empirical law extracted from DEF3-D9 census s=12..24 (7,143 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Value function: base 1 (NOT par/parp — d=9 with k=3 matches the DEF2-D9
// "small-value" regime: dominant value 1, par(s) only in specific classes).
// par(s) = 2 if s even else 0.
const par = (s) => 2 * (1 - (s % 2));

function def3d9claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 12.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                                      // ones
  if (Y.length === 1) {                                              // m1
    const m = Y[0];
    if (m === 3) return 0;
    if (r === 1 || r === 3) return 0;
    return 1;
  }
  if (Y.every(y => y === 2)) {                                      // p2
    const j = Y.length;
    if (j === 2) return 0;              // in-domain r >= 8
    if (r === 1 || r === 2 || r === 3) return 0;
    return 1;                           // r = 0 or r >= 4
  }
  if (Y.every(y => y === 3)) {                                      // p3
    if (r === 3) return 0;
    return 1;
  }
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                                    // mu5
    if (r === 1 || r === 3) return 0;
    return 1;
  }
  if (mu === 4) {                                                   // mu4
    const R4 = Y.filter(y => y > 4);
    if (r === 0) return R4.length === 0 ? 0 : par(s);   // all-4s -> 0
    if (r === 1) return par(s);
    if (r === 2) return 1;
    if (r === 3) return 0;
    return 1;                           // r >= 4
  }
  // mu === 3
  const n3 = Y.filter(y => y === 3).length;
  const R3 = Y.filter(y => y !== 3);
  if (n3 === 1) {                                                   // mu3n1
    if (r === 0) {
      const sig = R3.reduce((a, b) => a + b, 0) % 2;
      const has4 = R3.includes(4);
      return (sig === 1 && has4) ? 2 : 0;
    }
    if (r === 3) return 0;
    return 1;                           // r = 1, 2, >=4
  }
  // mu3R (n3 >= 2)
  const rk3 = R3.join(',');
  if (r === 0) return (rk3 === '5' || rk3 === '4,4') ? par(s) : 1;
  if (r === 3) return 0;
  return 1;                             // r = 1, 2, >=4
}

// mu2 is folded into the main dispatcher for a single entry point
function def3d9claimFull(s, X) {
  const Y = X.filter(x => x !== 1);
  const r = X.length - Y.length;
  if (Y.length >= 2 && Y[Y.length - 1] === 2 && !Y.every(y => y === 2)) {
    const R = Y.filter(y => y !== 2);
    const j = Y.length - R.length;
    const rk = R.join(',');
    const mn = R[R.length - 1];
    if (r === 0) {
      if (j === 1) {
        if (mn === 3) return 1;
        if (mn === 4) return par(s);
        return 0;                       // mn >= 5
      }
      return 1;                         // j >= 2
    }
    if (r === 1) {
      if (j === 1) return 1;
      return (rk === '4' || rk === '3,3') ? 1 : par(s);   // j >= 2
    }
    if (r === 2 || r === 3) return par(s);
    return 1;                             // r >= 4
  }
  return def3d9claim(s, X);
}

module.exports = { par, def3d9claim, def3d9claimFull };
