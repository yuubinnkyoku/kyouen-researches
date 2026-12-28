'use strict';
// claims_def3d9.js — DEF3-D9 claim: H(s-3, X, s-12) for sum(X)=s>=12 (kappa=3).
// Empirical law extracted from DEF3-D9 census s=12..24 (7,143 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// par(s) = 2 if s even else 0 (value function of DEF3-D10, shared).
// Copy of the K3606 canonical (sha256 c45897b6e7d6edbedce0dbbec306b39985abcfaa4a18439ab4ef9dfca9879a17).
const par = (s) => 2 * (1 - (s % 2));

function def3d9claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 12.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                                      // ones
  if (Y.length === 1) {                                              // m1
    const m = Y[0];
    if (m === 2) return 1;
    if (m === 3) return 0;
    if (m <= 8) return 1;                                            // m = 4..8
    return (r === 1 || r === 3) ? 0 : 1;                             // m >= 9
  }
  if (Y.every(y => y === 2)) {                                      // p2
    const j = Y.length;
    if (j === 2) return 0;              // in-domain r >= 8
    if (j >= 5 && (r === 1 || r === 2 || r === 3)) return 0;
    return 1;                            // j = 3, 4; j >= 5 with r = 0 or r >= 4
  }
  if (Y.every(y => y === 3)) {                                      // p3
    if (r === 3) return 0;
    return 1;
  }
  if (r >= 5) return 1;                                              // uniform tail
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                                    // mu5
    if (r === 1 || r === 3) return 0;
    return 1;
  }
  if (mu === 4) {                                                   // mu4
    if (r === 0 || r === 1) {
      const R = Y.filter(y => y > 4);
      if (R.length === 0) return 0;      // all parts are 4
      return par(s);
    }
    if (r === 3) return 0;
    return 1;                            // r = 2, 4
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    if (n3 === 1) {                                                  // mu3n1
      const R = Y.filter(y => y !== 3);
      if (r === 0) {
        return (R.includes(4) && s % 2 === 0) ? 2 : 0;
      }
      if (r === 3) return 0;
      return 1;                          // r = 1, 2, 4
    }
    // mu3R (n3 >= 2)
    const R = Y.filter(y => y !== 3);
    if (r === 0) {
      const rk = R.join(',');
      if (rk === '5' || rk === '4,4') return par(s);
      return 1;
    }
    if (r === 3) return 0;
    return 1;                          // r = 1, 2, 4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = R[R.length - 1];
  const rk = R.join(',');
  if (r === 2 || r === 3) return par(s);
  if (r >= 4) return 1;
  if (r === 0) {
    if (j === 1) {
      if (mn === 3) return 1;
      if (sig === 0) return mn === 4 ? 2 : 0;
      return 0;                          // sig === 1, mn >= 4
    }
    return 1;                            // j >= 2
  }
  // r === 1
  if (sig === 0) {
    if (j === 1) return 1;
    return (rk === '3,3' || rk === '4') ? 1 : 0;   // j >= 2 (exc need j >= 3 in-domain)
  }
  return j === 1 ? 1 : 2;                 // sig === 1
}
module.exports = { def3d9claim, par };
