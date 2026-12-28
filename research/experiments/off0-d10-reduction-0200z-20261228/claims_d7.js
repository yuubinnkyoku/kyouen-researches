'use strict';
// ---- CLAIMS: D7-SLICE LAW + OFF0-D8 (conjecture, this work) ----
// D7: H(s+k; X; s-7), s=sum(X), k>=1, base s%2. OFF0-D8: H(s; X; s-8).
// v4.2 - unified mu=3 law (one-3: 2 at k!≡σ k<=u-3), mR tables for R3-n1/n0,
//      unified r1-R3-n1 (flip k≡σ k<=mR-2), all-3s tables extended to j=8.
// Verified envelope: D7 s=1..18 k=1..30 (census) + s=19..24 k=1..24 OOS
//      (s=24 k<=20); OFF0-D8 s=1..24 (census, 7,337 families) +
//      s=25..30 OUT-OF-SAMPLE (21,291 families, check_off0.js bad=0).
// mR>=8 rows in R3 tables and OFF0-D8 s>30 are the conjectured pattern.
const minOf = (A) => A[A.length - 1];

function d7claim(s, X, k) {
  const base = s % 2, flip = (s + 1) % 2;
  if (s <= 5) return base;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const ks = '[' + X.join(',') + ']';
  if (r === X.length) {                                  // all-ones
    if (s === 6) return k === 2 ? 1 : base;
    if (s === 7) return k === 4 ? 0 : base;
    if (s % 2 === 1) return (k === 4) ? 0 : ((k === 8) ? 2 : base);
    return (k === 2 || k === 6) ? 1 : base;
  }
  if (r === 0) {                                         // 1-free
    if (Y.length === 1) {                                // [m]
      const m = Y[0];
      if (m <= 8) return base;
      return (k % 2 === s % 2 && k <= m - 8) ? flip : base;
    }
    const mu = minOf(Y);
    if (mu >= 3) {
      if (Y.every(y => y === 3)) {                       // [3^j]
        const j = Y.length;
        if (j === 3 && s === 9) return k === 2 ? 0 : base;
        if (j === 4 && s === 12) return (k === 4 || k === 6) ? 1 : base;
        if (j === 5 && s === 15) return k === 10 ? 2 : base;
        if (j === 8 && s === 24) return k === 4 ? 1 : base;
        return base;                                     // j=6,7 clean
      }
      if (mu === 3) {
        const n3 = Y.filter(y => y === 3).length;
        if (n3 === 1) {
          // UNIFIED: 2 at k !≡ σ, k <= u-3, u = min{x ∈ Y : x > 3}.
          // (For [a,3] / [a,b,3] with p even this equals the old B-bounds
          //  because the extra point k=u-3 is always ≡ σ there.)
          if (ks === '[4,4,3]') return (k === 2 || k === 4) ? 2 : base;
          const u = Math.min(...Y.filter(y => y > 3));
          return (k % 2 !== s % 2 && k <= u - 3) ? 2 : base;
        }
        if (Y[0] === 4 && Y.length === n3 + 1) {         // [4,3^j], j>=2
          if (n3 === 2) return (k === 1 || k === 3) ? 2 : base;
          if (n3 % 2 === 0) return k === 1 ? 2 : base;
          return base;
        }
        return base;                                     // >=2 threes, p>=5: clean
      }
      if (mu === 4) {
        if (ks === '[4,4,4]') return (k === 3 || k === 5) ? 2 : base;
        return base;
      }
      return (k % 2 === s % 2 && k <= mu - 4) ? flip : base;   // mu >= 5
    }
    // mu === 2
    const n2 = Y.filter(y => y === 2).length;
    if (n2 === Y.length) {                               // [2^j]
      const j = n2;
      if (j === 4) return k === 2 ? 1 : base;
      if (j === 5) return k === 5 ? 1 : base;
      if (j === 6) return k === 8 ? 1 : base;
      if (j === 7) return k === 11 ? 2 : base;
      return base;
    }
    const R = Y.filter(y => y !== 2);
    const a = R[0];
    if (R.length === 1) {                                // [a,2^j]
      if (n2 === 1) return (k % 2 !== s % 2 && k <= a - 5) ? flip : base;
      if (n2 === 2) {
        if (a === 4) return k === 1 ? 2 : base;
        if (a <= 6) return base;
        return (k % 2 === s % 2 && k <= a - 6) ? flip : base;
      }
      if (n2 === 3) {
        if (a === 3) return (k === 1 || k === 3) ? 0 : base;
        if (a % 2 === 1 && a >= 7) return k === 1 ? flip : base;
        return base;
      }
      if (n2 === 4) {
        if (a === 3) return (k === 1) ? 0 : (k === 6 ? 2 : base);
        if (a % 2 === 1 && a >= 7) return k === 1 ? flip : base;
        return base;
      }
      if (a === 3) return k === 1 ? 0 : base;            // n2 >= 5
      if (a % 2 === 1 && a >= 7) return k === 1 ? flip : base;
      return base;
    }
    if (R.length === 2) {                                // [a,b,2^j]
      const b = R[1];
      if (n2 === 1) {
        if (ks === '[3,3,2]') return k === 1 ? 1 : base;
        if (ks === '[4,3,2]') return k === 2 ? 2 : base;
        if (ks === '[4,4,2]') return (k === 1 || k === 3) ? 2 : base;
        const T = b - 3;
        if (k % 2 !== s % 2 && k <= T) return k === T ? 2 : flip;
        return base;
      }
      if (n2 === 2) {
        if (ks === '[3,3,2,2]') return (k === 2 || k === 4) ? 1 : base;
        const B = Math.min(a + b - 8, b - 2 + (a % 2));
        return (k % 2 === s % 2 && k <= B) ? flip : base;
      }
      // n2 >= 3
      if (ks === '[3,3,2,2,2]') return k === 7 ? 2 : base;
      if (s % 2 === 1 && a + b >= 9) return k === 1 ? flip : base;
      return base;
    }
    // |R| >= 3, 1-free
    const mR = minOf(R);
    if (R.every(y => y === 3)) {                         // [3^j,2^n2]
      const j = R.length;
      if (n2 === 1) {
        if (j === 3 && s === 11) return (k === 3 || k === 5) ? 0 : base;
        if (j === 4 && s === 14) return k === 9 ? 2 : base;
        if (j === 7 && s === 23) return k === 3 ? flip : base;
        return base;                                     // j=5,6 clean
      }
      if (n2 === 2) {
        if (j === 3 && s === 13) return k === 8 ? 2 : base;
        if (j === 4) return base;
        if (j >= 5) return (k % 2 === s % 2 && k <= j - 4) ? flip : base;
        return base;
      }
      // n2 >= 3
      if (j >= 5) return (k % 2 === s % 2 && k <= 1) ? flip : base;
      return base;
    }
    if (n2 === 1) {                                      // R3-n1 (non-all-3s)
      if (mR === 3) return base;
      if (mR === 4) return (s % 2 === 0 && k === 1) ? 2 : base;
      // mR >= 5: k0 = min{k !≡ σ}; positions j = 0..J at k0+2j;
      // value 2 at the last position iff mR ≡ s parity class, else flip.
      const k0 = (s % 2 === 0) ? 1 : 2;
      const J = (s % 2 === 0) ? Math.floor((mR - 4) / 2) : Math.floor((mR - 5) / 2);
      if (k % 2 !== s % 2) {
        const j = (k - k0) / 2;
        if (j >= 0 && j <= J) {
          // observed: s even: 2 at last pos iff mR even; s odd: 2 iff mR odd
          const twoAtLast = (s % 2 === 0) ? (mR % 2 === 0) : (mR % 2 === 1);
          return (j === J && twoAtLast) ? 2 : flip;
        }
      }
      return base;
    }
    if (n2 === 2) {                                      // R3-n2 (non-all-3s)
      const sumR = R.reduce((x, y) => x + y, 0);
      if (sumR >= 11) return (k % 2 === s % 2 && k <= mR - 1) ? flip : base;
      return base;
    }
    // n2 >= 3 (non-all-3s)
    return (k % 2 === s % 2 && k <= 1) ? flip : base;
  }
  if (r === 1) {
    if (Y.length === 1) {                                // [m,1]
      const m = Y[0];
      if (m <= 6) return base;
      return (k % 2 !== s % 2 && k <= m - 6) ? flip : base;
    }
    const n2 = Y.filter(y => y === 2).length;
    const R = Y.filter(y => y !== 2);
    if (R.length === 0) {                                // [2^j,1]
      if (n2 === 3 && s === 7) return k === 1 ? 0 : base;
      if (n2 === 4 && s === 9) return k === 4 ? 0 : base;
      if (n2 === 5 && s === 11) return k === 7 ? 0 : base;
      if (n2 === 6 && s === 13) return k === 10 ? 2 : base;
      return base;
    }
    const a = R[0];
    if (R.length === 1) {                                // [a,2^j,1]
      if (n2 === 1) return (k % 2 === s % 2 && k <= a - 5) ? flip : base;
      if (n2 === 2) {
        if (a === 3) return k === 2 ? 1 : base;
        return base;
      }
      if (n2 === 3) {
        if (a === 3) return k === 5 ? 2 : base;
        return base;
      }
      return base;
    }
    if (R.length === 2) {                                // [a,b,2^j,1]
      const b = R[1];
      if (n2 === 0) {
        if (ks === '[4,3,1]') return k === 1 ? 2 : base;
        if (ks === '[4,4,1]') return k === 2 ? 2 : base;
        const T = b - 3;
        if (k % 2 !== s % 2 && k <= T) return k === T ? 2 : flip;
        return base;
      }
      if (n2 === 1) {
        if (ks === '[3,3,2,1]') return (k === 1 || k === 3) ? 0 : base;
        return (k % 2 === s % 2 && k <= b - 2) ? flip : base;
      }
      if (n2 === 2) {
        if (ks === '[3,3,2,2,1]') return k === 6 ? 2 : base;
        return base;
      }
      return base;
    }
    // r1 |R|>=3
    const mR = minOf(R);
    if (n2 === 0) {
      if (R.every(y => y === 3)) {                       // [3^j,1]
        const j = R.length;
        if (j === 3 && s === 10) return (k === 2 || k === 4) ? 1 : base;
        if (j === 4 && s === 13) return k === 8 ? 2 : base;
        if (j === 5 && s === 16) return k === 2 ? 1 : base;
        if (j === 7 && s === 22) return k === 2 ? flip : base;
        return base;                                     // j=6 clean
      }
      // R3-n0 mR table (mR>=8 rows conjectured, untested s>=25)
      if (mR === 3) return base;
      if (mR === 4) return (s % 2 === 0 && k === 1) ? 2 : base;
      const k0 = (s % 2 === 0) ? 1 : 2;
      const J = (s % 2 === 0) ? Math.floor((mR - 4) / 2) : Math.floor((mR - 5) / 2);
      if (k % 2 !== s % 2) {
        const j = (k - k0) / 2;
        if (j >= 0 && j <= J) {
          const twoAtLast = (s % 2 === 0) ? (mR % 2 === 0) : (mR % 2 === 1);
          return (j === J && twoAtLast) ? 2 : flip;
        }
      }
      return base;
    }
    if (n2 === 1) {                                      // R3-n1: flip k≡σ k<=mR-2
      const j = R.length;
      if (R.every(y => y === 3) && j === 3 && s === 12) return k === 7 ? 2 : base;
      return (k % 2 === s % 2 && k <= mR - 2) ? flip : base;
    }
    return base;                                          // n2 >= 2 clean
  }
  if (r === 2) {
    if (Y.length === 1) {                                // [m,1,1]
      const m = Y[0];
      if (m <= 4) return base;
      return (k % 2 === s % 2 && k <= m - 4) ? flip : base;
    }
    const n2 = Y.filter(y => y === 2).length;
    const R = Y.filter(y => y !== 2);
    if (n2 === Y.length) {                                // [2^j,1,1]
      const j = n2;
      if (j === 3) return k === 3 ? 1 : base;
      if (j === 4) return k === 6 ? 1 : base;
      if (j === 5) return k === 9 ? 2 : base;
      return base;
    }
    if (R.length === 1) {                                // [a,2^j,1,1]
      const a = R[0];
      if (n2 === 1) {
        if (a === 3) return k === 1 ? 0 : base;
        return base;
      }
      if (n2 === 2) {
        if (a === 3) return k === 4 ? 2 : base;
        return base;
      }
      return base;
    }
    if (R.length === 2) {                                // [a,b,2^j,1,1]
      const b = R[1];
      if (n2 === 0) {
        if (ks === '[3,3,1,1]') return k === 2 ? 1 : base;
        return (k % 2 === s % 2 && k <= b - 2) ? flip : base;
      }
      if (n2 === 1) {
        if (ks === '[3,3,2,1,1]') return k === 5 ? 2 : base;
        return base;
      }
      return base;
    }
    // r2 |R|>=3
    const mY = minOf(Y);
    if (n2 === 0) {
      if (ks === '[3,3,3,1,1]') return (k === 1) ? 0 : (k === 6 ? 2 : base);
      return (k % 2 === s % 2 && k <= mY - 2) ? flip : base;
    }
    return base;
  }
  // r >= 3
  if (Y.length === 1) {                                  // [m,1^r]
    const m = Y[0];
    if (m === 2) {
      if (r === 3) return base;
      if (r === 4) return k === 1 ? 1 : base;
      if (r % 2 === 1) return k === 3 ? 0 : base;
      return (k === 1) ? 1 : (k === 5 ? 2 : base);
    }
    if (m === 3) {
      if (r % 2 === 0) return k === 2 ? 2 : base;
      return base;
    }
    if (r === 3) {
      if (m <= 4) return base;
      return (k % 2 !== s % 2 && k <= m - 4) ? 2 : base;
    }
    return base;
  }
  if (Y.length === 2 && Y[0] === 2 && Y[1] === 2) {       // [2,2,1^r]
    if (r === 3) return k === 2 ? 0 : base;
    if (r === 4) return k === 4 ? 1 : base;
    if (r === 5) return (k === 2 || k === 6) ? 2 : base;
    if (r % 2 === 0) return base;
    return k === 2 ? 2 : base;
  }
  if (r === 3) {
    if (Y.length === 2) {
      const p = Y[0], q = Y[1];
      if (q === 2) {
        if (p === 3) return k === 3 ? 2 : base;
        if (p % 2 === 1) return k === 1 ? 2 : base;
        return base;
      }
      if (q === 3) {
        if (p === 3) return k === 4 ? 2 : base;
        return k === (s % 2 === 0 ? 1 : 2) ? 2 : base;
      }
      return (k % 2 !== s % 2 && k <= q - 1) ? 2 : base;
    }
    const mu = minOf(Y);
    const j2 = Y.filter(y => y === 2).length;
    if (mu === 2) {
      if (j2 === Y.length) {                             // [2^j,1^3]
        if (j2 === 3) return k === 5 ? 0 : base;
        if (j2 === 4) return k === 8 ? 2 : base;
        return base;
      }
      if (Y.length === 3 && Y[1] === 2 && Y[2] === 2) {   // [a,2,2,1^3]
        return (Y[0] % 2 === 1) ? (k === 1 ? 2 : base) : base;
      }
      if (s % 2 === 0) return k === 1 ? 2 : base;         // generic mu=2
      return base;
    }
    // mu >= 3, ylen >= 3
    if (mu === 3) return k === (s % 2 === 0 ? 1 : 2) ? 2 : base;
    return (k % 2 !== s % 2 && k <= mu - 1) ? 2 : base;
  }
  if (r === 4) {
    const mu = minOf(Y);
    if (mu === 2) {
      const j2 = Y.filter(y => y === 2).length;
      if (j2 === Y.length && j2 === 3) return k === 7 ? 2 : base;
      return base;
    }
    return base;
  }
  return base;
}

