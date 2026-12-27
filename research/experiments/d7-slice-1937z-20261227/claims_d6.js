// ---- CLAIMS: D6-SLICE LAW + OFF0-D7 (conjecture, this work) ----
// D6: H(s+k; X; s-6), s=sum(X), k>=1, base s%2. OFF0-D7: H(s; X; s-7).
const minOf = (A) => A[A.length - 1];
const mR3r1 = (R) => R[R.length - 1];
const allOnes = (X) => X.every(x => x === 1);

function d6claim(s, X, k) {
  const base = s % 2, flip = (s + 1) % 2;
  if (s <= 4) return base;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const ks = '[' + X.join(',') + ']';
  if (r === X.length) {                                  // all-ones
    if (s === 5) return k === 1 ? 0 : base;
    if (s === 6) return k === 3 ? 1 : base;
    if (s % 2 === 1) return (k === 1 || k === 5) ? 0 : base;
    return (k === 3) ? 1 : ((k === 7) ? 2 : base);
  }
  if (r === 0) {                                         // 1-free
    if (Y.length === 1) {                                // [m]
      const m = Y[0];
      if (m <= 7) return base;
      return (k % 2 !== s % 2 && k <= m - 7) ? flip : base;
    }
    const mu = minOf(Y);
    if (mu >= 3) {
      if (Y.every(y => y === 3)) {                       // [3^j]
        const j = Y.length;
        if (j === 3 && s === 9) return (k === 1 || k === 3) ? 0 : base;
        if (j === 4 && s === 12) return (k === 5 || k === 7) ? 2 : base;
        if (j === 5 && s === 15) return k === 1 ? 0 : base;
        if (j === 7 && s === 21) return k === 1 ? 0 : base;   // OOS 2026-12-27
        if (j === 8 && s === 24) return k === 5 ? 2 : base;   // OOS 2026-12-27
        return base;
      }
      const B = (mu % 2 === s % 2) ? mu - 3 : mu - 4;
      if (k % 2 !== s % 2 && k <= B) {
        if (mu % 2 === s % 2 && k === B) return 2;
        return flip;
      }
      return base;
    }
    // mu === 2: Y = R + {2^n2}
    const n2 = Y.filter(y => y === 2).length;
    if (n2 === Y.length) {                               // [2^j]
      const j = n2;
      if (j <= 3) return base;
      if (k === 1) return 2;
      if (j === 4 && k === 3) return 1;
      if (j === 5 && k === 6) return 1;
      if (j === 6 && k === 9) return 2;
      return base;
    }
    const R = Y.filter(y => y !== 2);
    const a = R[0];
    if (R.length === 1) {                                // [a,2^j]
      if (n2 === 1) return (k % 2 === s % 2 && k <= a - 4) ? flip : base;
      if (n2 === 2) {
        if (a === 3) return k === 1 ? 0 : base;          // [3,2,2]@7
        if (a <= 5) return base;
        return (k % 2 !== s % 2 && k <= a - 5) ? 2 : base;
      }
      if (a === 3) return (n2 === 3 && (k === 2 || k === 4)) || (n2 >= 4 && k === 2) ? 2 : base;
      if (a <= 5) return base;
      return k === (a % 2 === 0 ? 1 : 2) ? 2 : base;
    }
    if (R.length === 2) {                                // [a,b,2^j]
      const b = R[1];
      if (n2 === 1) {
        if (b === 3) {
          if (a === 3) return k === 2 ? flip : base;     // [3,3,2]@8
          return base;
        }
        return (k % 2 === s % 2 && k <= b - 4 + (a % 2)) ? flip : base;
      }
      if (n2 === 2) {
        if (a === 3 && b === 3) return (k === 3 || k === 5) ? 2 : base;  // [3,3,2,2]@10
        const cap = Math.min(a + b - 7, b - 1 + (a % 2));
        return (k % 2 !== s % 2 && k <= cap) ? 2 : base;
      }
      if (a + b <= 7) return base;                        // [3,3],[4,3]: clean
      return k === (s % 2 === 0 ? 1 : 2) ? 2 : base;     // single point
    }
    // |R| >= 3, 1-free
    if (n2 === 0) {  // handled by mu>=3 above; unreachable
      return base;
    }
    const mR = minOf(R);
    if (n2 === 1) {
      if (R.every(y => y === 3)) {                        // [3^j,2]
        const j = R.length;
        if (j === 3 && s === 11) return (k === 4 || k === 6) ? 2 : base; // [3,3,3,2]@11
        if (j % 2 === 1 && j >= 7) return k === 4 ? 2 : base;  // [3^7,2]@23 verified; j=9 conjectural
        return base;
      }
      // unified (2026-12-27 OOS): flip at k ~ sigma, k <= mR-3 (mR>=4); mR=3 clean
      if (mR >= 4) return (k % 2 === s % 2 && k <= mR - 3) ? flip : base;
      return base;
    }
    if (n2 === 2) {                                      // C-cap rule (2 at k !~ sigma, k <= C)
      let C;
      const allEq = R.every(y => y === R[R.length - 1]);
      if (allEq && R.length >= 4) C = Math.max(R.length - 3, 2 * R[0] - 5);
      else {
        // unified (2026-12-27 OOS): C = min(sigma-13, largest k <= mR with k !~ sigma)
        const L = (mR % 2 !== s % 2) ? mR : mR - 1;
        C = Math.min(s - 13, L);
      }
      return (k % 2 !== s % 2 && k <= C) ? 2 : base;
    }
    // n2 >= 3: single point, except R=[3,3,3] clean
    if (R.length === 3 && R.every(y => y === 3)) return base;
    return k === (s % 2 === 0 ? 1 : 2) ? 2 : base;
  }
  if (r === 1) {
    if (Y.length === 1) {                                // [m,1]
      const m = Y[0];
      if (m <= 5) return base;
      return (k % 2 === s % 2 && k <= m - 5) ? flip : base;
    }
    const n2 = Y.filter(y => y === 2).length;
    const R = Y.filter(y => y !== 2);
    if (R.length === 0) {                                // [2^j,1]
      if (n2 === 3 && s === 7) return k === 2 ? flip : base;
      if (n2 === 4 && s === 9) return k === 5 ? flip : base;
      if (n2 === 5 && s === 11) return k === 8 ? 2 : base;
      return base;
    }
    const a = R[0];
    if (R.length === 1) {                                // [a,2^j,1]
      if (n2 === 1) return (k % 2 !== s % 2 && k <= a - 4) ? 2 : base;
      if (a === 3 && n2 === 2) return (k === 1 || k === 3) ? 2 : base;
      return (a % 2 === 1 && k === 1) ? 2 : base;
    }
    if (R.length === 2) {                                // [a,b,2^j,1]
      const b = R[1];
      if (n2 === 0) {                                    // muY>=3 Y=[a,b]
        if (Y.every(y => y === 3)) {
          const j = Y.length;
          if (j === 2 && s === 7) return k === 1 ? 0 : base;
          if (j === 3 && s === 10) return (k === 3 || k === 5) ? 2 : base;
          if (j === 4 && s === 15) return k === 2 ? 2 : base;
          if (j === 5 && s === 16) return k === 3 ? 2 : base;
          return base;
        }
        return (k % 2 === s % 2 && k <= minOf(Y) - 3) ? flip : base;
      }
      if (n2 === 1) {
        if (a === 3 && b === 3) return (k === 2 || k === 4) ? 2 : base;  // [3,3,2,1]@9
        return (k % 2 !== s % 2 && k <= b - 2 + (a % 2)) ? 2 : base;
      }
      return (s % 2 === 0 && k === 1) ? 2 : base;         // n2>=2
    }
    // r1 |R|>=3
    if (n2 === 0) {  // muY>=3 |Y|>=3: covered by muY>=3? no, Y all >=3 with len>=3
      if (Y.every(y => y === 3)) {
        if (Y.length === 3 && s === 10) return (k === 3 || k === 5) ? 2 : base;  // [3,3,3,1]@10
        if (Y.length === 5 && s === 16) return k === 3 ? 2 : base;               // [3^5,1]@16
        if (Y.length === 7 && s === 22) return k === 3 ? 2 : base;               // [3^7,1]@22 OOS
        return base;                                                            // j=4,6,8 clean
      }
      return (k % 2 === s % 2 && k <= minOf(Y) - 3) ? flip : base;
    }
    if (n2 === 1) {
      // unified (2026-12-27 OOS): 2 at k !~ sigma, k < mR (subsumes [3^j,2,1] j=4,5)
      return (k % 2 !== s % 2 && k < mR3r1(R)) ? 2 : base;
    }
    // r1 |R|>=3 n2>=2: 2@k1 iff sigma even
    return (s % 2 === 0 && k === 1) ? 2 : base;
  }
  if (r === 2) {
    if (Y.length === 1) {                                // [m,1,1]
      const m = Y[0];
      if (m === 4) return k === 1 ? 2 : base;
      if (m === 5) return k === 2 ? 2 : base;
      if (k % 2 !== s % 2 && k <= m - 4) return flip;
      if (k === m - 3) return 2;
      return base;
    }
    const n2 = Y.filter(y => y === 2).length;
    const R = Y.filter(y => y !== 2);
    if (n2 === Y.length) {                                // [2^j,1,1]
      const j = n2;
      if (j === 2) return k === 1 ? flip : base;
      if (j === 3) return k === 1 ? 2 : (k === 4 ? flip : base);
      if (j === 4) return (k === 1 || k === 7) ? 2 : base;
      return k === 1 ? 2 : base;
    }
    if (R.length === 1) {                                // [a,2^j,1,1]
      const a = R[0];
      if (n2 === 1) {
        if (a === 2) return k === 1 ? 1 : base;
        if (a === 3) return k === 2 ? 2 : base;
      }
      return (a % 2 === 0 && k === 1) ? 2 : base;
    }
    if (R.length === 2) {                                // [a,b,2^j,1,1]
      const b = R[1];
      if (n2 === 0) {
        const a = R[0];
        if (ks === '[2,2,1,1]') return k === 1 ? 1 : base;
        if (ks === '[3,2,1,1]') return k === 2 ? 2 : base;
        if (ks === '[3,3,1,1]') return (k === 1 || k === 3) ? 2 : base;
        if (k % 2 !== s % 2 && k <= b - 2) return flip;
        if (a % 2 === 0 && k === b - 1 && k % 2 !== s % 2) return 2;
        return base;
      }
      return (k === 1 && s % 2 === 0) ? 2 : base;
    }
    // r2 |R|>=3
    if (n2 === 0) {
      // unified (2026-12-27 OOS): dev at k !~ sigma, k <= mY-1;
      // value 2 at k = mY-1 iff mY ~ sigma (mod 2), else flip
      const mY = minOf(Y);
      if (k % 2 !== s % 2 && k <= mY - 1) {
        return (k === mY - 1 && mY % 2 === s % 2) ? 2 : flip;
      }
      return base;
    }
    return (k === 1 && s % 2 === 0) ? 2 : base;
  }
  // r >= 3
  if (Y.length === 1) {                                  // [m,1^r]
    const m = Y[0];
    if (m === 2) {
      if (r === 3) return base;
      if (r % 2 === 0) return k === 2 ? flip : base;
      return k === 4 ? 2 : base;
    }
    if (m === 3) {
      if (r === 3) return k === 1 ? 2 : base;
      return (r % 2 === 1) ? (k === 1 ? 2 : base) : base;
    }
    return base;
  }
  if (Y.length === 2 && Y[0] === 2 && Y[1] === 2) {       // [2,2,1^r]
    if (r === 3) return k === 3 ? flip : base;
    if (r === 4) return (k === 1 || k === 5) ? 2 : base;
    if (r % 2 === 0) return k === 1 ? 2 : base;
    return base;
  }
  if (ks === '[2,2,2,1,1,1]') return k === 6 ? 2 : base;
  return base;
}

