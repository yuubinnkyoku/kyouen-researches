'use strict';
// claims_def3d8.js — DEF3-D8 claim: H(s-3, X, s-11) for sum(X)=s>=11 (kappa=1).
// Empirical law extracted from DEF3-D8 census s=11..24 (7,199 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
// Default: r in {0,2}->0, r in {1,3}->1, r>=4->par(s); par(s)=2 if s even else 0.
const par = (s) => 2 * (1 - (s % 2));

function def3d8claim(s, X) {
  // X: array of ints >=1 (multiset, sorted descending), sum(X) === s >= 11.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const def = (r < 4) ? (r % 2) : par(s);           // r%2: 0,1,0,1 for r=0..3
  if (Y.length === 0) return def;                                    // ones (r>=11 => par(s))
  if (Y.length === 1) {                                              // m1
    const m = Y[0];
    if (m === 2) return 1;
    return def;
  }
  if (Y.every(y => y === 2)) {                                      // p2
    const j = Y.length;
    if (j <= 3) return par(s);          // in-domain r >= 4 for j=2,3
    if (r === 1 || r === 2) return par(s);
    return def;                          // r=0->0, r=3->1, r>=4->par
  }
  if (Y.every(y => y === 3)) {                                      // p3
    if (r === 2 || r === 3) return def;
    return par(s);
  }
  const mu = Y[Y.length - 1];                                       // min part
  if (mu >= 5) return def;                                          // mu5: pure default
  if (mu === 4) {                                                   // mu4
    if (r === 0) return par(s);
    return def;
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    const R = Y.filter(y => y !== 3);
    if (n3 === 1) {                                                  // mu3n1
      if (r === 0) return 1;
      if (r === 1) return par(s);
      return def;
    }
    // mu3R (n3 >= 2)
    if (r === 0) return (R.length === 1 && R[0] === 4) ? 1 : par(s);
    if (r === 1) return par(s);
    return def;
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = R[R.length - 1];
  if (r === 0) {
    if (j === 1) return mn === 3 ? par(s) : 1;
    return 0;
  }
  if (r === 1) {
    if (j === 1) return 0;
    return (R.length === 1 && R[0] === 3) ? 0 : par(s);
  }
  if (r === 2) return par(s);
  return def;                          // r=3->1, r>=4->par(s)
}
module.exports = { def3d8claim, par };
