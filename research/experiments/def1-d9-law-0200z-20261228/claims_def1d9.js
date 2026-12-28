// claims_def1d9.js — DEF1-D9 claim: H(s-1, X, s-10) for sum(X)=s, s>=11 (kappa=1).
// Empirical law extracted from def1-d9 census s=11..30 (28,490 families).
// Status: CLAIM (empirical law), NOT a theorem. Envelope: see report.
'use strict';
const par = (s) => (s % 2 === 0 ? 2 : 0);

function def1d9claim(s, X) {
  // X: array of ints >=1 (multiset), sum(X) === s, s >= 11.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                    // ones
  if (Y.length === 1) {                            // m1
    const m = Y[0];
    if (r === 1 || r === 3) return 0;
    if (m === 3 && r >= 8) return 0;
    return 1;
  }
  const mu = Y[Y.length - 1];                       // min of Y (X sorted desc)
  if (Y.every(y => y === 2)) {                     // p2, j twos
    const j = Y.length;
    if (r === 1 || r === 2 || r === 3) return 0;
    if (j === 2 && r >= 7) return 0;
    return 1;
  }
  if (Y.every(y => y === 3)) {                     // p3
    return r === 3 ? 0 : 1;
  }
  if (mu >= 5) {                                   // mu5
    return (r === 1 || r === 3) ? 0 : 1;
  }
  if (mu === 4) {                                  // mu4
    if (r === 0) {
      if (Y.every(y => y === 4)) return 0;
      return par(s);
    }
    if (r === 1) return par(s);
    if (r === 2) return 1;
    if (r === 3) return 0;
    return 1;
  }
  const n3 = Y.filter(y => y === 3).length;
  if (mu === 3) {
    if (n3 === 1) {                                // mu3n1: Y = {3} + Z (>=4)
      if (r === 0) return Y.includes(4) ? par(s) : 0;
      if (r === 3) return 0;
      return 1;
    }
    // mu3R: >=2 threes
    if (r === 0) {
      const Z = Y.filter(y => y !== 3);            // non-3 parts
      const fam = Z.length === 1 && Z[0] === 5 ? true
                : Z.length === 2 && Z[0] === 4 && Z[1] === 4 ? true : false;
      if (fam && n3 >= 2) return par(s);
      return 1;
    }
    if (r === 3) return 0;
    return 1;
  }
  // mu2: min(Y)===2 (at least one 2), R = non-2 parts (>=3)
  const R = Y.filter(y => y !== 2);
  const k = Y.length - R.length;                   // #2s
  const minR = R[R.length - 1];
  if (r === 0) {
    if (k === 1) return minR === 3 ? 1 : minR === 4 ? par(s) : 0;
    return 1;
  }
  if (r === 1) {
    if (k === 1) return 1;
    if (R.length === 1 && R[0] === 4) return 1;    // {4, 2^k}
    if (R.length === 2 && R[0] === 3 && R[1] === 3) return 1; // {3,3,2^k}
    return par(s);
  }
  if (r === 2 || r === 3) return par(s);
  return 1;
}
module.exports = { def1d9claim, par };