function off0d7claim(s, X) {
  const base = s % 2;
  if (allOnes(X)) return s <= 3 ? base : 0;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const ks = '[' + X.join(',') + ']';
  if (r === 0) {
    if (Y.length === 1) return (s % 2 === 0 && s >= 8) ? 1 : base;
    const mu = minOf(Y);
    if (mu >= 3) {
      if (s % 2 === 0) return mu >= 4 ? 1 : 0;
      if (mu === 3) {
        if (Y.every(y => y === 3) && Y.length % 2 === 1) return 0;
        return 2;
      }
      return 1;
    }
    const n2 = Y.filter(y => y === 2).length;
    if (n2 === Y.length) return s >= 8 ? 1 : base;
    const R = Y.filter(y => y !== 2);
    if (s % 2 === 0) {
      if (n2 === 1) return 0;
      const sumR = R.reduce((x, y) => x + y, 0);
      return (sumR >= 8 || (R.length === 1 && R[0] === 6)) ? 1 : 0;
    }
    if (n2 === 1) {
      if (s <= 5) return base;
      return minOf(R) === 3 ? 2 : 0;
    }
    if (n2 === 2 && R.length === 1 && R[0] === 3) return 0;   // [3,2,2]@7
    return base;
  }
  if (r === 1) {
    if (Y.length === 1) { const m = Y[0]; return (m % 2 === 0 && m >= 6) ? 0 : base; }
    const muY = minOf(Y);
    if (muY === 2) {
      if (ks === '[4,2,1]' && s === 7) return 2;
      if (ks === '[3,2,1]' && s === 6) return 0;
      return s % 2 === 0 ? 1 : base;
    }
    if (s % 2 === 0) return 0;
    if (ks === '[3,3,1]' && s === 7) return 0;
    return muY === 3 ? 2 : 0;
  }
  if (r === 2) {
    if (Y.length === 1) { const m = Y[0]; return (m % 2 === 0 && m >= 4) ? 1 : base; }
    return s % 2 === 0 ? 1 : base;
  }
  if (Y.length === 1) {
    const m = Y[0];
    if (r % 2 === 1) {
      if (m === 2) return r >= 5 ? 2 : base;
      if (m === 3) return 1;
      if (m % 2 === 0 && m >= 4) return 2;
      return base;
    }
    return (m % 2 === 1 && m >= 5) ? 2 : base;
  }
  if (Y.length === 2 && Y[0] === 2 && Y[1] === 2) return r % 2 === 0 ? 1 : base;  // [2,2,1^r]
  return s % 2 === 1 ? 2 : base;
}
module.exports = { d6claim, off0d7claim };