function off0d8claim(s, X) {
  // v2 - complete class laws from OFF0-D8 census s=1..24 (all 7337 families).
  // base = s%2 (naive parity law); deviations encoded per class below.
  // Verified: check_off0.js s=1..24 bad=0 + OUT-OF-SAMPLE s=25..30
  // (21,291 families) bad=0 - census-derived exception classes all extrapolate.
  const base = s % 2, flip = (s + 1) % 2;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (r === X.length) {                                  // all-ones [1^s]
    return (s % 2 === 1 && s >= 9) ? 2 : base;
  }
  if (r === 0) {
    if (Y.length === 1) {                                // [m]
      const m = Y[0];
      return (m % 2 === 1 && m >= 9) ? flip : base;
    }
    const mu = Y[Y.length - 1];
    if (Y.every(y => y === 3)) {                         // [3^j]
      const j = Y.length;
      return (j % 2 === 1 && j >= 5) ? 2 : base;
    }
    if (mu >= 3) {
      if (mu === 4) return s % 2 === 1 ? 2 : base;       // r0-mu4
      if (mu >= 5) return s % 2 === 1 ? flip : base;     // r0-mu5p
      // mu === 3 (r0-mu3)
      const n3 = Y.filter(y => y === 3).length;
      if (n3 === 1) return s % 2 === 0 ? flip : base;
      // n3 >= 2
      if (Y[0] === 4 && Y.length === n3 + 1) {           // [4,3^j]
        return (Y.length % 2 === 1) ? flip : base;       // j even: flip; j odd: base
      }
      return s % 2 === 1 ? 2 : base;
    }
    // mu === 2 (r0)
    const n2 = Y.filter(y => y === 2).length;
    if (n2 === Y.length) return base;                    // [2^j] clean
    const R = Y.filter(y => y !== 2);
    if (R.length === 1) {                                // [a,2^j]
      const a = R[0];
      if (n2 === 1) return (a % 2 === 0 && a >= 6) ? flip : base;
      if (n2 === 2) {
        if (a === 5) return 2;
        if (a === 3) return base;
        if (a === 4) return flip;
        return s % 2 === 1 ? flip : base;
      }
      if (a === 5) return 2;                             // n2 >= 3
      return s % 2 === 1 ? flip : base;
    }
    if (R.length === 2) {                                // [a,b,2^j]
      const a = R[0], b = R[1];
      if (n2 === 1) {
        if (b === 3) {
          if (a <= 4) return 1;                          // [3,3,2] flip / [4,3,2] base
          return (a % 2 === 0) ? 2 : 0;
        }
        return 1;                                        // b >= 4: v=1 always
      }
      if (a === 4 && b === 3) return 2;                  // [4,3,2^j] j>=2
      return s % 2 === 1 ? flip : base;
    }
    // R.length >= 3 (r0-R3)
    const mR = R[R.length - 1];
    if (mR === 3) {
      if (R.length === 3 && R[0] === 3 && R[1] === 3) return 2;  // [3,3,3,2^n2]
      if (n2 === 1) return s % 2 === 1 ? 2 : base;
      return s % 2 === 1 ? flip : base;
    }
    if (n2 === 1) return s % 2 === 0 ? flip : base;       // mR>=4, n2=1: s even flip
    return s % 2 === 1 ? flip : base;                     // mR>=4, n2>=2: s odd flip
  }
  if (r === 1) {
    if (Y.length === 1) {                                // [m,1]
      const m = Y[0];
      return (m % 2 === 1 && m >= 7) ? flip : base;
    }
    const R = Y.filter(y => y !== 2);
    const n2 = Y.length - R.length;
    if (R.length === 0) {                                // [2^j,1]
      if (n2 === 3) return flip;
      if (n2 >= 4) return 2;
      return base;
    }
    const mu = Y[Y.length - 1];
    if (mu >= 3) {                                       // r1-mu3p
      if (mu >= 4) return s % 2 === 0 ? flip : base;
      // mu === 3
      if (Y.length === 2 && Y[0] === 3 && Y[1] === 3) return base;  // [3,3,1] exc
      if (Y.length === 2 && Y[0] === 4 && Y[1] === 3) return flip;  // [4,3,1] exc
      return s % 2 === 1 ? 2 : base;
    }
    // mu === 2 (r1)
    if (R.length === 1) {                                // [a,2^j,1]
      const a = R[0];
      if (a % 2 === 1) return base;
      if (a === 4) return 2;
      return (n2 === 1) ? flip : 2;                      // a even >= 6
    }
    if (R.length === 2) {                                // [a,b,2^j,1]
      if ((R[0] + R[1]) % 2 === 0) return (n2 === 1) ? flip : 2;
      return base;
    }
    // R.length >= 3 (r1-R3)
    if (n2 === 1) return s % 2 === 1 ? flip : base;
    return s % 2 === 1 ? 2 : base;
  }
  if (r === 2) {
    if (Y.length === 1) {                                // [m,1,1]
      const m = Y[0];
      return (m % 2 === 1 && m >= 5) ? flip : base;
    }
    const R = Y.filter(y => y !== 2);
    const n2 = Y.length - R.length;
    if (R.length === 0) return base;                     // [2^j,1,1] clean
    const mu = Y[Y.length - 1];
    if (mu >= 3) return s % 2 === 1 ? flip : base;       // r2-mu3p
    // mu === 2 (r2)
    if (R.length === 1) {                                // [a,2^j,1,1]
      const a = R[0];
      if (a % 2 === 0) return base;
      if (n2 === 1 && a === 3) return flip;              // [3,2,1,1] exc
      return 2;
    }
    return s % 2 === 1 ? 2 : base;                       // R>=2 (r2-R3, [a,b,2^j,1,1])
  }
  // r >= 3
  if (Y.length === 1) {                                  // [m,1^r]
    const m = Y[0];
    if (m === 2) return (r % 2 === 0) ? flip : base;
    if (m === 3) return (r % 2 === 0 && r >= 6) ? 2 : base;
    if (m === 4) return s % 2 === 1 ? 2 : base;
    if (s % 2 === 1) return (m % 2 === 1 || r !== 3) ? 2 : base;
    return (m % 2 === 1 && r === 3) ? flip : base;
  }
  if (Y.length === 2 && Y[0] === 2 && Y[1] === 2) {      // [2,2,1^r]
    return (r % 2 === 1 && r >= 5) ? 2 : base;
  }
  // r3p-rest
  if (r === 3) {
    if (Y.length === 2 && Y[0] === 3 && Y[1] === 2) return 0;   // [3,2,1,1,1] exc
    if (Y.length === 3 && Y[0] === 2 && Y[1] === 2 && Y[2] === 2) return 2; // [2,2,2,1,1,1] exc
    return s % 2 === 0 ? flip : base;
  }
  return s % 2 === 1 ? 2 : base;                         // r >= 4
}

module.exports = { d7claim, off0d8claim };
