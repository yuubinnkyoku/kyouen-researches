'use strict';
// OFF0-D10 claim: candidate complete-class law for H(s; X; s-10), kappa=1.
// X = sorted-descending partition of s. Returns predicted value.
// base = s%2, 2sp = 2*(s%2).
// Status: candidate law under verification (census s=1..24, OOS s=25..30). NOT a proven theorem.

function off0d10claim(s, X) {
  const r = X.filter(x => x === 1).length;
  const base = s % 2;
  const sp = 2 * (s % 2); // "2sp"
  if (r === X.length) {
    // ones
    if (s <= 10) return base;
    return s % 2 === 1 ? 2 : 0;
  }
  const Y = X.filter(x => x !== 1);
  const mu = Y[Y.length - 1];
  if (Y.length === 1) {
    // m1: [m, 1^r]
    const m = Y[0];
    if (r === 0) return m >= 11 ? 0 : base;
    if (r === 1) return m >= 9 ? 1 : base;
    if (r === 2) return m >= 7 ? 0 : base;
    if (r === 3) return m >= 5 ? 1 : base;
    if (r === 4) {
      if (m === 4) return 1;
      if (m === 5) return 2;
      if (m >= 6) return 0;
      return base;
    }
    // r >= 5
    if (m === 2) return 0;
    if (m === 3) return (r % 2 === 0 && r >= 8) ? 2 : base;
    if (m === 4) return 1;
    return sp; // m >= 5
  }
  const n2 = Y.filter(y => y === 2).length;
  const n3 = Y.filter(y => y === 3).length;
  if (Y.every(y => y === 2)) {
    // p2: [2^j, 1^r]
    const j = Y.length;
    if (j === 2) return r <= 6 ? base : sp;
    if (j === 3) return r === 0 ? 0 : 1;
    return r === 1 ? 1 : sp; // j >= 4
  }
  if (Y.every(y => y === 3)) {
    // p3: [3^j, 1^r]
    const j = Y.length;
    if (j % 2 === 0) {
      if (j === 2) return (r % 2 === 1 && r >= 5) ? 2 : base;
      // j even >= 4
      if (r === 1) return 2;
      if (r % 2 === 1 && r >= 5) return 2;
      return base;
    }
    // j odd
    if (j === 3) {
      if (r === 0) return base;
      if (r === 2) return 2;
      if (r === 3) return 1;
      if (r === 4) return 0;
      if (r >= 5) return r % 2 === 0 ? 2 : 0;
      return base; // r === 1
    }
    // j odd >= 5
    if (r === 0) return 0;
    if (r === 1) return base;
    if (r === 2) return 2;
    if (r === 3) return 1;
    if (r === 4) return 0;
    return r % 2 === 0 ? 2 : 0;
  }
  if (mu >= 5) {
    // mu5
    if (r === 0) return Y.includes(5) ? sp : 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    if (r === 3) return 1;
    if (r === 4) return 0;
    return sp; // r >= 5
  }
  if (mu === 4) {
    // mu4
    const n4 = Y.filter(y => y === 4).length;
    const m = Y.length - n4; // # parts >= 5
    if (r === 0) {
      if (m === 0) return Y.length === 3 ? 1 : 0; // [4^n]: 0 except [4,4,4]
      if (m === 1) {
        const a = Y[0]; // the single part >= 5
        if (a === 5) return 1;
        return n4 === 1 ? 1 : sp;
      }
      return n4 === 1 ? 1 : sp; // m >= 2
    }
    if (r === 1) {
      if (Y.length === 2) {
        const a = Y[0];
        return a <= 5 ? 1 : sp;
      }
      return sp;
    }
    if (r === 2) return 0;
    if (r === 3) return 1;
    if (r === 4) return 0;
    return sp; // r >= 5
  }
  if (mu === 3) {
    const R = Y.filter(y => y !== 3); // parts >= 4
    if (n3 === 1) {
      // mu3n1: [R, 3, 1^r]
      if (r === 0) {
        if (R.length === 1) {
          const a = R[0];
          if (a === 4) return 1;
          if (a === 5) return 0;
          return 1; // a >= 6
        }
        if (R.length === 2) {
          // R = [a, b], a >= b >= 4
          if (R[1] === 4) return R[0] <= 5 ? 1 : sp;
          return 1; // b >= 5
        }
        return R.includes(4) ? sp : 1; // |R| >= 3
      }
      if (r === 1) {
        if (R.length === 1 && R[0] === 5) return 2;
        return 0;
      }
      if (r === 2) {
        if (R.length === 1 && R[0] === 4) return 0;
        return sp;
      }
      if (r === 3) return 1;
      if (r === 4) return 0;
      return sp; // r >= 5
    }
    // mu3R: [R, 3^j], j >= 2, R nonempty (parts >= 4)
    const j = n3;
    const tight = (R.length === 1 && R[0] === 6) ||
                  (R.length === 2 && R[0] === 5 && R[1] === 4) ||
                  (R.length === 3 && R[0] === 4 && R[1] === 4 && R[2] === 4);
    if (r === 0) {
      if (j === 2 && R.length === 1 && R[0] === 4) return 1; // [4,3,3]
      if (j === 2 && R.length === 1 && R[0] === 5) return 1; // [5,3,3]
      return tight ? sp : 0;
    }
    if (r === 1) {
      if (R.length === 1 && R[0] === 4 && j % 2 === 0) return 0; // [4,3^{2t},1]
      return sp;
    }
    if (r === 2) return sp;
    if (r === 3) return 1;
    if (r === 4) return 0;
    return sp; // r >= 5
  }
  // mu === 2
  const R = Y.filter(y => y !== 2);
  if (R.length === 1) {
    // mu2a: [a, 2^j, 1^r]
    const a = R[0];
    const j = n2;
    if (r === 0) {
      if (j === 1) return a <= 7 ? base : 1;
      if (j === 2) { if (a <= 4) return base; if (a === 5) return 2; return 0; }
      if (j === 3 && a === 3) return 0;
      return sp; // j >= 3
    }
    if (r === 1) {
      if (j === 1) return a <= 5 ? base : 0;
      if (j === 2) return a <= 5 ? 0 : 1;
      return a === 5 ? 0 : 1; // j >= 3
    }
    if (r === 2) {
      if (j === 1) { if (a <= 4) return base; if (a === 5) return 2; return 1; }
      return a === 3 ? 1 : sp; // j >= 2
    }
    if (r === 3) {
      if (j === 1) { if (a === 3) return 1; if (a <= 5) return base; return sp; }
      return sp; // j >= 2
    }
    if (r === 4) {
      if (j === 1) return a <= 4 ? base : 0;
      return 0; // j >= 2
    }
    // r >= 5
    if (j === 1) {
      if (r % 2 === 1) return a === 3 ? 1 : sp;
      return a <= 4 ? base : sp;
    }
    return sp; // j >= 2
  }
  if (R.length === 2) {
    // mu2ab: [a, b, 2^j, 1^r], a >= b >= 3
    const a = R[0], b = R[1];
    const j = n2;
    if (r === 0) {
      if (j === 1) {
        if (b === 3) { if (a === 3) return 0; if (a <= 5) return 1; if (a === 6) return 2; return 0; }
        if (b === 4) { if (a <= 5) return 1; return a % 2 === 1 ? 2 : 0; }
        return 1; // b >= 5
      }
      if (j === 2) return 0;
      return sp; // j >= 3
    }
    if (r === 1) {
      if (j === 1) return (b === 3 && a % 2 === 1 && a >= 5) ? 2 : 0;
      return (a === 4 && b === 3) ? 0 : 1; // j >= 2
    }
    if (r === 2) {
      if (j === 1) return 1;
      return sp; // j >= 2
    }
    if (r === 3) return sp;
    if (r === 4) return 0;
    return sp; // r >= 5
  }
  // mu2R3: |R| >= 3, n2 = #2s
  if (r === 0) {
    if (n2 === 1) {
      const c = R[R.length - 1]; // min(R)
      if (c === 3) return 0;
      if (c === 4) return sp;
      return 1; // c >= 5
    }
    if (n2 === 2) return 0;
    return sp; // n2 >= 3
  }
  if (r === 1) {
    if (n2 === 1) {
      const c = R[R.length - 1];
      return c === 3 ? sp : 0; // c >= 4
    }
    if (R.length === 3 && R[0] === 3 && R[1] === 3 && R[2] === 3) return 0; // R=[3,3,3]
    return 1; // n2 >= 2
  }
  if (r === 2) {
    if (n2 === 1) return 1;
    return sp; // n2 >= 2
  }
  if (r === 3) return sp;
  if (r === 4) return 0;
  return sp; // r >= 5
}

module.exports = { off0d10claim };
