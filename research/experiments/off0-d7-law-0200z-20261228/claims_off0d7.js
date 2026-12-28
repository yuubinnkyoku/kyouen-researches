// claims_off0d7.js — OFF0-D7 claim: H(s, X, s-7) for sum(X)=s, s>=1 (kappa=1).
// Empirical law extracted from OFF0-D7 census s=1..24 (7,337 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
'use strict';
const cP = (s) => 2 * (s % 2); // 2 if s odd else 0

function off0d7claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return (s === 1 || s === 3) ? 1 : 0;   // ones
  if (r >= 3) {                                                // uniform tail law
    if (Y.length === 1 && Y[0] === 2 && r === 3) return 1;     // m1 m=2 r=3
    if (Y.length === 1 && Y[0] === 3) return 1;                // m1 m=3
    if (Y.every(y => y === 2) && Y.length === 2) return 1;     // p2 j=2
    return cP(s);
  }
  if (Y.length === 1) {                                        // m1
    const m = Y[0];
    if (m === 2 && r <= 3) return r % 2;
    if (m === 4 && r <= 1) return r % 2;
    if (m === 6 && r === 0) return 0;
    if (r === 0 || r === 2) return 1;
    if (r === 1) return 0;
    return cP(s); // unreachable for r<=2 except none; kept for safety
  }
  const mu = Y[Y.length - 1];
  if (Y.every(y => y === 2)) {                                 // p2
    const j = Y.length;
    if (r === 0) return (j === 2 || j === 3) ? 0 : 1;
    return 1; // r=1,2
  }
  if (Y.every(y => y === 3)) {                                 // p3
    const j = Y.length;
    if (r === 0) return 0;
    if (r === 1) return j === 2 ? 0 : cP(s);
    return 1; // r=2
  }
  if (mu >= 5 || mu === 4) {                                    // mu5, mu4 (same law)
    if (r === 0 || r === 2) return 1;
    return 0; // r=1
  }
  if (mu === 3) {                                              // mu3n1, mu3R (same law)
    if (r === 2) return 1;
    return cP(s); // r=0,1
  }
  // mu2: min(Y) === 2
  const R = Y.filter(y => y !== 2);
  const k = Y.length - R.length;
  if (r === 2) return 1;
  if (r === 1) {
    if (R.length === 1 && k === 1 && (R[0] === 3 || R[0] === 4)) return cP(s); // {3,2,1},{4,2,1}
    return 1;
  }
  // r === 0
  if (R.length === 1) {                                        // mu2a
    const m = R[0];
    if (m === 4) return 0;
    if (k === 1 && m >= 5) return 0;
    if (m === 3 && k === 2) return 0;
    return 1;
  }
  if (R.length === 2) {                                        // mu2ab
    if (R[0] === 3 && R[1] === 3) return 0;
    if (k === 1) return R[1] === 3 ? cP(s) : 0;
    return 1;
  }
  // mu2R3
  if (k === 1) return R[R.length - 1] === 3 ? cP(s) : 0;
  return 1;
}
module.exports = { off0d7claim, cP };
