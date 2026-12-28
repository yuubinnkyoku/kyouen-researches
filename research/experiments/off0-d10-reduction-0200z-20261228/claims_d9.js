'use strict';
// ---- CLAIMS: OFF0-D9 (conjecture, this work) ----
// OFF0-D9: H(s; X; s-9), s=sum(X), base s%2. Complete class laws from
// OFF0-D9 census s=1..24 (all 7,337 families), derived per (r, Yclass).
// Classification: r = #1s; Y = X minus 1s; mu = min(Y);
//   [m] / [2^j] / [3^j] / mu5+ / mu4 / mu3n1 (one 3) / mu3R (>=2 threes)
//   / mu2a [a,2^j] / mu2ab [a,b,2^j] / mu2R3 [R,2^j].
// Verified: check_off0d9.js census s=1..24 bad=0 + OOS s=25..30 bad=0.
// s>30 rows are the conjectured pattern.
function off0d9claim(s, X) {
  const base = s % 2;
  const r = X.filter(x => x === 1).length;
  if (r === X.length) return s >= 5 ? 1 : base;      // all-ones [1^s]
  const Y = X.filter(x => x !== 1);
  if (Y.length === 1) {                              // [m,1^r]
    const m = Y[0];
    if (r === 0) return m >= 10 ? 1 : base;
    if (r === 1) return m >= 8 ? 0 : base;
    if (r === 2) return m >= 6 ? 1 : base;
    if (r === 3) return m === 2 ? 1 : (m === 4 ? 2 : 0);
    if (r === 4) return m >= 5 ? 1 : 0;
    if (r === 5) return m === 3 ? 0 : 1;
    if (r === 6) return m >= 4 ? 1 : 0;
    return m === 3 ? 0 : 1;                          // r >= 7
  }
  const mu = Y[Y.length - 1];
  const n2 = Y.filter(y => y === 2).length;
  const n3 = Y.filter(y => y === 3).length;
  if (Y.every(y => y === 2)) {                       // [2^j,1^r]
    const j = n2;
    if (r === 0) return j >= 4 ? 1 : base;
    if (r === 1) return j >= 4 ? 2 : base;
    if (r === 2) return base;
    if (r === 3) return j >= 3 ? 2 : 0;
    return j >= 3 ? 1 : 0;                           // r >= 4
  }
  if (Y.every(y => y === 3)) {                       // [3^j,1^r]
    const j = n3;
    if (r === 0) return j <= 2 ? base : (j === 3 ? 0 : 1);
    if (r === 3) return j === 2 ? 2 : 0;
    return 1;                                        // r=1,2,>=4
  }
  if (mu >= 5) {                                     // mu5+
    if (r === 1) return 0;
    if (r === 3) return 0;
    return 1;                                        // r=0,2,>=4
  }
  if (mu === 4) {                                    // mu4 (no 2s/3s)
    if (r === 0) return s % 2 === 1 ? 2 : 0;
    if (r === 1) return (Y.length === 2 && Y[0] === 4 && Y[1] === 4) ? 0 : (s % 2 === 1 ? 2 : 0);
    if (r === 3) return 0;
    return 1;                                        // r=2,>=4
  }
  if (mu === 3) {
    const R4 = Y.filter(y => y >= 4);
    if (n3 === 1) {                                  // mu3n1: [u,3,1^r]
      if (r === 0) {
        if (Y.length === 2 && Y[0] === 4) return 1;  // [4,3]
        return (s % 2 === 1 && Y.some(y => y === 4) && s >= 13) ? 2 : 0;
      }
      if (r === 1) return s === 8 ? 0 : (s === 9 ? 2 : 1);
      if (r === 3) return 0;
      return 1;                                       // r=2,>=4
    }
    // mu3R: [R,3^j,1^r], j>=2, R nonempty, no 2s
    if (r === 0) {
      const j = n3;
      const is53 = Y.length === j + 1 && Y[0] === 5;        // [5,3^j]
      const is443 = Y.length === j + 2 && Y[0] === 4 && Y[1] === 4; // [4,4,3^j]
      if (is53 || is443) return s % 2 === 1 ? 2 : 0;
      if (Y.length === 3 && Y[0] === 4) return 0;   // [4,3,3]
      return 1;
    }
    if (r === 3) return 0;
    return 1;                                        // r=1,2,>=4
  }
  // mu === 2: [R, 2^j, 1^r], R = parts >= 3, j >= 1
  const R = Y.filter(y => y !== 2);
  if (R.length === 1) {                              // [a,2^j,1^r]
    const a = R[0];
    if (r === 0) {
      if (n2 === 1) return (a === 3 || a === 5) ? 1 : 0;
      if (n2 === 2) return a === 4 ? 0 : (a === 5 ? 2 : 1);
      return 1;                                      // n2 >= 3
    }
    if (r === 1) {
      if (n2 === 1) return a === 3 ? 0 : 1;
      if (a === 3) return n2 === 2 ? 1 : 0;
      if (a === 4) return 1;
      return s % 2 === 1 ? 2 : 0;                   // a >= 5: a even -> s odd
    }
    if (r === 2) {
      if (n2 === 1 && a <= 4) return 1;
      return s % 2 === 1 ? 2 : 0;
    }
    if (r === 3) return s % 2 === 1 ? 2 : 0;
    return 1;                                        // r >= 4
  }
  if (R.length === 2) {                              // [a,b,2^j,1^r]
    const a = R[0], b = R[1];
    if (r === 0) {
      if (n2 === 1) {
        if (b === 3) return a >= 6 ? 1 : 0;
        if (b === 4) return a % 2 === 1 ? 2 : 0;
        return 0;                                    // b >= 5
      }
      return 1;                                      // n2 >= 2
    }
    if (r === 1) {
      if (n2 === 1) return 1;
      if (a === 3 && b === 3) return 1;
      return s % 2 === 1 ? 2 : 0;
    }
    if (r === 2 || r === 3) return s % 2 === 1 ? 2 : 0;
    return 1;                                        // r >= 4
  }
  // |R| >= 3
  if (r === 0) {
    if (n2 === 1) {
      if (R.some(y => y === 3)) return 1;
      return (s % 2 === 1 && R.some(y => y === 4)) ? 2 : 0;
    }
    return 1;                                        // n2 >= 2
  }
  if (r === 1) return n2 === 1 ? 1 : (s % 2 === 1 ? 2 : 0);
  if (r === 2 || r === 3) return s % 2 === 1 ? 2 : 0;
  return 1;                                          // r >= 4
}
module.exports = { off0d9claim };
