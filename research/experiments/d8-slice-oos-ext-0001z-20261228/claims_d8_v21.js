// ---- CLAIMS: D8-SLICE LAW (conjecture, this work) ----
// D8: H(s+k; X; s-8), s=sum(X), k>=1, base=s%2, flip=(s+1)%2, sigma=s%2.
// Window notation: flip at k≡σ / k≢σ, k<=T means every such k deviates.
// Verified envelope: census s=1..18 k=1..30 + OOS s=19..23 k=1..24, s=24 k=1..20 (see check_d8.js).
const minOf = (A) => A[A.length - 1];

function d8claim(s, X, k) {
  const base = s % 2, flip = (s + 1) % 2, sig = s % 2;
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  const ks = '[' + X.join(',') + ']';

  if (r === X.length) {                                  // all-ones
    if (s === 6) return k === 1 ? 1 : base;
    if (s === 7) return k === 3 ? 0 : base;
    if (sig === 0) {
      if (s >= 8 && (k === 1 || k === 5) && k <= s - 3) return 1;
      if (s >= 10 && k === 9) return 2;
    } else {
      if (s >= 9 && (k === 3 || k === 7) && k <= s - 2) return 0;
    }
    return base;
  }

  // ---------- r = 0 (1-free) ----------
  if (r === 0) {
    if (Y.length === 1) {                                // [m]
      const m = Y[0];
      if (m <= 9) return base;
      return (k % 2 !== sig && k <= m - 9) ? flip : base;
    }
    const mu = minOf(Y);
    if (mu >= 5) {                                       // unified mu>=5
      const u = mu;
      const T = (u % 2 !== sig) ? u - 4 : u - 5;
      if (k % 2 !== sig && k <= T) {
        if (k === T && u % 2 !== sig) return 2;
        return flip;
      }
      return base;
    }
    if (mu === 4) {                                      // no 2s/3s, min=4
      if (Y.every(y => y === 4)) {
        const j = Y.length;
        if (j === 3 && s === 12) return (k === 2 || k === 4) ? 1 : base;
        if (j === 4 && s === 16) return (k === 7 || k === 9) ? 2 : base;
      }
      return base;                                        // other mu=4: clean
    }
    if (mu === 3) {
      const n3 = Y.filter(y => y === 3).length;
      const n2 = Y.filter(y => y === 2).length;
      const R = Y.filter(y => y >= 4);
      if (n3 === Y.length) {                              // [3^j]
        const j = n3;
        if (j === 3 && s === 9) return k === 1 ? 0 : base;
        if (j === 4 && s === 12) return (k === 1) ? 2 : ((k === 3 || k === 5) ? 1 : base);
        if (j === 5 && s === 15) return (k === 2) ? 2 : ((k === 9) ? 0 : base);
        if (j === 6 && s === 18) return (k === 1 || k === 3 || k === 13) ? 2 : base;
        if (j === 7 && s === 21) return k === 2 ? 2 : base;
        if (j === 8 && s === 24) return (k === 1) ? 2 : ((k === 3) ? 1 : base);
        if (j >= 9) {                                     // v2: probe j=9..15
          if (j % 2 === 1) return k === 2 ? 2 : base;
          return (k === 1) ? 2 : ((k === 3) ? flip : base);
        }
        return base;
      }
      if (n2 > 0 && R.length === 0) {                     // [3^j,2^n2]
        const j = n3;
        if (j === 1) {
          if (n2 === 3 && s === 9) return k === 2 ? 0 : base;
          if (n2 === 4 && s === 11) return k === 5 ? 0 : base;
          if (n2 === 5 && s === 13) return k === 8 ? 2 : base;
          return base;                                    // n2<=2, n2>=6 clean
        }
        if (j === 2) {
          if (n2 === 2 && s === 10) return (k % 2 !== sig && k <= 3) ? flip : base;
          if (n2 === 3 && s === 12) return (k === 1) ? 2 : ((k === 6) ? 1 : base);
          if (n2 === 4 && s === 14) return (k === 1 || k === 9) ? 2 : base;
          if (n2 >= 5) return k === 1 ? 2 : base;
          return base;                                    // n2=1 clean
        }
        if (j === 3) {
          if (n2 === 1 && s === 11) return (k % 2 !== sig && k <= 4) ? flip : base;
          if (n2 === 2 && s === 13) return (k === 2) ? 2 : ((k === 7) ? 0 : base);
          if (n2 === 3 && s === 15) return k === 10 ? 2 : base;
          return base;                                    // n2>=4 clean
        }
        if (j === 4) {
          if (n2 === 1 && s === 14) return (k === 1) ? 2 : ((k === 8) ? flip : base);
          if (n2 === 2 && s === 16) return (k === 1) ? 2 : ((k === 11) ? 2 : base);
          if (n2 >= 3) return k === 1 ? 2 : base;      // census: n2=3..6 (s=18..24)
          return base;
        }
        if (j === 5) {
          if (n2 === 1 && s === 17) return (k === 2) ? 2 : ((k === 12) ? 2 : base);
          if (n2 === 2 && s === 19) return k === 2 ? 2 : base;
          return base;
        }
        if (j === 6) {
          if (n2 === 1 && s === 20) return k === 1 ? 2 : base;
          if (n2 === 2 && s === 22) return k === 1 ? 1 : base;
          if (n2 === 3 && s === 24) return k === 1 ? 2 : base;
          return base;
        }
        if (j === 7) {
          if (n2 === 1 && s === 23) return k === 2 ? 0 : base;
        }
        return base;
      }
      if (n3 === 1) {                                     // unified one-3
        if (ks === '[4,4,4,3]') return (k === 6 || k === 8) ? 2 : base;
        if (ks === '[4,4,3]') return (k % 2 === sig && k <= 3) ? flip : base;
        const u = Math.min(...Y.filter(y => y > 3));
        const B = (u % 2 === sig) ? u - 4 : u - 5;
        return (k % 2 === sig && k <= B) ? flip : base;
      }
      // n3 >= 2 with R (>=4 parts) and possibly 2s
      const a = R[0];
      const nR = R.length;
      if (n2 === 0) {
        if (nR === 1 && a === 4) {                        // [4,3^j]
          const j = n3;
          if (j === 1) return base;
          if (j === 2 && s === 10) return k === 2 ? 1 : base;
          if (j >= 3) {
            const T = (j % 2 === 0) ? 3 : (j === 3 ? 6 : 4);   // v2: 9-j falsified at j>=7 (probe T=4)
            return (k % 2 !== sig && k <= T) ? 2 : base;
          }
          return base;
        }
        if (nR === 2 && a === 4 && R[1] === 4) {          // [4,4,3^j]
          const j = n3;
          if (j === 2) return (k % 2 !== sig && k >= 3 && k <= 7) ? 2 : base;
          if (j >= 3) return (k === (sig === 0 ? 3 : 2)) ? 2 : base;   // v2: k0' rule, probe j=3..13
          return base;
        }
        if (nR === 1 && a >= 5) {                         // [a,3^j]
          const j = n3;
          if (j === 2) return (k % 2 !== sig && k <= a - 5) ? 2 : base;
          if (a >= 10 && j >= 3) {
            const T = 2 + ((a + j) % 2 === 0 ? 1 : 0);
            return (k % 2 !== sig && k <= T) ? 2 : base;
          }
          if (a <= 9 && j >= 3) {                          // census-fit: 17 instances s=14..24
            if (sig === 1) return (a !== 6 && k === 2) ? 2 : base;
            if (a === 5) return k === 3 ? 2 : base;
            if (a === 6) return (j >= 4 && (k === 1 || k === 3)) ? 2 : base;
            if (a === 7) return k === 1 ? 2 : base;
            return (k === 1 || k === 3) ? 2 : base;
          }
          return base;
        }
        if (nR === 2 && a >= 5) {                         // [a,b,3^j], b>=4
          const b = R[1], j = n3;
          if (j === 2) {
            let T = b - 1 + (a % 2 === 1 ? 1 : 0);         // a>=10
            if (a <= 9) T = a + b - 9;                     // a=5..9 regime
            if (ks === '[5,5,3,3]') return (k === 1 || k === 5) ? 2 : base;
            if (ks === '[5,4,3,3]') return k === 4 ? 2 : base;
            return (k % 2 !== sig && k <= T) ? 2 : base;
          }
          if (j >= 3 && b >= 5) {
            if (a === 5 && b === 5) return (k === ((sig === 0) ? 1 : 2)) ? 2 : base;   // v2: [5,5,3^j] k0, probe j=3..12
            if (ks === '[10,5,3,3,3]') return (k % 2 !== sig && k <= 4) ? 2 : base;     // s=24 quirk (census)
            const T = (a >= 10) ? ((sig === 0) ? 3 : 2) : 3;                            // v2: a>=10 sigma=1 T=2, probe
            return (k % 2 !== sig && k <= T) ? 2 : base;
          }
          if (b === 4 && j >= 3) {                        // [a,4,3^j] j>=3
            if (a === 6) return (k === (sig === 0 ? 1 : 2)) ? 2 : base;   // v2: k0 only (probe j=3..8)
            if (a >= 7) return (k % 2 !== sig && k <= 3) ? 2 : base;
            if (j % 2 === 1) return (k % 2 !== sig && k <= 3) ? 2 : base;
            return base;                                  // a=5, j even: residue
          }
          return base;                                    // other b=4, j>=3: residue
        }
        if (nR >= 3) {                                    // [a,b,c,3^j]
          const j = n3;
          if (j === 2) {
            if (ks === '[4,4,4,4,3,3]') return (k === 1) ? 2 : base;   // quirk W1 (census s=22)
            if (ks === '[5,4,4,4,3,3]') return (k === 2) ? 2 : base;   // quirk W2 (census s=23)
            const c = R[nR - 1];
            const W = c - ((c % 2 === sig) ? 1 : 0);       // v2: W-law, census s=18..30 complete
            return (k % 2 !== sig && k <= W) ? 2 : base;
          }
          // j >= 3 (v2: profile split, probe-verified)
          if (R.every(x => x === 4)) {
            const f = nR;
            if (f === 3) return (sig === 0) ? ((k === 1 || k === 3) ? 2 : base) : base;
            if (f === 4) return (k === ((sig === 0) ? 1 : 2)) ? 2 : base;
            return (k % 2 !== sig && k <= 3) ? 2 : base;   // f >= 5
          }
          const n4r = R.filter(x => x === 4).length;
          const n5r = R.filter(x => x === 5).length;
          if (n5r === 1 && n4r === 2 && nR === 3) return (k === ((sig === 0) ? 1 : 2)) ? 2 : base;   // [5,4,4,3^j] k0 (nR=3 only; [6,5,4,4,3^3]@28 is T=3)
          return (k % 2 !== sig && k <= 3) ? 2 : base;    // T=3 (probe-verified)
        }
        return base;                                      // a=5..9 clean
      }
      // n3 >= 2, n2 >= 1
      if (n2 === 1) {
        if (nR === 0) {                                   // [3^j,2]
          const j = n3;
          if (j === 3 && s === 11) return (k === 1) ? 2 : ((k === 3) ? 1 : base);
          if (j === 4 && s === 14) return (k === 1) ? 2 : ((k === 7) ? 1 : base);
          if (j === 5 && s === 17) return (k === 2) ? 2 : ((k === 12) ? 2 : base);
          if (j === 6 && s === 20) return k === 1 ? 2 : base;
          if (j === 7 && s === 23) return k === 2 ? 0 : base;
          return base;
        }
        if (nR === 1 && a === 4) {                        // [4,3^j,2]
          const j = n3;
          if (j === 2 && s === 12) return (k % 2 !== sig && k <= 5) ? 2 : base;
          if (j >= 3) {
            const k0 = (sig === 0) ? 1 : 2;
            return (k === k0) ? 2 : base;
          }
          return base;
        }
        // [R,3^j,2] min(R)>=5 (or j>=3 with 4s): k0 -> 2
        const k0 = (sig === 0) ? 1 : 2;
        return (k === k0) ? 2 : base;
      }
      if (n2 === 2) {
        if (nR === 0) {                                   // [3^j,2,2]
          const j = n3;
          if (j === 2 && s === 13) return (k === 2) ? 2 : ((k === 7) ? 0 : base);
          if (j === 3 && s === 16) return (k === 1) ? 2 : ((k === 11) ? 2 : base);
          if (j === 4 && s === 19) return k === 2 ? 2 : base;
          if (j === 5 && s === 22) return k === 1 ? 1 : base;
          if (j === 6 && s === 24) return k === 1 ? 2 : base;
          return base;                                    // j=1 clean
        }
        // [R,3^j,2,2]: k0 -> (sigma==1 ? 2 : flip)
        const k0 = (sig === 0) ? 1 : 2;
        return (k === k0) ? (sig === 1 ? 2 : flip) : base;
      }
      if (n2 >= 3) {                                      // [R,3^j,2^n2], n2>=3
        if (nR === 0) {
          const j = n3;
          if (j === 3 && s === 15) return k === 10 ? 2 : base;
          if (j === 4 && s === 18) return k === 1 ? 2 : base;
          return base;
        }
        const k0 = (sig === 0) ? 1 : 2;
        return (k === k0) ? 2 : base;                      // sigma=0: k0->2
      }
      return base;
    }
    // mu === 2
    const n2 = Y.filter(y => y === 2).length;
    const R = Y.filter(y => y >= 3);
    const t3 = R.filter(y => y === 3).length;
    const f4 = R.filter(y => y === 4).length;
    const Lp = R.filter(y => y >= 5);
    const k0 = (sig === 0) ? 1 : 2;
    if (R.length === 0) {                                // [2^j]
      const j = n2;
      if (j === 4) return k === 1 ? 1 : base;
      if (j >= 5) {
        if (k === 1) return 2;
        if (j >= 5 && j <= 7 && k === 3 * j - 11) return 1;
        if (j === 8 && k === 13) return 2;
      }
      return base;
    }
    if (Lp.length === 0 && t3 > 0 && f4 === 0) {         // [3^j,2^n2]
      const j = t3;
      if (j === 1) {
        if (n2 === 3 && s === 9) return k === 2 ? 0 : base;
        if (n2 === 4 && s === 11) return k === 5 ? 0 : base;
        if (n2 === 5 && s === 13) return k === 8 ? 2 : base;
        return base;                                    // n2<=2, n2>=6 clean
      }
      if (j === 2) {
        if (n2 === 2 && s === 10) return (k % 2 !== sig && k <= 3) ? flip : base;
        if (n2 === 3 && s === 12) return (k === 1) ? 2 : ((k === 6) ? 1 : base);
        if (n2 === 4 && s === 14) return (k === 1 || k === 9) ? 2 : base;
        if (n2 >= 5) return k === 1 ? 2 : base;
        return base;                                    // n2=1 clean
      }
      if (j === 3) {
        if (n2 === 1 && s === 11) return (k % 2 !== sig && k <= 4) ? flip : base;
        if (n2 === 2 && s === 13) return (k === 2) ? 2 : ((k === 7) ? 0 : base);
        if (n2 === 3 && s === 15) return k === 10 ? 2 : base;
        return base;                                    // n2>=4 clean
      }
      if (j === 4) {
        if (n2 === 1 && s === 14) return (k === 1) ? 2 : ((k === 8) ? flip : base);
        if (n2 === 2 && s === 16) return (k === 1) ? 2 : ((k === 11) ? 2 : base);
        if (n2 >= 3) return k === 1 ? 2 : base;      // census: n2=3..6 (s=18..24)
        return base;
      }
      if (j === 5) {
        if (n2 === 1 && s === 17) return (k === 2) ? 2 : ((k === 12) ? 2 : base);
        if (n2 === 2 && s === 19) return k === 2 ? 2 : base;
        return base;
      }
      if (j === 6) {
        if (n2 === 1 && s === 20) return k === 1 ? 2 : base;
        if (n2 === 2 && s === 22) return k === 1 ? 1 : base;
        if (n2 === 3 && s === 24) return k === 1 ? 2 : base;
        if (n2 >= 4) return k === 1 ? 2 : base;          // v2: probe [3^6,2^n2] s>=26
        return base;
      }
      if (j === 7 && n2 === 1 && s === 23) return k === 2 ? 0 : base;
      if (j === 7 && n2 === 2 && s === 25) return k === 2 ? 2 : base;  // v2: probe
      if (j >= 8) {                                       // v2: structural, probe j=8..18
        if (n2 === 1) return (j % 2 === 0) ? (k === 1 ? 2 : base) : (k === 2 ? flip : base);
        if (n2 === 2) return (j % 2 === 1) ? (k === 2 ? 2 : base) : (k === 1 ? flip : base);
        return (j % 2 === 0) ? (k === 1 ? 2 : base) : base;   // n2 >= 3
      }
      return base;
    }
    if (Lp.length === 0 && t3 === 0 && f4 > 0) {         // [4^f,2^n2]
      const f = f4;
      if (f === 1) {                                     // [4,2^n2]
        if (n2 === 3) return (k === 1 || k === 3) ? 2 : base;
        if (n2 >= 4) return k === 1 ? 2 : base;
        return base;                                     // n2<=2 clean
      }
      if (f === 2) {
        if (n2 === 1) return k === 2 ? 1 : base;          // [4,4,2]
        if (n2 === 2) return (k === 1 || k === 3 || k === 5) ? 2 : base;  // [4,4,2,2]
        if (n2 >= 3) return (k === 1 && sig === 0) ? 2 : base;
        return base;
      }
      if (f === 3) {
        if (n2 === 1) return (k % 2 !== sig && k >= 5 && k <= 7) ? 2 : base;   // [4,4,4,2]
        if (n2 === 2) return (k === 1) ? flip : ((k === 3) ? 2 : base);       // [4,4,4,2,2]
        return (k === k0) ? 2 : base;                                          // n2>=3 (s=18..24)
      }
      if (f >= 4) {
        if (n2 === 1) return base;                       // [4^f,2] f>=4 clean
        if (n2 === 2) return (k === 1) ? flip : ((k === 3) ? 2 : base);
        return (k === k0) ? 2 : base;                                          // n2>=3 (s=22,24)
      }
      return base;
    }
    if (Lp.length === 0 && t3 > 0 && f4 > 0) {           // [4^f,3^j,2^n2] etc
      if (n2 === 1) {
        if (ks === '[4,3,2]') return k === 1 ? 0 : base;
        if (t3 === 1 && f4 === 2) return (k % 2 !== sig && k <= 6) ? 2 : base;   // [4,4,3,2]
        if (t3 === 1 && f4 >= 3) return (k === k0) ? 2 : base;                  // [4^f,3,2] f>=3
        if (t3 === 2 && f4 === 1) return (k % 2 !== sig && k <= 5) ? 2 : base;   // [4,3,3,2]
        if (f4 === 1 && t3 >= 3) {                       // [4,3^j,2] j>=3
          if (k === k0) return 2;
          if (t3 >= 4 && t3 % 2 === 0 && k === 3) return 2;   // j=4,6 (sigma=0)
          return base;
        }
        if (t3 >= 2 && f4 >= 2) return (k === k0) ? 2 : base;   // [4^f,3^j,2] f>=2, j>=2
        return base;
      }
      if (n2 === 2) {
        if (ks === '[4,3,2,2]') return (k === 2 || k === 4) ? 2 : base;
        if (f4 === 1 && t3 === 2) return (k === k0) ? 2 : base;   // [4,3,3,2,2]
        return (k === k0) ? ((t3 % 2 === 1) ? 2 : flip) : base;   // census: t3 odd -> 2, even -> flip
      }
      if (n2 >= 3) {
        if (t3 >= 1 && sig === 0 && k === k0) return 2;
        return base;
      }
      return base;
    }
    if (Lp.length === 0) return base;                    // unreachable
    // Lp nonempty (parts >=5), possibly with 3s/4s
    const a = Lp[0], b = Lp.length >= 2 ? Lp[1] : 0;
    if (t3 === 0 && f4 === 0) {                          // only parts >=5
      if (Lp.length === 1) {                             // [a,2^j]
        if (n2 === 1) return (k % 2 === sig && k <= a - 6) ? flip : base;
        if (n2 === 2) {
          if (a <= 5) return base;
          return (k % 2 !== sig && k <= a - 5) ? ((k === a - 5) ? 2 : flip) : base;
        }
        if (n2 >= 3) {
          if (sig === 0 && k === 1) return 2;
        }
        return base;
      }
      if (Lp.length === 2) {                             // [a,b,2^j]
        if (n2 === 1) {
          const T = (a % 2 === 0) ? b - 4 : b - 5;
          return (k % 2 === sig && k <= T) ? flip : base;
        }
        if (n2 === 2) {
          if (ks === '[5,5,2,2]') return (k % 2 !== sig && k <= 3) ? ((k === 3) ? 2 : flip) : base;
          const T = (a % 2 === 0) ? b - 1 : b - 2;
          if (k % 2 !== sig && k <= T) {
            if (k === T) return (a % 2 === 0) ? 2 : flip;
            return flip;
          }
          return base;
        }
        if (n2 >= 3) {
          if (k === 1 && sig === 0) return 2;
          return base;
        }
        return base;
      }
      if (Lp.length >= 3) {                               // [a,b,c,...,2^j]
        if (n2 === 1) {
          const c = Lp[Lp.length - 1];
          return (k % 2 === sig && k <= c - 4) ? flip : base;
        }
        if (n2 === 2) {
          const c = Lp[Lp.length - 1];
          if (Lp.length === 3 && Lp[0] === Lp[1] && Lp[1] === c) {   // v2: [a,a,a,2,2] probe a=5..10
            if (k % 2 !== sig && k <= c - 3) return flip;
            if (k === c - 1) return 2;
            return base;
          }
          if (Lp.length === 3 && c >= 5) {                // v2 E16: W-law c-2 (probe s=24..34 complete)
            if (k === c - 1 && (c - 1) % 2 !== sig) return 2;
            if (k % 2 !== sig && k <= c - 2) return flip;
            return base;
          }
          let T = 3 + sig, term2 = (c % 2 === sig);
          if (c === 6 && sig === 0) { T = 5; term2 = true; }
          if (k % 2 !== sig && k <= T) {
            if (k === T && term2) return 2;
            return flip;
          }
          return base;
        }
        if (n2 >= 3) {
          if (k === 1 && sig === 0) return 2;
          return base;
        }
        return base;
      }
      return base;
    }
    // mixed: 3s/4s together with parts >=5
    if (n2 === 1) {
      if (t3 >= 2) return (k === k0) ? 2 : base;           // [L,3^j,2] j>=2 (any 4s)
      if (t3 === 1 && f4 === 0) {
        if (Lp.length === 1) {                            // [a,3,2]
          if (a <= 6) return base;
          return (k % 2 !== sig && k <= a - 6) ? 2 : base;
        }
        if (Lp.length === 2) {                            // [a,b,3,2]
          const T = (a % 2 === 1) ? b - 1 : b - 2;
          return (k % 2 !== sig && k <= T) ? 2 : base;
        }
        if (Lp.length >= 3) {                             // [a,b,c,3,2]
          const c = Lp[Lp.length - 1];
          const T = c - 1;                                // v2.1: sigma-split refuted (probe c=7..12)
          return (k % 2 !== sig && k <= T) ? 2 : base;
        }
        return base;
      }
      if (t3 === 1 && f4 >= 1) {                           // [a,4,3,2], [a,b,4,3,2], ...
        return (k % 2 !== sig && k <= 3) ? 2 : base;
      }
      return base;
    }
    if (n2 === 2) {
      if (t3 >= 1) {                                      // [R,3^j,2,2]: k0 -> (sigma==1?2:flip)
        if (ks === '[5,3,2,2]') return (k === k0) ? 2 : base;
        return (k === k0) ? (sig === 1 ? 2 : flip) : base;
      }
      if (t3 === 0 && f4 >= 1) {                           // [a,4,2,2], [a,b,4,2,2], [a,4,4,2,2]
        if (ks === '[5,4,2,2]') return k === 2 ? 2 : base;
        if (k === k0) return flip;
        if (sig === 0 && k === 3) return 2;
        return base;
      }
      return base;
    }
    if (n2 >= 3) {
      return (sig === 0 && k === k0) ? 2 : base;          // [L,3^j/4^f,2^n2] n2>=3
    }
    return base;
  }

  // ---------- r = 1 ----------
  if (r === 1) {
    if (Y.length === 1) {                                // [m,1] staircase d=8
      const m = Y[0];
      if (m <= 7) return base;
      return (k % 2 === sig && k <= m - 7) ? flip : base;
    }
    if (ks === '[4,4,1]') return k === 1 ? 0 : base;
    if (ks === '[4,4,4,1]') return (k % 2 !== sig && k >= 4 && k <= 6) ? 2 : base;
    if (ks === '[4,2,2,1]') return k === 2 ? 2 : base;    // s=9 exact
    const n2 = Y.filter(y => y === 2).length;
    const n3 = Y.filter(y => y === 3).length;
    const n4 = Y.filter(y => y === 4).length;
    const R = Y.filter(y => y >= 5);
    const k0 = (sig === 0) ? 1 : 2;
    if (R.length === 0 && n2 === Y.length) {              // [2^j,1]
      const j = n2;
      if (j === 4 && s === 9) return k === 3 ? 0 : base;
      if (j === 5 && s === 11) return k === 6 ? 0 : base;
      if (j === 6 && s === 13) return k === 9 ? 0 : base;
      if (j === 7 && s === 15) return k === 12 ? 2 : base;
      return base;
    }
    if (R.length === 0 && n3 === Y.length) {              // [3^j,1]
      const j = n3;
      if (j === 3 && s === 10) return (k === 1 || k === 3) ? 1 : base;
      if (j === 4 && s === 13) return k === 7 ? 0 : base;
      if (j === 5 && s === 16) return (k === 1) ? 1 : ((k === 11) ? 2 : base);
      if (j === 7 && s === 22) return k === 1 ? flip : base;
      if (j >= 8) return (j % 2 === 1) ? (k === 1 ? flip : base) : base;  // v2: probe j=8..17
      return base;
    }
    if (R.length === 0 && n3 >= 1 && n2 > 0 && n4 === 0) { // [3^j,2^n2,1]
      if (n3 === 1) {
        if (n2 === 2 && s === 8) return k === 1 ? 1 : base;
        if (n2 === 3 && s === 10) return k === 4 ? 1 : base;
        if (n2 === 4 && s === 12) return k === 7 ? 2 : base;
        return base;
      }
      if (n3 === 2) {
        if (n2 === 1 && s === 9) return k === 2 ? 0 : base;
        if (n2 === 2 && s === 11) return k === 5 ? 0 : base;
        if (n2 === 3 && s === 13) return k === 8 ? 2 : base;
        return base;
      }
      if (n3 === 3) {
        if (n2 === 1 && s === 12) return (k === 1) ? 2 : ((k === 6) ? 1 : base);
        if (n2 === 2 && s === 14) return k === 9 ? 2 : base;
        return base;
      }
      if (n3 === 4) {
        if (n2 === 1 && s === 15) return k === 10 ? 2 : base;
        return base;
      }
      if (n3 === 5) {
        if (n2 === 1 && s === 18) return k === 1 ? 2 : base;
        return base;
      }
      if (n3 === 6) {
        return base;                                    // j=6 n2=1 s=21: clean (census)
      }
      if (n3 === 7) {
        if (n2 === 1 && s === 24) return k === 1 ? 2 : base;
        return base;
      }
      return base;
    }
    // R nonempty
    const a = R[0];
    if (n2 === 0 && n3 === 0 && n4 === 0) {              // [R,1] pure
      if (R.length === 2) {
        const b = R[1];
        if (ks === '[4,4,1]') return k === 1 ? 0 : base;
        return (k % 2 === sig && k <= b - 4) ? flip : base;
      }
      if (R.length >= 3) {
        const c = R[R.length - 1];
        return (k % 2 === sig && k <= c - 4) ? flip : base;
      }
      return base;
    }
    if (n2 === 1 && n3 === 0 && n4 === 0) {               // [R,2,1]
      if (R.length === 1) {
        if (a <= 4) return base;
        return (k % 2 !== sig && k <= a - 4) ? ((k === a - 4) ? 2 : flip) : base;
      }
      if (R.length === 2) {
        const b = R[1];
        const T = (a % 2 === 0) ? b - 2 : b - 3;
        if (k % 2 !== sig && k <= T) {
          if (k === T) return (a % 2 === 0) ? 2 : flip;
          return flip;
        }
        return base;
      }
      if (R.length === 3) {
        const c = R[2];
        const odd = ((c + sig) % 2 === 1);
        let T = odd ? c - 2 : 3 - sig;
        if (c === 7 && sig === 1) T = 4;                   // v2: probe [8,7,7,2,1]@25, [9,8,7,2,1]@27
        if (k % 2 !== sig && k <= T) {
          if (k === T && odd) return 2;
          return flip;
        }
        return base;
      }
      if (R.length === 4) {
        if (sig === 0) return (k % 2 !== sig && k <= 3) ? ((k === 3) ? 2 : flip) : base;
        return (k === 2) ? flip : base;                  // [5,5,5,5,2,1]@23 census
      }
      return base;
    }
    if (n2 === 2 && n3 === 0 && n4 === 0) {               // [R,2,2,1]
      if (R.length === 0) {
        if (n3 > 0) { /* unreachable */ }
        return base;
      }
      return base;                                        // [a,2,2,1] a>=5 clean; small handled above
    }
    if (n2 === 0 && n3 === 1 && n4 === 0) {               // [R,3,1]
      if (R.length === 1) {
        if (a <= 4) return base;
        return (k % 2 !== sig && k <= a - 5) ? 2 : base;
      }
      if (R.length === 2) {
        const b = R[1];
        const T = (a % 2 === 1) ? b - 2 : b - 3;
        return (k % 2 !== sig && k <= T) ? 2 : base;
      }
      if (R.length === 3) {
        if (R[0] === R[1] && R[1] === R[2]) return (k % 2 !== sig && k <= R[0] - 3) ? 2 : base;   // v2: [a,a,a,3,1] probe a=5..9
        const c = R[2];
        const T = c - 2;                                  // v2.1: sigma-split refuted (probe c=7..12)
        return (k % 2 !== sig && k <= T) ? 2 : base;
      }
      if (R.length >= 4) {
        if (sig === 0) return (k % 2 !== sig && k <= 3) ? 2 : base;
        if (k === 2) return 2;                             // v2: probe sigma=1 (s>=25 only)
        return base;
      }
      return base;
    }
    if (n2 === 1 && n3 >= 1) {                            // [R,3^j,2,1]
      if (R.length === 0) {
        const j = n3;
        if (j === 3 && s === 12) return (k === 1) ? 2 : ((k === 6) ? 1 : base);
        if (j === 4 && s === 15) return k === 10 ? 2 : base;
        if (j === 5 && s === 18) return k === 1 ? 2 : base;
        if (j === 7 && s === 24) return k === 1 ? 2 : base;
        if (ks === '[4,3,2,1]') return (k === 1 || k === 3) ? 2 : base;   // s=10 exact
        if (n4 >= 1) return (sig === 0 && k === k0) ? 2 : base;   // [4^f,3^j,2,1]
        return base;
      }
      if (sig === 0 && k === 1) return 2;                 // [R,3^j,2,1]: sigma=0 -> k1=2
      return base;
    }
    if (n2 === 0 && n3 >= 2) {                            // [R,3^j,1]
      if (R.length === 0 && n4 === 1) {                    // [4,3^j,1]
        const j = n3;
        if (j === 2 && s === 11) return (k % 2 !== sig && k <= 4) ? 2 : base;
        if (j >= 3) return (k === k0) ? 2 : base;
        return base;                                      // j=1: [4,3,1] clean
      }
      if (n4 >= 1 && R.length >= 1) {                     // [R,4,3^j,1]
        if (sig === 0 && k === 1) return 2;
        return base;
      }
      if (sig === 0 && k === 1) return 2;                 // [R,3^j,1] min(R)>=5
      return base;
    }
    if (n4 >= 1 && n3 >= 1 && n2 === 0) {                 // [R,4,3^j,1]
      if (n3 === 1 && R.length >= 1) return (k === k0) ? 2 : base;   // [..,4,3,1] census-fit
      if (ks === '[4,4,3,1]') return (k % 2 !== sig && k <= 5) ? 2 : base;
      if (R.length === 0 && n3 === 1 && n4 === 1) return base;   // [4,3,1] clean
      if (sig === 0 && k === 1) return 2;
      return base;
    }
    if (n4 >= 1 && n2 === 1 && n3 === 0) {                 // [R,4^f,2,1]
      if (ks === '[4,2,1]') return base;                    // s=7 clean (census)
      if (ks === '[4,4,2,1]') return (k === 2 || k === 4) ? 2 : base;   // s=11 exact
      return (k === k0) ? (sig === 1 ? 2 : flip) : base;
    }
    if (n4 >= 1 && n2 === 0 && n3 === 0) return base;     // [R,4,1]: clean
    if (n4 >= 2 && n3 === 0 && n2 === 0) return base;     // [R,4,4,1]: clean
    return base;
  }

  // ---------- r = 2 ----------
  if (r === 2) {
    if (Y.length === 1) {                                // [m,1,1]
      const m = Y[0];
      if (m <= 5) return base;
      return (k % 2 !== sig && k <= m - 5) ? flip : base;
    }
    const n2 = Y.filter(y => y === 2).length;
    const n3 = Y.filter(y => y === 3).length;
    const n4 = Y.filter(y => y === 4).length;
    const R = Y.filter(y => y >= 5);
    const k0 = (sig === 0) ? 1 : 2;
    if (R.length === 0 && n2 === Y.length) {              // [2^j,1,1]
      const j = n2;
      if (j === 3 && s === 8) return k === 2 ? 1 : base;
      if (j === 4 && s === 10) return k === 5 ? 1 : base;
      if (j === 5 && s === 12) return k === 8 ? 1 : base;
      if (j === 6 && s === 14) return k === 11 ? 2 : base;
      return base;
    }
    if (ks === '[4,2,1,1]') return k === 1 ? 2 : base;     // s=8 exact
    if (ks === '[4,3,1,1]') return k === 2 ? 2 : base;     // s=9 exact
    if (R.length === 0 && n3 >= 1 && n4 === 0) {          // [3^j,2^n2,1,1]
      if (n2 === 0) {
        const j = n3;
        if (j === 2 && s === 8) return k === 1 ? 1 : base;
        if (j === 3 && s === 11) return k === 5 ? 0 : base;
        if (j === 4 && s === 14) return (k === 1 || k === 9) ? 2 : base;
        if (j === 6 && s === 20) return k === 1 ? 2 : base;
        if (j >= 5) return (j % 2 === 0) ? (k === 1 ? 2 : base) : base;   // v2: probe j=5..17
        return base;
      }
      if (n3 === 1) {
        if (n2 === 2 && s === 9) return k === 3 ? 0 : base;
        if (n2 === 3 && s === 11) return k === 6 ? 2 : base;
        return base;
      }
      if (n3 === 2) {
        if (n2 === 1 && s === 10) return k === 4 ? 1 : base;
        if (n2 === 2 && s === 12) return k === 7 ? 2 : base;
        return base;
      }
      if (n3 === 3) {
        if (n2 === 1 && s === 13) return k === 8 ? 2 : base;
        return base;
      }
      return base;
    }
    // R nonempty
    const a = R[0];
    if (n2 === 0 && n3 === 0 && n4 === 0) {              // [a,b,...,1,1]
      if (R.length === 2) {
        const b = R[1];
        const T = (a % 2 === 1) ? b - 2 : b - 3;
        if (k % 2 !== sig && k <= T) {
          if (k === T) return (a % 2 === 1) ? 2 : flip;
          return flip;
        }
        return base;
      }
      if (R.length >= 3) {                                 // [..,c,1,1]: flip at k!≡σ k<=c-2, term2 iff (c+σ) odd
        const c = R[R.length - 1];
        const T = c - 2;
        if (k % 2 !== sig && k <= T) {
          if (k === T && (c + sig) % 2 === 1) return 2;
          return flip;
        }
        return base;
      }
      return base;
    }
    if (n3 >= 1 && n2 === 0) {                            // [R,3^j,(4^i),1,1]
      if (sig === 0 && k === 1) return 2;
      return base;
    }
    if (n4 >= 1 && n3 === 0 && n2 === 0) {                // [R,4^j,1,1]
      if (R.length === 0 && n4 === 2 && s === 10) return (k % 2 !== sig && k <= 3) ? ((k === 3) ? 2 : flip) : base;
      return (k === k0) ? (sig === 1 ? 2 : flip) : base;
    }
    if (n4 >= 1 && n3 >= 1 && n2 === 0) {                // [R,4^i,3^j,1,1]
      if (sig === 0 && k === 1) return 2;
      return base;
    }
    return base;
  }

  // ---------- r = 3 ----------
  if (r === 3) {
    if (Y.length === 1) {                                // [m,1,1,1]
      const m = Y[0];
      if (m <= 4) return base;
      return (k % 2 === sig && k <= m - 5) ? flip : base;
    }
    const n2 = Y.filter(y => y === 2).length;
    const n3 = Y.filter(y => y === 3).length;
    const n4 = Y.filter(y => y === 4).length;
    const R = Y.filter(y => y >= 5);
    if (R.length === 0 && n2 === Y.length) {              // [2^j,1,1,1]
      const j = n2;
      if (j === 2 && s === 7) return k === 1 ? 0 : base;
      if (j === 3 && s === 9) return k === 4 ? 0 : base;
      if (j === 4 && s === 11) return k === 7 ? 0 : base;
      if (j === 5 && s === 13) return k === 10 ? 2 : base;
      return base;
    }
    if (R.length === 0 && n3 === 1 && n2 === 1 && s === 8) return k === 2 ? 1 : base;
    if (R.length === 0 && n3 === 1 && n2 === 2 && s === 10) return k === 5 ? 2 : base;
    if (R.length === 0 && n3 === 2 && n2 === 1 && s === 11) return k === 6 ? 2 : base;
    if (R.length === 0 && n3 >= 2 && n4 === 0) {          // [3^j,(2),1,1,1]
      const j = n3;
      if (n2 === 0) {
        if (j === 2 && s === 9) return k === 3 ? 0 : base;
        if (j === 3 && s === 12) return k === 7 ? 2 : base;
        if (j === 4 && s === 15) return k === 1 ? 0 : base;
        if (j === 6 && s === 21) return k === 1 ? 0 : base;
        if (j >= 5) return (j % 2 === 0) ? (k === 1 ? flip : base) : base;  // v2: probe j=5..16
        return base;
      }
      return base;
    }
    if (n2 === 0 && n3 === 0 && n4 === 0) {               // [R,1^3] pure
      if (R.length === 2) {                               // [a,b,1^3]: flip k≡σ k<=W
        const b = R[1];
        const W = ((b + sig) % 2 === 0) ? b - 2 : b - 3;
        return (k % 2 === sig && k <= W) ? flip : base;
      }
      if (R.length >= 3) {                                 // [..,c,1^3]: flip k≡σ k<=W
        const c = R[R.length - 1];
        const W = ((c + sig) % 2 === 0) ? c - 1 : c - 2;
        return (k % 2 === sig && k <= W) ? flip : base;
      }
      return base;
    }
    // R nonempty or 4s: [R,3^j,4^i,1,1,1]
    if (n2 === 0 && n4 >= 1 && n3 === 0) {               // [R,4^j,1^3]: flip k≡σ k<=2
      return (k % 2 === sig && k <= 2) ? flip : base;
    }
    if (n2 === 0 && n3 >= 1) {                           // [R,3^j,(4^i),1^3]
      if (sig === 1 && k === 1) return flip;
      return base;
    }
    return base;                                          // [R,2^j,1^3] etc: checker
  }

  // ---------- r = 4 ----------
  if (r === 4) {
    if (Y.length === 1) {                                // [m,1,1,1,1]
      const m = Y[0];
      if (m === 3) return k === 1 ? 0 : base;             // [3,1^4]@7 census
      if (m <= 5) return base;
      return (k % 2 !== sig && k <= m - 5) ? 2 : base;
    }
    const n2 = Y.filter(y => y === 2).length;
    const n3 = Y.filter(y => y === 3).length;
    const n4 = Y.filter(y => y === 4).length;
    const R = Y.filter(y => y >= 5);
    const k0 = (sig === 0) ? 1 : 2;
    if (R.length === 0 && n2 === Y.length) {              // [2^j,1^4]
      const j = n2;
      if (j === 2 && s === 8) return k === 3 ? flip : base;
      if (j === 3 && s === 10) return (k === 1) ? 2 : ((k === 6) ? flip : base);
      if (j === 4 && s === 12) return (k === 1 || k === 9) ? 2 : base;
      if (j === 5 && s === 14) return k === 1 ? 2 : base;
      if (j >= 6) return k === 1 ? 2 : base;
      return base;
    }
    if (R.length === 0 && n3 === 1 && n2 === 0 && s === 7) return k === 1 ? 0 : base;
    if (R.length === 0 && n3 === 1 && n2 === 1 && s === 9) return k === 4 ? 2 : base;
    if (R.length === 0 && n3 >= 2 && n4 === 0) {          // [3^j,2^n2,1^4]
      if (n2 === 0) {
        const j = n3;
        if (j === 2 && s === 10) return (k === 1 || k === 5) ? 2 : base;
        if (j === 3 && s === 13) return k === 2 ? 2 : base;
        if (j === 4 && s === 16) return (k === 1 || k === 3) ? 2 : base;
        if (j === 5 && s === 19) return k === 2 ? 2 : base;
        if (j === 6 && s === 22) return (k === 1 || k === 3) ? 2 : base;
        if (j === 7 && s === 25) return k === 2 ? 2 : base;
        if (j >= 8) return (j % 2 === 1) ? (k === 2 ? 2 : base) : ((k === 1 || k === 3) ? 2 : base);  // v2: probe
        return base;
      }
      return (k === k0) ? 2 : base;                       // [3^j,2^n2,1^4] n2>=1
    }
    if (R.length === 0 && n4 >= 1 && n3 >= 2 && n2 === 0) {  // [4^f,3^j,1^4] f>=1, j>=2
      if (k === k0) return 2;
      if (sig === 0 && k === 3) return 2;                // j even (s even)
      return base;
    }
    if (R.length === 0 && n4 >= 2 && n2 === 0 && n3 === 0) {  // [4^f,1^4] f>=2
      return (k % 2 !== sig && k <= 4) ? 2 : base;
    }
    // R nonempty
    const a = R[0];
    if (n2 === 0 && n3 === 0 && n4 === 0) {              // [R,1^4] pure: 2 at k!≡σ k<=min(R)
      if (R.length === 2) return (k % 2 !== sig && k <= R[1]) ? 2 : base;
      if (R.length >= 3) return (k % 2 !== sig && k <= R[R.length - 1]) ? 2 : base;
      return base;
    }
    if (n2 === 0 && n3 >= 1) {                            // [R,3^j,(4^i),1^4]
      if (n3 === 1) return (k % 2 !== sig && k <= 3 - sig) ? 2 : base;
      if (R.length === 1) return (k % 2 !== sig && k <= 3 - sig) ? 2 : base;
      if (sig === 1 && R.length >= 2 && (R[0] >= 6 || n3 >= 3) && k === k0) return 2;
      if (sig === 0) return (k % 2 !== sig && k <= 3) ? 2 : base;   // [a,b,3,3,1^4]
      return base;
    }
    if (n2 === 0 && n4 >= 1 && n3 === 0) {                // [R,4^j,1^4]: 2 at k!≡σ k<=4
      return (k % 2 !== sig && k <= 4) ? 2 : base;
    }
    if (n2 >= 1 && n3 >= 1) {                             // [R,3^j,2^n2,1^4]
      return (k === k0) ? 2 : base;
    }
    if (n2 >= 1 && n3 === 0) {                            // [R,2^j,(4^i),1^4]
      return (k === k0) ? 2 : base;
    }
    return base;
  }

  // ---------- r >= 5 ----------
  if (r >= 5) {
    const n2 = Y.filter(y => y === 2).length;
    const n3 = Y.filter(y => y === 3).length;
    const n4 = Y.filter(y => y === 4).length;
    const R = Y.filter(y => y >= 5);
    const k0 = (sig === 0) ? 1 : 2;
    if (R.length === 0 && n2 === Y.length) {              // [2^j,1^r]
      const j = n2;
      if (r === 5) {
        if (j === 1 && s === 7) return k === 2 ? 0 : base;
        if (j === 2 && s === 9) return (k === 1 || k === 5) ? 0 : base;
        if (j === 3 && s === 11) return k === 8 ? 2 : base;
        return base;                                      // j>=4: sigma=1 clean
      }
      if (r === 6) {
        if (j === 1 && s === 8) return k === 4 ? flip : base;
        if (j === 2 && s === 10) return (k === 3 || k === 7) ? 2 : base;
        if (j >= 3) return (k === 1 && sig === 0) ? 2 : base;
        return base;
      }
      if (r >= 7) {                                       // [2^j,1^r] r>=7: j-regime
        if (j === 1) {
          if (sig === 0) return (k === 1) ? 2 : ((k === 4) ? 1 : base);
          return (k === 2) ? flip : ((k === 6) ? 2 : base);
        }
        if (j === 2) {
          if (sig === 0) return k === 3 ? 2 : base;
          return k === 1 ? flip : base;
        }
        return (k === 1 && sig === 0) ? 2 : base;          // j>=3
      }
      return base;
    }
    if (Y.length === 1 && Y[0] === 3) {                   // [3,1^r] r>=5
      if (k === 1) return 0;
      if (sig === 0 && k === 3) return 2;
      return base;
    }
    if (sig === 0 && k === 1 && Y.length > 0) return 2;   // mixed [R,3^j,4^i,2^j,1^r]
    return base;                                          // rest: checker
  }

  return base;
}

module.exports = { d8claim };
