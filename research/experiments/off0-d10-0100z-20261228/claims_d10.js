'use strict';
// ---- CLAIMS: OFF0-D10 (conjecture, this work) — v5 ----
// OFF0-D10: H(s; X; s-10), s=sum(X). Class laws from census s=1..24.
// Classes: ones / [m,1^r] / [2^j,1^r] / [3^j,1^r] / mu5+ / mu4 / mu3n1 / mu3R
//          / mu2a [a,2^j,1^r] / mu2ab [a,b,2^j,1^r] / mu2R3 [R,2^j,1^r].
// v4: mu2ab r3 -> 2sp; mu3n1 r2 -> 2sp (+EXC [4,3,1,1]); mu3R r2 -> 2sp;
//     mu3R r1 [4,3^j,1] condition fixed (R-part === [4]);
//     mu2a r1 j=2: a>=6 -> 1; j>=3: a===5 -> 0 else 1;
//     mu2ab r0 j=1 spine: b=3: a<=7 -> 1 else 0; b=4: a<=5 -> 1 else 2sp; b>=5 -> 1;
//     mu2R3 r1 j>=2: R=[3,3,3] -> 0 else 1; EXC table for census outliers.
// v5: mu3R r0 spines [6,3^j] / [5,4,3^j] / [4,4,4,3^j] unified as
//     s === 3 (mod 6) -> 2 (=2sp), else 0 — confirmed on census AND OOS s=25..30.
//     [3,3,3,2^j,1] (mu2R3 r1, j>=2) -> 0 held on OOS j=8..10.
// EXC rows are exact (s, X) families from census s=1..24; their behavior
// outside the census range is NOT claimed (OOS test separates this).
const EXC = new Map([
  ['9|3,2,2,2', 0],        // mu2a r0 j3
  ['9|3,2,1,1,1,1', 1],    // mu2a r4
  ['9|5,3,1', 2],          // mu3n1 r1
  ['9|4,3,1,1', 0],        // mu3n1 r2
  ['10|4,3,3', 1],         // mu3R r0 (j=2 only)
  ['11|5,3,3', 1],         // mu3R r0 (j=2 only)
]);
function off0d10par(s, X) {
  const key = s + '|' + X.join(',');
  if (EXC.has(key)) return EXC.get(key);
  const sp = s % 2;
  const r = X.filter(x => x === 1).length;
  if (r === X.length) {                       // all-ones [1^s]
    return sp === 0 ? 0 : (s <= 9 ? 1 : 2);
  }
  const Y = X.filter(x => x !== 1);
  const mu = Y[Y.length - 1];
  const n2 = Y.filter(y => y === 2).length;
  const n3 = Y.filter(y => y === 3).length;
  if (Y.length === 1) {                       // [m,1^r]
    const m = Y[0];
    if (m === 2) return (r === 1 || r === 3) ? 1 : 0;
    if (m === 3) return r % 2 === 1 ? 0 : (r <= 6 ? 1 : 2);
    if (m === 4) return (r === 0 || r === 2) ? 0 : 1;
    if (m === 5) return r === 0 ? 1 : (r === 1 ? 0 : (r <= 3 ? 1 : 2 * sp));
    if (m === 6) return r === 0 ? 0 : ((r === 1 || r === 3) ? 1 : 2 * sp);
    if (m === 7) return (r === 0 || r === 3) ? 1 : (r <= 5 ? 0 : 2 * sp);
    if (r === 0) return m === 9 ? 1 : 0;
    if (r === 1 || r === 3) return 1;
    if (r === 2 || r === 4) return 0;
    return 2 * sp;
  }
  if (Y.every(y => y === 2)) {                // [2^j,1^r]
    const j = n2;
    if (j === 2) return r % 2 === 0 ? 0 : (r <= 5 ? 1 : 2);
    if (j === 3) return r === 0 ? 0 : 1;
    return r === 1 ? 1 : (r % 2 === 0 ? 0 : 2);   // j >= 4
  }
  if (Y.every(y => y === 3)) {                // [3^j,1^r]
    const j = n3;
    if (j === 2) return r % 2 === 0 ? 0 : (r <= 3 ? 1 : 2);
    if (j === 3) return r === 0 ? 1 : (r === 3 ? 1 : (r === 2 ? 2 : (r >= 6 && r % 2 === 0 ? 2 : 0)));
    if (j === 4) return r % 2 === 0 ? 0 : (r === 3 ? 1 : 2);
    if (r === 0) return 0;
    if (r === 3) return 1;
    if (r === 4) return 0;
    return 2 * sp;
  }
  if (mu >= 5) {                              // mu5+
    if (r === 0) return mu === 5 ? 2 * sp : 0;
    if (r === 1 || r === 3) return 1;
    if (r === 2 || r === 4) return 0;
    return 2 * sp;
  }
  if (mu === 4) {                             // mu4
    const n4 = Y.filter(y => y === 4).length;
    if (r === 0) {
      if (n4 === 1) return 1;
      if (n4 >= 2 && Y.length === n4 + 1 && Y[0] === 5) return 1;
      if (Y.length === 3 && n4 === 3) return 1;
      return 2 * sp;
    }
    if (r === 1) {
      if (Y.length === 2 && (Y[0] === 4 || Y[0] === 5)) return 1;
      return 2 * sp;
    }
    if (r === 3) return 1;
    if (r === 2 || r === 4) return 0;
    return 2 * sp;
  }
  if (mu === 3) {
    const n4 = Y.filter(y => y === 4).length;
    if (n3 === 1) {                           // mu3n1
      if (r === 0) {
        if (n4 === 0) return (Y.length === 2 && Y[0] === 5) ? 0 : 1;
        if (n4 === 1) {
          if (Y.length === 2) return 1;                        // [4,3]
          if (Y.length === 3 && Y[0] === 5) return 1;           // [5,4,3]
          return 2 * sp;
        }
        if (n4 === 2) return Y.length === 3 ? 1 : 2 * sp;       // [4,4,3]
        return 2 * sp;
      }
      if (r === 1) return 0;
      if (r === 3) return 1;
      if (r === 4) return 0;
      return 2 * sp;                            // r===2 (EXC [4,3,1,1]) and r>=5
    }
    // mu3R (n3 >= 2)
    if (r === 0) {
      // spines [6,3^j] / [5,4,3^j] / [4,4,4,3^j]: 2sp iff s === 3 (mod 6), else 0
      const isSpine = (Y[0] === 6 && n3 === Y.length - 1) ||
                      (Y[0] === 5 && Y[1] === 4 && n3 === Y.length - 2) ||
                      (Y.length === n3 + 3 && Y[0] === 4 && Y[1] === 4 && Y[2] === 4);
      if (isSpine) return s % 6 === 3 ? 2 : 0;
      return 0;
    }
    if (r === 1) return (Y[0] === 4 && n3 === Y.length - 1) ? 0 : 2 * sp;  // [4,3^j,1] -> 0
    if (r === 3) return 1;
    if (r === 4) return 0;
    return 2 * sp;                              // r===2, r>=5
  }
  // mu === 2
  const R = Y.filter(y => y !== 2);
  const j = n2;
  if (R.length === 1) {                       // mu2a [a,2^j,1^r]
    const a = R[0];
    if (r === 0) {
      if (j === 1) return (a === 4 || a === 6) ? 0 : 1;
      if (j === 2) return a === 3 ? 1 : (a === 5 ? 2 : 0);
      return 2 * sp;                            // j >= 3 (EXC [3,2^3] -> 0)
    }
    if (r === 1) {
      if (j === 1) return a === 4 ? 1 : 0;
      if (j === 2) return a >= 6 ? 1 : 0;
      return a === 5 ? 0 : 1;                   // j >= 3
    }
    if (r === 2) {
      if (j === 1) return a === 3 ? 1 : (a <= 5 ? 2 * sp : 1);
      return a === 3 ? 1 : 2 * sp;               // j >= 2
    }
    if (r === 3) {
      if (j === 1) return (a === 3 || a === 4) ? 1 : 2 * sp;
      return 2 * sp;
    }
    if (r === 4) return 0;                       // EXC [3,2,1^4] -> 1
    if (j === 1) return a === 3 ? 1 : 2 * sp;   // r >= 5 spine [3,2,1^r]
    return 2 * sp;
  }
  if (R.length === 2) {                       // mu2ab [a,b,2^j,1^r], a>=b>=3
    const a = R[0], b = R[1];
    if (r === 0) {
      if (j === 1) {
        if (b === 3) { if (a === 4 || a === 5) return 1; if (a >= 8) return 0; return 2 * sp; }
        if (b === 4) return a <= 5 ? 1 : 2 * sp;
        return 1;                               // b >= 5
      }
      if (j === 2) return 0;
      return 2 * sp;                            // j >= 3
    }
    if (r === 1) {
      if (j === 1) return (b === 3 && a >= 4) ? 2 * sp : 0;
      return (a === 4 && b === 3) ? 0 : 1;      // j >= 2
    }
    if (r === 2) {
      if (j === 1) return 1;
      return 2 * sp;                            // j >= 2
    }
    if (r === 4) return 0;
    return 2 * sp;                              // r===3, r>=5
  }
  // mu2R3: |R| >= 3
  const minR = Math.min(...R);
  if (r === 0) {
    if (j === 1) return minR === 3 ? 0 : (minR === 4 ? 2 * sp : 1);
    if (j === 2) return 0;
    return 2 * sp;                              // j >= 3
  }
  if (r === 1) {
    if (j === 1) return minR === 3 ? 2 * sp : 0;
    if (minR === 3 && R.every(x => x === 3) && R.length === 3) return 0;  // [3,3,3,2^j,1]
    return 1;                                  // j >= 2
  }
  if (r === 2) {
    if (j === 1) return 1;
    return 2 * sp;                              // j >= 2
  }
  if (r === 3) return 2 * sp;
  if (r === 4) return 0;
  return 2 * sp;                                // r >= 5
}
module.exports = { off0d10par };
