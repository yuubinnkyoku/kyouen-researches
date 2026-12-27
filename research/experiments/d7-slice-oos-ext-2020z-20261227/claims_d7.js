'use strict';
// ---- CLAIMS: D7-SLICE LAW (v7, OOS-extended 2026-12-27) ----
// D7: H(s+k; X; s-7), s=sum(X), k>=1, base=s%2.
// v7 = 1937z kit v4.2 with the [3^j,2^2] row CORRECTED (falsified at j>=7,
// see report.md) and tables extended by s=25..42 probes. OFF0-D8 is NOT
// covered here: see research/experiments/d7-slice-1937z-20261227 (off0d8claim).
// Notation: sigma=s, r=#1s, Y=X\1, R=Y\2 (parts>=3), n2=#2s, mY=min(Y), mR=min(R).
const minOf = (A) => A[A.length - 1];
const allEq = (A) => A.every(x => x === A[0]);
const samePar = (a, b) => (a % 2 + 2) % 2 === (b % 2 + 2) % 2;
const fam = (X) => '[' + X.join(',') + ']';

function d7claim(s, X, k) {
  const base = s % 2, flip = (s + 1) % 2;
  if (s <= 5) return base;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const n2 = Y.filter(y => y === 2).length;
  const R = Y.filter(y => y >= 3);
  const mY = Y.length ? minOf(Y) : 0;
  const mR = R.length ? minOf(R) : 0;
  const ks = fam(X);

  // ---------- all-ones ----------
  if (r === X.length) {
    if (s === 6) return k === 2 ? 1 : base;
    if (s === 7) return k === 4 ? 0 : base;
    if (s % 2 === 0) return (k === 2 || k === 6) ? 1 : base;
    return (k === 4) ? 0 : ((k === 8) ? 2 : base);
  }

  // ---------- [2^j, 1^r] unified (j>=2 incl. all-2s; j=1 = [2,1^r] in r>=3) ----------
  // main: k0 = 3j+2r-10 -> flip if 4<=j+r<=6, 2 if j+r==7, none else (k0>=1).
  // extra: j==2, r odd >=5: k=2 -> 2.
  if (R.length === 0 && n2 >= 2) {
    const j = n2;
    const k0 = 3 * j + 2 * r - 10;
    if (k0 >= 1 && k === k0) {
      if (j + r <= 6) return flip;
      if (j + r === 7) return 2;
    }
    if (j === 2 && r >= 5 && r % 2 === 1 && k === 2) return 2;
    return base;
  }

  // ---------- r = 0 (1-free) ----------
  if (r === 0) {
    if (Y.length === 1) {                                  // [m]
      const m = Y[0];
      if (m <= 8) return base;
      return (samePar(k, s) && k <= m - 8) ? flip : base;
    }
    if (n2 === 0) {                                        // parts all >=3
      if (allEq(R) && R[0] === 3) {                        // [3^j]
        const j = R.length;
        if (j === 3 && s === 9) return k === 2 ? flip : base;
        if (j === 4 && s === 12) return (k === 4 || k === 6) ? flip : base;
        if (j === 5 && s === 15) return k === 10 ? 2 : base;
        if (j % 2 === 0 && j >= 8) return k === 4 ? flip : base;  // j=8,10,12 (probe-confirmed)
        return base;                                       // j=6,7,9,11 clean; j>=13 OOS
      }
      const mu = mY;
      if (mu >= 5) {
        const B = samePar(mu, s) ? mu - 4 : mu - 5;
        return (samePar(k, s) && k <= B) ? flip : base;
      }
      if (mu === 4) {
        if (ks === '[4,4,4]' && s === 12) return (k === 3 || k === 5) ? 2 : base;
        return base;
      }
      // mu === 3
      if (R.length === 2) {                                // [m,3]
        const m = R[0];
        return (!samePar(k, s) && k <= m - 4) ? 2 : base;
      }
      // multi-part mu=3. t = #3s, b = smallest part of R above 3.
      const above = R.filter(x => x > 3);
      const b = above.length ? minOf(above) : 3;
      const t = R.length - above.length;                    // #3s
      if (t === 1) {                                       // b-rule + [4,4,3] exc
        if (ks === '[4,4,3]' && s === 11) return (!samePar(k, s) && k <= 4) ? 2 : base;
        const B = samePar(b, s) ? b - 3 : b - 4;
        return (!samePar(k, s) && k <= B) ? 2 : base;
      }
      if (t % 2 === 0 && above.length === 1 && above[0] === 4) {
        const B = t === 2 ? 3 : 1;                          // [4,3^t] t even: 2-window
        return (!samePar(k, s) && k <= B) ? 2 : base;
      }
      return base;                                         // t odd, a>=5, or multi-above: clean
    }
    // n2 >= 1 (mu = 2)
    if (R.length === 1) {                                  // [m,2^j]
      const m = R[0], j = n2;
      if (j === 1) return (!samePar(k, s) && k <= m - 5) ? flip : base;
      if (j === 2) {
        if (ks === '[4,2,2]' && s === 8) return k === 1 ? 2 : base;
        return (samePar(k, s) && k <= m - 6) ? flip : base;
      }
      if (m === 3) {
        if (j === 3) return (k === 1 || k === 3) ? flip : base;
        if (j === 4) return k === 1 ? flip : (k === 6 ? 2 : base);
        return k === 1 ? flip : base;
      }
      if (m % 2 === 1 && m >= 7) return k === 1 ? flip : base;
      return base;                                         // m=5, m even: clean
    }
    if (R.length === 2) {                                  // [a,b,2^j]
      const a = R[0], b = R[1], j = n2;
      if (j === 1) {
        if (b === 3) {
          if (ks === '[3,3,2]' && s === 8) return k === 1 ? flip : base;
          if (ks === '[4,3,2]' && s === 9) return k === 2 ? 2 : base;
          return base;
        }
        const B1 = b - 4 - (samePar(b, s) ? 1 : 0);
        let B2 = b - 4 + (samePar(b, s) ? 1 : 0);
        if (ks === '[4,4,2]' && s === 10) B2 = 3;
        if (!samePar(k, s)) {
          if (k <= B1) return flip;
          if (k <= B2) return 2;
        }
        return base;
      }
      if (j === 2) {
        if (ks === '[3,3,2,2]' && s === 10) return (k === 2 || k === 4) ? flip : base;
        const B = Math.min(b - 1 - (samePar(b, s) ? 1 : 0), a + b - 8);
        return (samePar(k, s) && k <= B) ? flip : base;
      }
      // j >= 3
      if (ks === '[3,3,2,2,2]' && s === 12) return k === 7 ? 2 : base;
      if (a === 3 && b === 3) return base;                 // [3,3,2^j] j>=4 clean
      if (s % 2 === 1 && a + b >= 8) return k === 1 ? flip : base;
      return base;
    }
    // |R| >= 3, n2 >= 1
    const j = n2;
    if (j === 1) {
      if (mR === 3) {
        if (ks === '[3,3,3,2]' && s === 11) return (k === 3 || k === 5) ? flip : base;
        if (ks === '[3,3,3,3,2]' && s === 14) return k === 9 ? 2 : base;
        if (allEq(R) && R.length >= 7 && R.length % 2 === 1) return k === 3 ? flip : base;  // [3^j,2] j odd>=7
        return base;                                       // j=5,6,8 clean; j=4 above; [a,3,3,2] clean
      }
      // UNIFIED SIGNATURE LAW (mR>=4): B = m-3-(mR~sigma?0:1); k!~sigma, k<=B:
      // flip, except 2 at k=B when mR~sigma. Verified mR=4..9 (probes mR=8,9).
      {
        const B = mR - 3 - (samePar(mR, s) ? 0 : 1);
        if (!samePar(k, s) && k <= B) return (samePar(mR, s) && k === B) ? 2 : flip;
        return base;
      }
    }
    if (j === 2) {
      if (ks === '[3,3,3,2,2]' && s === 13) return k === 8 ? 2 : base;
      if (ks === '[3,3,3,3,2,2]' && s === 16) return base;  // exception: clean
      const B = Math.min(mR - 1 - (samePar(mR, s) ? 1 : 0), s - 13);
      return (samePar(k, s) && k <= B) ? flip : base;
    }
    // j >= 3
    if (s % 2 === 1 && (R[0] >= 4 || (allEq(R) && R[0] === 3 && R.length >= 5)))
      return k === 1 ? flip : base;
    return base;
  }

  // ---------- r = 1 ----------
  if (r === 1) {
    if (Y.length === 1) {                                  // [m,1]
      const m = Y[0];
      if (m <= 6) return base;
      return (!samePar(k, s) && k <= m - 6) ? flip : base;
    }
    if (n2 === 0) {                                        // [..,1] parts>=3
      if (R.length === 2) {                                // [a,b,1]
        const b = R[1];
        if (b === 3) {
          if (ks === '[4,3,1]' && s === 8) return k === 1 ? 2 : base;
          return base;
        }
        if (ks === '[4,4,1]' && s === 9) return k === 2 ? 2 : base;
        const B1 = b - 4 - (samePar(b, s) ? 1 : 0);
        const B2 = b - 4 + (samePar(b, s) ? 1 : 0);
        if (!samePar(k, s)) {
          if (k <= B1) return flip;
          if (k <= B2) return 2;
        }
        return base;
      }
      // |R| >= 3, n2 = 0
      if (mY === 3) {
        if (allEq(R)) {                                    // [3^j,1]
          const j = R.length;
          if (j === 3 && s === 10) return (k === 2 || k === 4) ? flip : base;
          if (j === 4 && s === 13) return k === 8 ? 2 : base;
          if (j >= 5 && j % 2 === 1) return k === 2 ? flip : base;  // j odd >=5 (j=9 probe-confirmed)
          return base;                                     // j=6,8 clean; j>=10 even OOS
        }
        return base;                                       // [a,3,3,1] etc clean
      }
      // UNIFIED SIGNATURE LAW (mY>=4): same as r0 n2=1 mR>=4. Verified mY=4..9.
      {
        const B = mY - 3 - (samePar(mY, s) ? 0 : 1);
        if (!samePar(k, s) && k <= B) return (samePar(mY, s) && k === B) ? 2 : flip;
        return base;
      }
    }
    if (R.length === 1) {                                  // [m,2^j,1]
      const m = R[0], j = n2;
      if (j === 1) return (samePar(k, s) && k <= m - 5) ? flip : base;
      if (ks === '[3,2,2,1]' && s === 8) return k === 2 ? flip : base;
      if (ks === '[3,2,2,2,1]' && s === 10) return k === 5 ? 2 : base;
      return base;
    }
    if (R.length === 2) {                                  // [a,b,2^j,1]
      const b = R[1], j = n2;
      if (j === 1) {
        if (ks === '[3,3,2,1]' && s === 9) return (samePar(k, s) && k <= 3) ? flip : base;
        const B = b - 2 - (samePar(b, s) ? 0 : 1);
        return (samePar(k, s) && k <= B) ? flip : base;
      }
      if (ks === '[3,3,2,2,1]' && s === 11) return k === 6 ? 2 : base;
      return base;
    }
    // |R|>=3, n2>=1
    if (n2 >= 2) return base;                               // clean in-sample
    if (ks === '[3,3,3,2,1]' && s === 12) return k === 7 ? 2 : base;
    if (mR === 3) return (s % 2 === 1 && k === 1) ? flip : base;
    const k0 = samePar(1, s) ? 1 : 2;                      // smallest k ~ sigma
    const f = s % 2 === 1 ? s - 16 : s - 18;
    const B = Math.max(k0, Math.min(mR - 2, f));
    return (samePar(k, s) && k <= B) ? flip : base;
  }

  // ---------- r = 2 ----------
  if (r === 2) {
    if (Y.length === 1) {                                  // [m,1,1]
      const m = Y[0];
      if (m <= 4) return base;
      return (samePar(k, s) && k <= m - 4) ? flip : base;
    }
    if (n2 === 0) {
      if (R.length === 2) {                                // [a,b,1,1]
        const b = R[1];
        if (ks === '[3,3,1,1]' && s === 8) return (samePar(k, s) && k <= 2) ? flip : base;
        const B = b - 2 - (samePar(b, s) ? 0 : 1);
        return (samePar(k, s) && k <= B) ? flip : base;
      }
      // |R|>=3 n2=0
      if (ks === '[3,3,3,1,1]' && s === 11) return (k === 1) ? flip : (k === 6 ? 2 : base);
      const B = mY - 2 - (samePar(mY, s) ? 0 : 1);
      return (samePar(k, s) && k <= B) ? flip : base;
    }
    if (R.length === 1) {
      if (ks === '[3,2,1,1]' && s === 7) return k === 1 ? flip : base;
      if (ks === '[3,2,2,1,1]' && s === 9) return k === 4 ? 2 : base;
      return base;
    }
    if (R.length === 2) {
      if (ks === '[3,3,2,1,1]' && s === 10) return k === 5 ? 2 : base;
      return base;
    }
    return base;                                           // |R|>=3 n2>=1: clean
  }

  // ---------- r >= 3 ----------
  if (Y.length === 1) {                                    // [m,1^r]
    const m = Y[0];
    if (m === 2) {                                         // [2,1^r]
      if (r === 3) return base;
      if (r === 4) return k === 1 ? flip : base;
      if (r % 2 === 1) return k === 3 ? flip : base;       // r odd >=5
      return k === 1 ? flip : (k === 5 ? 2 : base);        // r even >=6
    }
    if (m === 3) {                                         // [3,1^r]
      if (r === 3) return base;
      return (r % 2 === 0 && k === 2) ? 2 : base;
    }
    if (r === 3) {                                         // [m,1,1,1]
      if (m <= 4) return base;
      return (!samePar(k, s) && k <= m - 4) ? 2 : base;
    }
    return base;                                           // r>=4, m>=4: clean
  }
  // r >= 3 with Y of size >= 2: [2^j,1^r] j>=2 handled above; r=3 classes:
  if (r === 3) {
    if (n2 === 0) {                                        // [a,b(,c...),1,1,1]
      if (ks === '[3,3,1,1,1]' && s === 9) return k === 4 ? 2 : base;
      const B = mY - 2 + (samePar(mY, s) ? 1 : 0);
      return (!samePar(k, s) && k <= B) ? 2 : base;
    }
    if (R.length === 1) {                                  // [m,2^j,1,1,1]
      const m = R[0], j = n2;
      if (m === 3) {
        if (j === 1) return k === 3 ? 2 : base;            // [3,2,1,1,1]
        return (s % 2 === 0 && k === 1) ? 2 : base;        // j>=2
      }
      if (j === 1) return (m % 2 === 1 && m >= 5 && k === 1) ? 2 : base;
      return (s % 2 === 0 && k === 1) ? 2 : base;          // j>=2
    }
    return (s % 2 === 0 && k === 1) ? 2 : base;           // n2>=1, |R|>=2
  }
  return base;                                             // r>=4 with Y>=2: clean
}

module.exports = { d7claim };
