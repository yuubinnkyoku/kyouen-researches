'use strict';
// claims_def2d9.js — DEF2-D9 claim: H(s-2, X, s-11) for sum(X)=s>=11 (kappa=1).
// Empirical law extracted from DEF2-D9 census s=11..24 (7,199 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// parp(s) = 2 if s odd else 0 (same inverted value function as DEF2-D10).
// Copy of the K3602 canonical (sha256 b5bf7d51cb8ef2e82b7aa5e6f612fcc317f2a5247947b0c9161fcb59262dbab9).
const parp = (s) => 2 * (s % 2);

function def2d9claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 11.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                                      // ones
  if (Y.length === 1) {                                              // m1
    const m = Y[0];
    if (m === 3) return 0;              // in-domain r >= 8
    if (r === 1 || r === 3) return 0;
    return 1;
  }
  if (Y.every(y => y === 2)) {                                      // p2
    const j = Y.length;
    if (j === 2) return 0;              // in-domain r >= 7
    if (r === 2) return 0;
    if (r === 1 || r === 3) return 2;
    return 1;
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
    if (r === 0 || r === 1) return parp(s);
    if (r === 3) return 0;
    return 1;                         // r = 2, 4
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    if (n3 === 1) {                                                  // mu3n1
      const R = Y.filter(y => y !== 3);
      if (r === 0) {
        const sig = R.reduce((a, b) => a + b, 0) % 2;
        const has4 = R.includes(4);
        const is44 = R.length === 2 && R[0] === 4 && R[1] === 4;
        return (sig === 0 && has4 && !is44) ? 2 : 0;
      }
      if (r === 3) return 0;
      return 1;                       // r = 1, 2, 4
    }
    // mu3R (n3 >= 2)
    const R = Y.filter(y => y !== 3);
    if (r === 0) {
      const rk = R.join(',');
      if (rk === '5' || rk === '4,4') return parp(s);
      return 1;
    }
    if (r === 3) return 0;
    return 1;                         // r = 1, 2, 4
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = R[R.length - 1];
  const rk = R.join(',');
  if (r === 2 || r === 3) return parp(s);
  if (r === 4) return 1;
  if (r === 0) {
    if (j === 1) {
      if (mn === 3) return 1;
      if (sig === 0) return 0;
      return mn === 4 ? 2 : 0;
    }
    return 1;                         // j >= 2
  }
  // r === 1
  if (sig === 1) return j === 1 ? 1 : 0;
  if (j === 1) return 1;
  return (rk === '3,3' || rk === '4') ? 1 : 2;
}
module.exports = { def2d9claim, parp };
