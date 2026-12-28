'use strict';
// claims_def3d10.js — DEF3-D10 claim: H(s-3, X, s-13) for sum(X)=s>=13 (kappa=1).
// Empirical law extracted from DEF3-D10 census s=13..24 (7,066 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// par(s) = 2 if s even else 0 (value function re-inverts vs DEF2's parp:
// DEF1=par, DEF2=parp, DEF3=par — alternates with deficit parity).
const par = (s) => 2 * ((s + 1) % 2);

function def3d10claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 13.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return par(s);                                // ones
  if (Y.length === 1) {                                             // m1
    const m = Y[0];
    if (m === 2) return 0;              // in-domain r >= 11
    if (m === 4) return 1;              // in-domain r >= 9
    if (r === 0 || r === 2 || r === 4) return 0;
    if (r === 1 || r === 3) return 1;
    return par(s);                      // r >= 5
  }
  if (Y.every(y => y === 2)) {                                      // p2
    const j = Y.length;
    if (j === 2) return par(s);        // in-domain r >= 9
    if (j === 3) return 1;              // in-domain r >= 7
    if (r === 1) return 1;              // in-domain j >= 6
    if (r === 4) return 0;              // in-domain j >= 5
    return par(s);
  }
  if (Y.every(y => y === 3)) {                                      // p3
    if (r === 0) return 0;
    if (r === 3) return 1;
    if (r === 4) return 0;
    return par(s);
  }
  const mu = Y[Y.length - 1];
  if (mu >= 5) {                                                    // mu5
    if (r === 1) return 1;
    if (r === 2) return 0;
    if (r === 3) return 1;
    if (r === 4) return 0;
    if (r === 0) return mu === 5 ? par(s) : 0;
    return par(s);                      // r >= 5
  }
  if (mu === 4) {                                                   // mu4
    if (r === 2) return 0;
    if (r === 3) return 1;
    if (r === 4) return 0;
    if (r === 0) {
      const n4 = Y.filter(y => y === 4).length;
      const R = Y.filter(y => y !== 4);
      if (n4 === 1) return 1;
      if (R.length === 1 && R[0] === 5) return 1;
      return par(s);
    }
    return par(s);                      // r = 1, r >= 5
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    const R = Y.filter(y => y !== 3);
    if (n3 === 1) {                                                 // mu3n1
      if (r === 0) return R.includes(4) ? par(s) : 1;
      if (r === 1) return 0;
      if (r === 3) return 1;
      if (r === 4) return 0;
      return par(s);                  // r = 2, r >= 5
    }
    // mu3R (n3 >= 2)
    const rk = R.join(',');
    if (r === 0) {
      if (rk === '6' || rk === '5,4' || rk === '4,4,4') return par(s);  // tight: sum(R)=3|R|+3, parts>=4
      return 0;
    }
    if (r === 1) {
      if (rk === '4') return 0;
      return par(s);
    }
    if (r === 3) return 1;
    if (r === 4) return 0;
    return par(s);                     // r = 2, r >= 5
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = R[R.length - 1];
  const rk = R.join(',');
  if (r === 0) {
    if (j === 1) {
      if (mn === 3) return 0;
      if (mn === 4) return sig === 0 ? 2 : 0;
      return 1;
    }
    if (j === 2) return 0;
    if (j === 3) return sig === 0 ? 2 : 0;
    if (sig === 0) return (rk === '3,3' || rk === '4') ? 0 : 2;
    return 0;
  }
  if (r === 1) {
    if (j === 1) {
      if (sig === 0) return 0;
      return mn === 3 ? 2 : 0;
    }
    if (sig === 0) return 1;
    return (rk === '5' || rk === '4,3' || rk === '3,3,3') ? 2 : 1;  // tight: sum(R)=2|R|+3, parts>=3
  }
  if (r === 2) {
    if (j === 1) return 1;
    if (sig === 0) return 2;
    if (j >= 4 && rk === '3') return 1;
    return 0;
  }
  if (r === 3) return par(s);
  if (r === 4) return 0;
  if (r >= 8 && j === 1 && rk === '3') return 1;   // [3,2,1^r] exception
  return par(s);                                    // r = 5,6,7; r >= 8 non-exception
}
module.exports = { def3d10claim, par };
