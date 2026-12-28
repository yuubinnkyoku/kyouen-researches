// claims_def1d9.js — DEF1-D9 claim: H(s-1, X, s-10) for sum(X)=s, s>=10 (kappa=1).
// Empirical law extracted from DEF1-D9 census s=10..30 (28,532 families),
// machine-verified bad=0 there; OOS envelope see report.
// Status: CLAIM (empirical law), NOT a theorem.
'use strict';
const par = (s) => (s % 2 === 0 ? 2 : 0);

function def1d9claim(s, X) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 1;                       // ones
  if (Y.length === 1) {                               // m1
    const m = Y[0];
    if (m === 3) return 0;
    return (r % 2 === 1 && r <= 3) ? 0 : 1;
  }
  const mu = Y[Y.length - 1];
  if (Y.every(y => y === 2)) {                       // p2
    const j = Y.length;
    if (j === 2) return 0;
    if (r >= 4) return 1;
    if (j === 4 && r === 2) return 2;
    if (r === 0) return 1;
    return 0;                                        // r in {1,2,3}
  }
  if (Y.every(y => y === 3)) return r === 3 ? 0 : 1; // p3
  if (mu >= 5) return (r % 2 === 1 && r <= 3) ? 0 : 1; // mu5
  if (mu === 4) {                                     // mu4: Y=[R,4^n4]
    if (r >= 2) return (r % 2 === 1 && r <= 3) ? 0 : 1;
    const n4 = Y.filter(y => y === 4).length;
    const R = Y.filter(y => y > 4);
    if (r === 0 && R.length === 0) return 0; // [4^n4], n4>=3: all 0
    return par(s);
  }
  if (mu === 3) {                                     // mu3
    const n3 = Y.filter(y => y === 3).length;
    const R = Y.filter(y => y > 3);
    if (n3 >= 2) {                                    // mu3R
      if (r === 0) {
        const key = R.join(',');
        if (key === '5' || key === '4,4') return par(s);
        if (key === '4' && n3 === 2) return 0;
        return 1;
      }
      return r === 3 ? 0 : 1;
    }
    // mu3n1: Y = [R, 3]
    if (r >= 1) return r === 3 ? 0 : 1;
    return (R.includes(4) && R.reduce((a, b) => a + b, 0) % 2 === 1) ? 2 : 0;
  }
  // mu2: Y = [R, 2^j]
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (r >= 4) return 1;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = R[R.length - 1];
  const key = R.join(',');
  let vec;
  if (sig === 1) {
    if (j === 1) vec = (mn === 3) ? [1, 1, 0, 2] : [0, 1, 0, 2];
    else vec = [1, 2, 0, 2];
  } else {
    if (j === 1) {
      if (mn >= 5) vec = [0, 1, 2, 0];
      else if (mn === 4) vec = (key === '4,4') ? [0, 1, 2, 0] : [2, 1, 2, 0];
      else vec = (key === '5,3') ? [2, 1, 2, 0] : [1, 1, 2, 0]; // mn === 3
    } else {
      vec = (key === '3,3' || key === '4') ? [1, 1, 2, 0] : [1, 0, 2, 0];
    }
  }
  return vec[r];
}
module.exports = { def1d9claim, par };
