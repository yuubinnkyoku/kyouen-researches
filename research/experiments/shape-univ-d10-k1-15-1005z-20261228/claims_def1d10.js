// claims_def1.js — DEF1-D10 claim: H(s-1, X, s-11) for sum(X)=s, s>=11 (kappa=1).
// Empirical law extracted from def1 census s=11..30 (28,490 families) and
// machine-verified bad=0 there, plus OOS s=31..34 (37,644 families) bad=0.
// Status: CLAIM (empirical law), NOT a theorem. Envelope: s<=34 engine-verified.
'use strict';
const par = (s) => (s % 2 === 0 ? 2 : 0);

// mu2 r in {0,1,2} table by (sigma=sum(R) parity, j=#2s, min(R)); vectors indexed by r=0,1,2.
function mu2small(sigmaEven, j, minR) {
  if (sigmaEven) {
    if (j === 1) return minR === 3 ? [0,0,1] : minR === 4 ? [2,0,1] : [1,0,1];
    if (j === 2) return [0,1,2];
    return [2,1,2];
  } else {
    if (j === 1) return minR === 3 ? [0,2,1] : minR === 4 ? [0,0,1] : [1,0,1];
    return [0,1,0];
  }
}

function def1d10claim(s, X) {
  // X: array of ints >=1 (multiset), sum(X) === s, s >= 11.
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return par(s); // ones
  if (Y.length === 1) { // m1
    const m = Y[0];
    if (m === 2) return 0;
    if (m === 4) return 1;
    if (r < 5) return r % 2;
    return par(s);
  }
  const mu = Y[Y.length - 1];
  if (Y.every(y => y === 2)) { // p2
    const j = Y.length;
    if (j === 3) return 1;
    if (r >= 6) return par(s);
    return [2,1,2,0,0,0][r];
  }
  if (Y.every(y => y === 3)) { // p3
    const j = Y.length;
    if (j % 2 === 1) { if (r < 5) return [0,2,0,1,0][r]; }
    else { if (r < 6) return [0,0,2,1,0,0][r]; }
    return par(s);
  }
  if (r >= 5) { // common tail; known exceptions below
    if (mu <= 2) {
      const R0 = Y.filter(y => y !== 2);
      if (R0.length === 1 && R0[0] === 3 && Y.length - R0.length === 1) return 1; // Y=[3,2], r>=6 in domain
    }
    return par(s);
  }
  if (mu >= 5) { // mu5
    if (r === 0) {
      const n5 = Y.filter(y => y === 5).length;
      return (s % 2 === 0 && n5 >= 1) ? 2 : 0;
    }
    return r % 2;
  }
  if (mu === 4) { // mu4: Y = [R, 4^n4]
    if (r === 0) {
      const n4 = Y.filter(y => y === 4).length;
      const R = Y.filter(y => y > 4);
      if (n4 === 1) return 1;
      if (R.length === 1 && R[0] === 5) return 1;
      if (R.length === 0 && n4 === 3) return 1;
      return par(s);
    }
    if (r === 1) return par(s);
    if (r === 2) return 0;
    if (r === 3) return 1;
    return 0; // r === 4
  }
  if (mu === 3) { // mu3
    const n3 = Y.filter(y => y === 3).length;
    if (n3 === 1) { // mu3n1: Y = [R, 3]
      if (r === 0) {
        const R = Y.filter(y => y > 3);
        if (R.length && Math.min(...R) >= 5) return 1;
        const key = R.join(',');
        if (key === '4,4' || key === '5,4') return 1;
        return par(s);
      }
      if (r === 1) return 0;
      if (r === 2) return par(s);
      if (r === 3) return 1;
      return 0; // r === 4
    }
    // mu3R: Y = [R, 3^n3], n3 >= 2
    if (r === 0) {
      // For R in {[5,4],[4,4,4]} and R=[6] the value equals par(s) exactly
      // (the n3-parity conditions track the s-parity 1:1), verified s=11..34.
      const R = Y.filter(y => y > 3);
      const key = R.join(',');
      if (key === '5,4' || key === '4,4,4') return par(s);
      if (R.length === 1 && R[0] === 6) return par(s);
      if (R.length === 1 && R[0] === 5 && n3 === 2) return 1;
      return 0;
    }
    if (r === 1) {
      const R = Y.filter(y => y > 3);
      if (R.length === 1 && R[0] === 4) return 0; // hypothesis, OOS-confirmed at n3=9 (s=32)
      return par(s);
    }
    if (r === 2) return par(s);
    if (r === 3) return 1;
    return 0; // r === 4
  }
  // mu2 classes: Y = [R, 2^j]
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (r >= 3) {
    if (r === 3) return par(s);
    return 0; // r === 4
  }
  // r in {0,1,2}
  if (R.length === 1) { // mu2a
    const m = R[0];
    if (m === 3) return [0,1,1][r]; // stable
    if (m === 4) return [0,1,2][r];
    if (m === 5) return [0,2,0][r];
    return mu2small(m % 2 === 0, j, m)[r];
  }
  const key = R.join(',');
  if (R.length === 2) { // mu2ab
    if (key === '3,3') return [0,1,2][r]; // stable
    if (key === '4,3' && j >= 2) return [0,2,0][r];
    if (key === '5,4' && j === 1) return [1,0,1][r];
  }
  if (R.length === 3 && key === '3,3,3' && j >= 2) return [0,2,0][r];
  const sigma = R.reduce((a, b) => a + b, 0);
  return mu2small(sigma % 2 === 0, j, R[R.length - 1])[r];
}
module.exports = { def1d10claim, par };
