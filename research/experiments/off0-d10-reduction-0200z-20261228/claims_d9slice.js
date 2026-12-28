'use strict';
// ---- CLAIMS: D9-SLICE LAW (conjecture, this work) ----
// D9-SLICE: H(s+k; X; s-9), s=sum(X), k>=1, base=s%2, flip=1-base, sigma=s%2.
// Window notation: flip at k≡σ / k≢σ (mod 2), k<=T means every such k deviates.
// Structure: parametric class rules below + EXC exception table (census-fit
// residuals, OOS-confirmed rows) in d9slice_exc.js. d9claim(s,X,0)=off0d9claim.
// Verified envelope: see check_d9slice.js / oos_d9slice.js headers.
let EXC = {};
try { EXC = require('./d9slice_exc.js'); } catch (e) { /* table absent -> parametric only */ }

function d9claim(s, X, k) {
  if (k <= 0) return require('./claims_d9.js').off0d9claim(s, X);
  const base = s % 2, flip = 1 - base, sig = base;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const key = '[' + X.join(',') + ']';
  const v = d9par(s, X, k, base, flip, sig, r, Y);
  if (EXC[key] && Object.prototype.hasOwnProperty.call(EXC[key], k)) return EXC[key][k];
  return v;
}

function d9par(s, X, k, base, flip, sig, r, Y) {
  // ---------- all-ones [1^s] ----------
  if (Y.length === 0) {
    if (sig === 1) {
      if (s >= 7 && (k === 2 || k === 6)) return flip;
      if (s >= 11 && k === 10) return 2;
    } else {
      if (s >= 8 && (k === 4 || k === 8)) return flip;
    }
    return base;
  }

  // ---------- r = 0 (1-free) ----------
  if (r === 0) {
    if (Y.length === 1) {                                // [m]
      const m = Y[0];
      if (m >= 11 && k % 2 === sig && k <= m - 10) return flip;
      return base;
    }
    const mu = Y[Y.length - 1];
    const n2 = Y.filter(y => y === 2).length;
    const n3 = Y.filter(y => y === 3).length;
    if (n2 === Y.length) {                               // [2^j]
      const j = n2;
      if (j >= 5 && j <= 8 && k === 3 * j - 12) return 1;
      if (j === 9 && k === 15) return 2;
      return base;
    }
    if (n3 === Y.length) {                               // [3^j]
      const j = n3;
      if (j === 4 && k % 2 !== sig && k <= 3) return flip;
      if ((j === 5 || j === 6) && (k === 1 || k === 3 * j - 7)) return flip;
      if (j === 7 && k === 1) return flip;
      if (j === 7 && k === 16) return 2;
      if (j === 8 && k === 2) return flip;
      return base;
    }
    if (mu >= 5) {                                      // mu5+ (pairs parametric)
      if (Y.length === 2) {
        const a = Y[0], b = Y[1];
        const T = b - 5 - (a % 2 === 0 ? 1 : 0);
        if (k % 2 === sig && k <= T) return flip;
      } else if (Y.length === 3 && mu >= 6 && Y[0] >= 7) {
        if (k % 2 === sig && k <= 2) return flip;        // 3-part min>=6 max>=7
      }
      return base;
    }
    if (mu === 4) {
      if (Y.length === 2 && Y[1] === 4) {                // [m,4]
        const m = Y[0];
        if (m >= 6 && k % 2 !== sig && k <= m - 5) return 2;
      }
      return base;                                       // rest -> EXC
    }
    if (mu === 3) {
      if (n3 === 1 && Y.length === 2) {                  // [m,3]
        const m = Y[0];
        if (m >= 7 && k % 2 !== sig && k <= m - 6) return flip;
        return base;
      }
      if (n3 >= 2 && Y.length === 3 && Y[1] === 3 && Y[2] === 3) { // [m,3,3]
        const m = Y[0];
        if (m >= 7 && k % 2 === sig && k <= m - 6) return flip;
      }
      return base;                                       // rest -> EXC
    }
    // mu === 2
    const R = Y.filter(y => y !== 2);
    if (R.length === 1) {                                // mu2a [a,2^j]
      const a = R[0], j = n2;
      if (j === 1 && a >= 8 && k % 2 !== sig && k <= a - 7) return flip;
      if (j === 2 && a >= 7 && k % 2 === sig && k <= a - 6) return flip;
      if (j >= 3 && j <= 7 && a === 3 && k === 3 * j - 8) return j >= 6 ? 2 : 0;
      if (a === 4 && j === 3 && k === 2) return flip;
      if (a === 4 && j === 4 && k === 5) return 2;
      return base;
    }
    if (R.length === 2) {                                // mu2ab [a,b,2^j]
      const a = R[0], b = R[1], j = n2;
      if (j === 1) {
        if (b === 3 && a >= 8 && k % 2 === sig && k <= a - 7) return flip;
        if (b === 5 && a % 2 === 1 && k === 1) return 2;
        if (b === 6) {
          if (a % 2 === 0) { if (k === 1) return flip; }
          else { if (k === 2) return 2; }
        }
        if (b === 7) {
          if (a % 2 === 1 && a <= 9) { if (k === 1) return flip; if (k === 2) return 2; }
          else if (a % 2 === 0) { if (k === 2) return flip; }
        } else if (b >= 8) {
          if (a % 2 === 0) { if (k % 2 !== sig && k <= b - 5) return flip; }
          else { if (k % 2 !== sig && k <= b - 6) return flip; if (k === b - 4) return 2; }
        }
      }
      if (n2 === 2) {                                   // [a,b,2,2]
        if (k % 2 === sig && k <= (a % 2 === 0 ? b - 2 : b - 3)) return flip;
      }
      return base;                                       // rest -> EXC
    }
    if (R.length === 3 && R[2] === 3 && n2 === 1) {     // [a,b,3,2]
      const a = R[0], b = R[1];
      if (k % 2 === sig && k <= b - 3 + (a % 2)) return flip;
    }
    return base;                                         // mu2R3 rest -> EXC
  }

  // ---------- r = 1 ----------
  if (r === 1) {
    if (Y.length === 1) {                                // [m,1]
      const m = Y[0];
      if (m >= 9 && k % 2 !== sig && k <= m - 7) return flip;
      return base;
    }
    const mu = Y[Y.length - 1];
    const n2 = Y.filter(y => y === 2).length;
    const n3 = Y.filter(y => y === 3).length;
    if (n2 === Y.length) {                               // [2^j,1]
      const j = n2;
      if (j >= 4 && j <= 7 && k === 3 * j - 10) return flip;
      if (j === 8 && k === 14) return 2;
      return base;
    }
    if (n3 === Y.length) {                               // [3^j,1]
      if (n3 === 6 && k === 14) return 2;
      return base;
    }
    if (mu === 2) {
      const R = Y.filter(y => y !== 2);
      if (R.length === 1) {                              // mu2a [a,2^j,1]
        const a = R[0], j = n2;
        if (j === 1 && a >= 6 && k % 2 === sig && k <= a - 5) return flip;
        if (j === 2 && a >= 7 && k % 2 !== sig && k <= a - 6) return 2;
        if (j >= 3 && a % 2 === 1 && a !== 5 && s % 2 === 0 && k === 1) return 2;
        return base;
      }
      if (R.length === 2) {                             // mu2ab [a,b,2^j,1]
        const a = R[0], b = R[1], j = n2;
        if (j === 1 && b >= 4 && k % 2 === sig && k <= (a % 2 === 0 ? b - 3 : b - 4)) return flip;
        if (j === 2 && k % 2 !== sig && k <= (a % 2 === 0 ? b - 2 : b - 1)) return 2;
      }
      return base;                                       // mu2R3 etc -> EXC
    }
    if (mu === 3) {
      if (n3 === 1 && Y.length === 2) {                  // [m,3,1]
        const m = Y[0];
        if (m >= 7 && k % 2 === sig && k <= m - 6) return flip;
      }
      return base;                                       // rest -> EXC
    }
    if (mu >= 5) {                                       // mu5+ (b-pattern)
      if (Y.length === 2) {
        const a = Y[0], b = Y[1];
        if (b === 5) {
          if (a === 5) { if (k === 2) return 2; }
          else if (a % 2 === 0) { if (k === 1) return 2; }
        } else if (b === 6) {
          if (a % 2 === 0) { if (k === 2) return 2; }
          else { if (k === 1) return flip; }
        } else if (b === 7) {
          if (a % 2 === 0) { if (k === 1) return flip; if (k === 2) return 2; }
          else { if (k === 2) return flip; }
        } else if (b >= 8) {
          if (k % 2 === (a + b) % 2 && k <= b - 5) return flip;
          if (a % 2 === 0 && k === b - 4) return 2;
        }
      } else if (Y.length === 3) {                        // 3-part
        if (s % 2 === 0) { if (k === 1) return flip; if (mu >= 7 && k === 3) return 2; }
        else { if (k === 2) return 2; }
      }
      return base;
    }
    return base;                                         // mu4 etc -> EXC
  }

  // ---------- r = 2 ----------
  if (r === 2) {
    if (Y.length === 1) {                                // [m,1,1]
      const m = Y[0];
      if (m >= 7 && k % 2 === sig && k <= m - 6) return flip;
      return base;
    }
    const mu = Y[Y.length - 1];
    const n2 = Y.filter(y => y === 2).length;
    if (n2 === Y.length) {                               // [2^j,1,1]
      const j = n2;
      if (j >= 3 && j <= 6 && k === 3 * j - 8) return flip;
      if (j === 7 && k === 13) return 2;
      return base;
    }
    if (mu === 2) {
      const R = Y.filter(y => y !== 2);
      if (R.length === 1) {                              // mu2a [a,2^j,1,1]
        const a = R[0], j = n2;
        if (j === 1 && a >= 6 && k % 2 !== sig && k <= a - 5) return 2;
        if (a === 3 && j === 2 && k === 2) return flip;
        if (a === 3 && j === 3 && k === 5) return flip;
        if (a === 3 && j === 4 && k === 8) return 2;
        if (a === 4 && j === 2 && k === 3) return 2;
        return base;
      }
      if (R.length === 2 && n2 === 1) {                  // mu2ab [a,b,2,1,1]
        const a = R[0], b = R[1];
        const T = b - 3 + (a % 2);
        if (T >= 1 && k % 2 !== sig && k <= T) return 2;
        return base;
      }
      return base;                                       // rest -> EXC
    }
    if (mu === 4) {                                      // mu4: Ysum odd -> k=1 flip
      const ysum = Y.reduce((p, c) => p + c, 0);
      if (ysum % 2 === 1 && k === 1) return flip;
      return base;
    }
    if (mu >= 5) {
      if (Y.length === 2) {
        const a = Y[0], b = Y[1];
        const T = b - 4 + (a % 2);
        if (k % 2 === sig && k <= T) return flip;
      } else if (k % 2 === sig && k <= 2) return flip;   // 3+ parts
      return base;
    }
    return base;                                         // [3^j], mu3 -> EXC
  }

  // ---------- r = 3 ----------
  if (r === 3) {
    if (Y.length === 1) {                                // [m,1,1,1]
      const m = Y[0];
      if (m >= 7 && k % 2 !== sig && k <= m - 6) return flip;
      if (m >= 5 && m !== 7 && k === m - 4) return 2;
      if (m === 7 && k === 2) return 2;
      return base;
    }
    const mu = Y[Y.length - 1];
    const n3 = Y.filter(y => y === 3).length;
    if (mu === 3) {
      if (n3 === Y.length) return base;                  // [3^j,1^3] -> EXC
      if (s % 2 === 0 && k === 1) return 2;              // mu3n1/mu3R, s even
      return base;
    }
    if (mu === 4) {
      const ysum = Y.reduce((p, c) => p + c, 0);
      if (ysum % 2 === 1) { if (k === 1) return flip; }
      else { if (k === 2) return 2; }
      return base;
    }
    if (mu >= 5) {
      if (Y.length === 2) {
        const a = Y[0], b = Y[1];
        if (a % 2 === 0) {
          if (b === 5) { if (k === 1) return flip; if (k === 2) return 2; }
          else if (b >= 6) {
            if (k % 2 === b % 2 && k <= b - 4) return flip;
            if (k === b - 2) return 2;
          }
        } else {
          if (b % 2 === 1) { if (k % 2 === 0 && k <= b - 3) return flip; }
          else if (b === 6) { if (k % 2 === 1 && k <= 3) return flip; }
          else if (b >= 8) { if (k % 2 === 1 && k <= b - 5) return flip; if (k === b - 3) return 2; }
        }
      }
      return base;                                       // 3+ parts -> EXC
    }
    return base;                                         // mu2 -> EXC
  }

  // ---------- r = 4 ----------
  if (r === 4) {
    if (Y.length === 1) {                                // [m,1^4]
      const m = Y[0];
      if (m >= 7 && k % 2 === sig && k <= m - 6) return flip;
      if (m === 4 && k === 1) return 2;
      return base;
    }
    const mu = Y[Y.length - 1];
    const n3 = Y.filter(y => y === 3).length;
    if (mu === 3) {
      if (n3 === Y.length) return base;                  // [3^j,1^4] -> EXC
      if (k % 2 === sig && k <= 2) return flip;          // mu3n1/mu3R
      return base;
    }
    if (mu === 4) {
      const ysum = Y.reduce((p, c) => p + c, 0);
      if (k % 2 === sig && k <= (ysum % 2 === 1 ? 3 : 2)) return flip;
      return base;
    }
    if (mu >= 5) {
      if (Y.length === 2) {
        const a = Y[0], b = Y[1];
        const T = b - 2 + (a % 2);
        if (k % 2 === sig && k <= T) return flip;
      } else if (Y.length >= 3) {                        // 3+ parts: T by s
        if (s === 17) { if (k === 1) return flip; }
        else if (s >= 19 && k % 2 === sig && k <= (s % 2 === 0 ? 4 : 3)) return flip;
      }
      return base;
    }
    if (mu === 2) {
      if (s % 2 === 1 && k === 1) return flip;           // mu2a/mu2ab/mu2R3, s odd
      return base;
    }
    return base;                                         // [2^j,1^4] -> EXC
  }

  // ---------- r >= 5 tail ----------
  if (Y.length === 1) {                                  // [m,1^r]
    const m = Y[0];
    if (m === 2) {
      if (r % 2 === 1) { if (k <= r - 2 && (k === 1 || k === 5)) return flip; }
      else {
        if (r >= 6 && k === 3) return flip;
        if (r >= 8 && k === 7) return 2;
      }
      return base;
    }
    if (m === 3) {
      if (r === 5) { if (k === 2) return 2; return base; }
      if (r % 2 === 1) { if (k === 2) return flip; }
      else { if (k === 4) return 2; }
      return base;
    }
    if (m === 4) {
      if (r % 2 === 0 && k === 1) return 2;
      return base;
    }
    if (m === 5) {
      if (r % 2 === 0 && r >= 6 && k === 2) return 2;
      return base;
    }
    return base;
  }
  const mu = Y[Y.length - 1];
  const n2 = Y.filter(y => y === 2).length;
  const n3 = Y.filter(y => y === 3).length;
  if (n2 === Y.length) {                                 // [2^j,1^r]
    const j = n2;
    if (j === 2) {
      if (r % 2 === 1) { if (r >= 7 && k === 4) return 2; }
      else { if (k === 2) return flip; }
      return base;
    }
    if (j === 3) {
      if (r % 2 === 0 && r >= 6 && k === 1) return 2;
      return base;
    }
    if (j === 4) {
      if (r % 2 === 1 && k === 2) return 2;
      return base;
    }
    return base;
  }
  if (n3 === Y.length && n3 === 2) {                     // [3,3,1^r]
    if (r % 2 === 1 && k === 2) return 2;
    return base;
  }
  if (mu === 2) {
    const R = Y.filter(y => y !== 2);
    if (R.length === 1 && n2 === 1) {                    // [a,2,1^r]
      const a = R[0];
      if (a === 3 && r % 2 === 1 && k === 1) return 2;
      if (a === 4 && r % 2 === 1 && k === 2) return 2;
      if (a === 5 && r % 2 === 0 && r <= 10 && k === 1) return 2;
      return base;
    }
    if (R.length === 1 && R[0] === 3 && n2 === 2) {       // [3,2,2,1^r]
      if (r % 2 === 0 && r >= 6 && k === 2) return 2;
      return base;
    }
    return base;
  }
  return base;                                           // everything else -> EXC
}

module.exports = { d9claim, d9par };
