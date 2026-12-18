'use strict';
// case-D channel complete census to m <= 1e12 (fast lane 2026-12-18 ~1845z session).
//
// Extends K2632's m <= 1e9 census (famA k <= 11180 / famB w <= 44721) to m <= 1e12:
//   family A: k <= 353553  (m > 8k^2  =>  k <= sqrt(1e12/8) = 353553.39)
//   family B: w <= 1414213 (m > w^2/2 =>  w <= sqrt(2e12)   = 1414213.56)
//
// Squarefree split WITHOUT factoring w^2+4 / 4k^2+1:
//   a square divisor p^2 of w^2+4 (p odd) forces -4 to be a QR mod p, i.e. p = 1 mod 4,
//   and w = +-r mod p^2 where r^2 = -4 mod p^2 (Tonelli via i = z^((p-1)/4), Hensel lift).
//   A sieve over primes p = 1 mod 4 up to sqrt(max n) marks exactly the indices with a
//   nontrivial square divisor; unmarked indices have squarefree n (a2 = 1 resp. a = 1).
//   Marked indices get a2 = prod p^floor(e_p/2) over their marked primes (exact, by
//   repeated division), s = n / a2^2 (squarefree by construction).
//
// Pell equations (BigInt, continued fractions, early termination):
//   family B: x^2 - s y^2 = -1 with x = 2k. ALL solutions are convergents of sqrt(s)
//             (Legendre: |x/y - sqrt(s)| = 1/(y^2(x/y+sqrt(s))) < 1/(2y^2) always),
//             convergent denominators strictly increase => scanning convergents while
//             q <= ymax is complete. ymax = floor(MBOUND*a2/(w^2+4)) since m = a2*s*y.
//   family A: w^2 - s e^2 = -4 with w, e odd. For s >= 17 all solutions are convergents
//             (need x/y + sqrt(s) > 8). s in {5, 13}: seed + unit-orbit path (published
//             pellM4, cross-checked against brute force in xcheck).
//
// Class assembly and W/D are the published conventions (K2631/K2632):
//   famB: c = 2+2kw, H = 4k-w, b = 4k+w, sx = c-4, span = 8k, 4k > w, m = a2*s*y.
//   famA: c = 2+2kw, H = w-4k, b = w+4k, sx = 2kw-2, span = 2w, w > 4k, m = s*a*e.
//   Rung verification (rungs.get(c)===H && rungs.get(sx)===b) asserted for every class.
//   W/D via an optimized sliding-window WD (validated against all published values
//   and WDbrute for small n).

const fs = require('fs');

// ---------------- basic number theory ----------------
function bisqrt(n) { if (n < 2n) return n; let x = BigInt(Math.floor(Math.sqrt(Number(n)))); if (x < 1n) x = 1n; while (true) { const y = (x + n / x) / 2n; if (y >= x) return x; x = y; } }

let PRIMES = null;
function getPrimes(limit) {
  if (PRIMES && PRIMES[PRIMES.length - 1] >= limit) return PRIMES;
  const comp = new Uint8Array(limit + 1); const out = [];
  for (let i = 2; i <= limit; i++) { if (!comp[i]) { out.push(i); if (i <= limit / i) for (let j = i * i; j <= limit; j += i) comp[j] = 1; } }
  PRIMES = out; return out;
}
// exact for N <= 4e12 with prime table to 2e6 (leftover has all factors > 2e6,
// so leftover = 1 or prime; p^2 with p > 2e6 exceeds 4e12).
function factorize(n) {
  const primes = getPrimes(2000000); const f = new Map(); let N = n;
  for (const p of primes) { if (p * p > N) break; if (N % p === 0) { let e = 0; while (N % p === 0) { N /= p; e++; } f.set(p, e); } }
  if (N > 1) f.set(N, (f.get(N) || 0) + 1);
  return f;
}
function modpow(b, e, m) { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
// sqrt(-1) mod p for prime p = 1 mod 4: i = z^((p-1)/4) with z a non-residue.
function sqrtNeg1(p) {
  const P = BigInt(p);
  let z = 2n;
  while (modpow(z, (P - 1n) / 2n, P) !== P - 1n) { z++; if (z > 100n) throw new Error('nonresidue fail p=' + p); }
  const i = modpow(z, (P - 1n) / 4n, P);
  if ((i * i) % P !== P - 1n) throw new Error('sqrtNeg1 fail p=' + p);
  return Number(i);
}
// Hensel lift root of x^2 = -1 from mod p to mod p^2.
function liftNeg1ToP2(p) {
  const P = BigInt(p), P2 = BigInt(p) * BigInt(p);
  const i = BigInt(sqrtNeg1(p));
  // i^2 + 1 = p*c ; t = -c * (2i)^{-1} mod p ; i2 = i + p*t
  const c = (i * i + 1n) / P;
  const inv2i = modpow((2n * i) % P, P - 2n, P);
  const t = (P - (c * inv2i) % P) % P;
  const i2 = (i + P * t) % P2;
  if ((i2 * i2) % P2 !== P2 - 1n) throw new Error('lift fail p=' + p);
  return i2; // 0 < i2 < p^2, i2^2 = -1 mod p^2
}

// ---------------- square-divisor sieve ----------------
// mode 'B': n(i) = i^2 + 4, odd i <= IMAX, primes p=1 mod 4, p <= sqrt(IMAX^2+4)
// mode 'A': n(k) = 4k^2 + 1, odd k <= KMAX, primes p=1 mod 4, p <= sqrt(4*KMAX^2+1)
// returns Map: index -> array of primes p with p^2 | n(index)
function squareSieve(mode, IMAX) {
  const nmax = mode === 'B' ? IMAX * IMAX + 4 : 4 * IMAX * IMAX + 1;
  const pmax = Math.floor(Math.sqrt(nmax));
  const primes = getPrimes(pmax);
  const marks = new Map();
  let nPrimes = 0, nMarks = 0;
  for (const p of primes) {
    if (p % 4 !== 1) continue;
    if (p * p > nmax) break;
    nPrimes++;
    const P2 = BigInt(p) * BigInt(p);
    const i2 = liftNeg1ToP2(p); // i2^2 = -1 mod p^2
    let roots;
    if (mode === 'B') {
      const r = (2n * i2) % P2; // r^2 = -4 mod p^2
      if ((r * r) % P2 !== (P2 - 4n) % P2) throw new Error('root check B p=' + p);
      roots = [Number(r), Number(P2 - r)];
    } else {
      const inv2 = (P2 + 1n) / 2n;
      const t = (i2 * inv2) % P2; // (2k)^2 = -1 mod p^2 <=> k = +-t
      if ((2n * t) * (2n * t) % P2 !== P2 - 1n) throw new Error('root check A p=' + p);
      roots = [Number(t), Number(P2 - t)];
    }
    for (const r0 of roots) {
      for (let i = r0; i <= IMAX; i += p * p) {
        if (i % 2 === 1) {
          let a = marks.get(i); if (!a) { a = []; marks.set(i, a); }
          a.push(p); nMarks++;
        }
      }
    }
  }
  return { marks, nPrimes, nMarks };
}

// squarefree split of n given marked primes (exact; s squarefree by construction)
function sfFromMarks(n, ps) {
  if (!ps || ps.length === 0) return [n, 1];
  let a2 = 1, rem = n;
  for (const p of ps) {
    if (n % (p * p) !== 0) throw new Error('mark inconsistency n=' + n + ' p=' + p);
    let e = 0; while (rem % p === 0) { rem /= p; e++; }
    let h = e >> 1; for (let j = 0; j < h; j++) a2 *= p;
  }
  const s = n / (a2 * a2);
  return [s, a2];
}

// ---------------- Pell: x^2 - s y^2 = -1, all solutions with y <= ymax (CF convergents) ----------------
function pellM1(s, ymax) {
  const sols = [];
  const S = BigInt(s);
  const a0 = bisqrt(S);
  if (a0 * a0 === S) return sols;
  let m = 0n, d = 1n, a = a0;
  let p_prev = 1n, p = a0, q_prev = 0n, q = 1n;
  if (p * p - S * q * q === -1n) sols.push([p, q]);
  const ymaxB = BigInt(ymax);
  let iter = 0;
  while (q <= ymaxB && iter < 2000000) {
    const m2 = d * a - m;
    const d2 = (S - m2 * m2) / d;
    const a2 = (a0 + m2) / d2;
    m = m2; d = d2; a = a2;
    const p2 = a * p + p_prev, q2 = a * q + q_prev;
    p_prev = p; q_prev = q; p = p2; q = q2;
    if (q > ymaxB) break;
    if (p * p - S * q * q === -1n) sols.push([p, q]);
    iter++;
  }
  return sols;
}

// ---------------- Pell: x^2 - s y^2 = -4, x,y odd, y <= ymax (published pellM4) ----------------
function pellM4(s, ymax) {
  const sols = [];
  if (s === 5 || s === 13) {
    let u, v;
    if (s === 5) { u = 9n; v = 4n; } else { u = 649n; v = 180n; }
    const ybound = s === 5 ? 12 : 400;
    const seeds = [];
    const Sb = BigInt(s);
    for (let y = 1n; y <= BigInt(ybound); y++) {
      const x2 = Sb * y * y - 4n;
      const x = bisqrt(x2);
      if (x * x === x2) { seeds.push([x, y]); if (x !== 0n) seeds.push([-x, y]); }
    }
    const seen = new Set();
    for (const sd of seeds) {
      for (let dir = 0; dir < 2; dir++) {
        let z = sd;
        while (true) {
          const y = z[1];
          if (y > BigInt(ymax)) break;
          if (y >= 1n && z[0] > 0n) { const key = z[0] + ',' + z[1]; if (!seen.has(key)) { seen.add(key); sols.push([Number(z[0]), Number(z[1])]); } }
          z = dir === 0 ? [z[0] * u + Sb * z[1] * v, z[0] * v + z[1] * u] : [z[0] * u - Sb * z[1] * v, -z[0] * v + z[1] * u];
          if (z[1] <= 0n) break;
        }
      }
    }
    return sols.filter(so => so[0] > 0 && so[0] % 2 === 1 && so[1] % 2 === 1);
  }
  const S = BigInt(s);
  const a0 = bisqrt(S);
  let m = 0n, d = 1n, a = a0;
  let p_prev = 1n, p = a0, q_prev = 0n, q = 1n;
  if (a0 * a0 - S === -4n && a0 % 2n === 1n) sols.push([Number(a0), 1]);
  const ymaxB = BigInt(ymax);
  let iter = 0;
  while (q <= ymaxB && iter < 2000000) {
    const m2 = d * a - m;
    const d2 = (S - m2 * m2) / d;
    const a2 = (a0 + m2) / d2;
    m = m2; d = d2; a = a2;
    const p2 = a * p + p_prev, q2 = a * q + q_prev;
    p_prev = p; q_prev = q; p = p2; q = q2;
    if (q > ymaxB) break;
    if (p * p - S * q * q === -4n && p % 2n === 1n && q % 2n === 1n) sols.push([Number(p), Number(q)]);
    iter++;
  }
  return sols;
}

// ---------------- lattice points on x^2+y^2 = m^2 (published core) ----------------
function sumSqPrime(p) {
  for (let a = 1; a * a * 2 <= p; a++) { const b2 = p - a * a; const b = Math.round(Math.sqrt(b2)); if (b * b === b2) return [a, b]; }
  for (let a = 0; a * a <= p; a++) { const b2 = p - a * a; const b = Math.round(Math.sqrt(b2)); if (b * b === b2) return [a, b]; }
  throw new Error('sumSqPrime failed ' + p);
}
function gmul(z1, z2) { return [z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0]]; }
function gpow(z, e) { let r = [1, 0]; let b = z; while (e > 0) { if (e & 1) r = gmul(r, b); b = gmul(b, b); e >>= 1; } return r; }
function repsOfM2(m) {
  const f = factorize(m); let D = 1; const p1 = [];
  for (const [p, e] of f) { if (p % 4 === 3) { let q = 1; for (let i = 0; i < e; i++) q *= p; D *= q; } else if (p % 4 === 1) p1.push([p, e]); }
  const parts = [];
  for (const [p, e] of p1) { const [a, b] = sumSqPrime(p); const pi = [a, b], piB = [a, -b]; const ch = []; for (let al = 0; al <= 2 * e; al++) ch.push(gmul(gpow(pi, al), gpow(piB, 2 * e - al))); parts.push(ch); }
  let cur = [[1, 0]];
  for (const ch of parts) { const nx = []; for (const c of cur) for (const h of ch) nx.push(gmul(c, h)); cur = nx; }
  const out = [];
  for (const [x, y] of cur) out.push([Math.abs(D * x), Math.abs(D * y)]);
  return out;
}
function rungsOf(m) {
  const reps = repsOfM2(m); const rungs = new Map(); rungs.set(0, m);
  for (const [x, y] of reps) {
    if (x % 4 === 0 && y % 2 === 1) { if (!rungs.has(x)) rungs.set(x, y); else if (rungs.get(x) !== y) throw new Error('rung mismatch m=' + m); }
    if (y % 4 === 0 && x % 2 === 1) { if (!rungs.has(y)) rungs.set(y, x); else if (rungs.get(y) !== x) throw new Error('rung mismatch m=' + m); }
  }
  return rungs;
}
function pointsOf(m) { const rungs = rungsOf(m); const pts = []; for (const [x, h] of rungs) { if (x === 0) pts.push([0, h], [0, -h]); else pts.push([x, h], [x, -h], [-x, h], [-x, -h]); } return pts; }

// ---------------- W / D (optimized sliding window; same semantics as published WDfast) ----------------
function WD(pts) {
  const n = pts.length;
  if (n < 5) return null;
  const xs = new Float64Array(n), ys = new Float64Array(n), us = new Float64Array(n), vs = new Float64Array(n);
  for (let i = 0; i < n; i++) { const p = pts[i]; xs[i] = p[0]; ys[i] = p[1]; us[i] = p[0] - p[1]; vs[i] = p[0] + p[1]; }
  function hiSpan(ax, ay) {
    let axlo = Infinity, axhi = -Infinity, aylo = Infinity, ayhi = -Infinity;
    for (let i = 0; i < n; i++) { if (ax[i] < axlo) axlo = ax[i]; if (ax[i] > axhi) axhi = ax[i]; if (ay[i] < aylo) aylo = ay[i]; if (ay[i] > ayhi) ayhi = ay[i]; }
    return Math.max(axhi - axlo, ayhi - aylo);
  }
  function minSpan(ax, ay) {
    const order = Array.from({ length: n }, (_, i) => i).sort((a, b) => ax[a] - ax[b]);
    // exists5(T): 5 points with ax-range <= T and ay-range <= T.
    // Monotone in T; W is the minimal integer T with exists5(T) (coordinates are
    // integers < 2^53, exactly representable). Binary search over the integer range
    // [0, hi] therefore returns the same value as the published candidate-set search
    // (the minimal feasible T is always achieved as a coordinate difference), without
    // materializing the O(n^2) candidate set.
    function exists5(T) {
      const win = []; // sorted ay values of window
      let lo = 0;
      for (let hi = 0; hi < n; hi++) {
        // insert ay[order[hi]]
        const val = ay[order[hi]];
        let a = 0, b = win.length;
        while (a < b) { const mid = (a + b) >> 1; if (win[mid] < val) a = mid + 1; else b = mid; }
        win.splice(a, 0, val);
        while (ax[order[hi]] - ax[order[lo]] > T) {
          const del = ay[order[lo]];
          let a2 = 0, b2 = win.length;
          while (a2 < b2) { const mid = (a2 + b2) >> 1; if (win[mid] < del) a2 = mid + 1; else b2 = mid; }
          win.splice(a2, 1);
          lo++;
        }
        if (win.length >= 5) {
          // two-pointer: exists j with win[j+4]-win[j] <= T
          let l = 0;
          for (let h = 4; h < win.length; h++) {
            while (win[h] - win[l] > T) l++;
            if (h - l + 1 >= 5) return true;
          }
        }
      }
      return false;
    }
    if (!exists5(hiSpan(ax, ay))) return null;
    let loI = 0, hiI = hiSpan(ax, ay);
    // NOTE: hiI can exceed 2^31 (coordinate spans at m ~ 1e12 reach ~4.4e12); the
    // midpoint must use float division, NOT (lo+hi)>>1 which wraps to negative int32.
    while (loI < hiI) { const mid = loI + Math.floor((hiI - loI) / 2); if (exists5(mid)) hiI = mid; else loI = mid + 1; }
    return loI;
  }
  const W = minSpan(xs, ys);
  const D = minSpan(us, vs);
  return [W, D];
}

// brute force WD for small n (published WDbrute, cross-check)
function WDbrute(pts) {
  const n = pts.length; if (n < 5) return null;
  const xs = [], ys = [], us = [], vs = [];
  for (const p of pts) { xs.push(p[0]); ys.push(p[1]); us.push(p[0] - p[1]); vs.push(p[0] + p[1]); }
  let W = Infinity, D = Infinity;
  const c = [0, 1, 2, 3, 4];
  while (true) {
    let a = Infinity, b = -Infinity, d2 = Infinity, e2 = -Infinity, f2 = Infinity, g2 = -Infinity;
    for (let k = 0; k < 5; k++) { const i = c[k]; const x = xs[i], y = ys[i], u = us[i], v = vs[i];
      if (x < a) a = x; if (x > b) b = x; if (y < d2) d2 = y; if (y > e2) e2 = y; if (u < f2) f2 = u; if (u > g2) g2 = u; }
    let vmin = Infinity, vmax = -Infinity;
    for (let k = 0; k < 5; k++) { const v = vs[c[k]]; if (v < vmin) vmin = v; if (v > vmax) vmax = v; }
    const sp = Math.max(b - a, e2 - d2); if (sp < W) W = sp;
    const sr = Math.max(g2 - f2, vmax - vmin); if (sr < D) D = sr;
    let k = 4; while (k >= 0 && c[k] === n - 5 + k) k--; if (k < 0) break;
    c[k]++; for (let j = k + 1; j < 5; j++) c[j] = c[j - 1] + 1;
  }
  return [W, D];
}

// ---------------- census drivers ----------------
const MBOUND_DEFAULT = 1e12;

function famBScan(WMAX, MBOUND, marksB) {
  const classes = [];
  let nSkippedYmax0 = 0;
  for (let w = 1; w <= WMAX; w += 2) {
    const n2 = w * w + 4;
    const [s, a2] = sfFromMarks(n2, marksB.get(w));
    if (s === 1) continue;
    const ymax = Math.floor((MBOUND * a2) / n2);
    if (ymax < 1) { nSkippedYmax0++; continue; }
    const sols = pellM1(s, ymax);
    for (const [xb, yb] of sols) {
      // exact norm check
      if (xb * xb - BigInt(s) * yb * yb !== -1n) throw new Error('pellM1 norm fail s=' + s);
      if (xb % 4n !== 2n) throw new Error('x mod 4 fail s=' + s + ' (s must be 5 mod 8)');
      const k = Number(xb / 2n);
      const m = Number(BigInt(a2) * BigInt(s) * yb);
      if (m > MBOUND) continue;
      if (4 * k <= w) continue; // family A side
      const c = 2 * k * w + 2, H = 4 * k - w, b = 4 * k + w, sx = c - 4;
      classes.push({ fam: 'B', m, k, w, s, a2, c, H, b, sx, span: 8 * k });
    }
  }
  return { classes, nSkippedYmax0 };
}

function famAScan(KMAX, MBOUND, marksA) {
  const classes = [];
  for (let k = 1; k <= KMAX; k += 2) {
    const N = 4 * k * k + 1;
    const [s, a] = sfFromMarks(N, marksA.get(k));
    if (s === 1) continue;
    if (s % 8 !== 5) continue; // necessary for odd w (never triggers: N = 5 mod 8, a odd)
    const emax = Math.floor(MBOUND / (s * a));
    if (emax < 1) continue;
    const sols = pellM4(s, emax);
    for (const [w, e] of sols) {
      if (w <= 4 * k) continue; // family B side
      const m = s * a * e;
      if (m > MBOUND) continue;
      const c = 2 * k * w + 2, H = w - 4 * k, b = w + 4 * k, sx = 2 * k * w - 2;
      classes.push({ fam: 'A', m, k, w, e, s, a, c, H, b, sx, span: 2 * w });
    }
  }
  return classes;
}

// verify rung structure + compute W/D + classify for a list of parametrized classes
// onProgress(i, total, rec) is called after each class (optional; used by the staged driver)
function analyzeClasses(classes, MBOUND, onProgress) {
  const out = [];
  for (let idx = 0; idx < classes.length; idx++) {
    const cl = classes[idx];
    const rungs = rungsOf(cl.m);
    if (rungs.get(cl.c) !== cl.H) throw new Error('RUNGFAIL c m=' + cl.m + ' fam=' + cl.fam);
    if (rungs.get(cl.sx) !== cl.b) throw new Error('RUNGFAIL sx m=' + cl.m + ' fam=' + cl.fam);
    let nb = 0;
    for (const x of rungs.keys()) if (x > cl.c) nb++;
    // nested rung existence: exists rung p (p != c, p != sx) with |p-c| + h_p <= H
    let configExists = false, nestedBest = null;
    for (const [p, h] of rungs) {
      if (p === cl.c || p === cl.sx) continue;
      const v = Math.abs(p - cl.c) + h;
      if (v <= cl.H) { configExists = true; if (nestedBest === null || v < nestedBest) nestedBest = v; }
    }
    const pts = pointsOf(cl.m);
    const [W, D] = WD(pts);
    const gap = D - W;
    const Wmod4 = ((W % 4) + 4) % 4;
    const w2 = Wmod4 === 2;
    const rec = {
      fam: cl.fam, m: cl.m, k: cl.k, w: cl.w, s: cl.s,
      n: pts.length, W, D, gap, Wmod4, w2,
      spanTheory: cl.span, WeqSpan: W === cl.span,
      configExists, nestedBest,
      w2threatGap8: w2 && gap <= 6,   // threat to the original gap-8 conjecture
      gap4violation: w2 && gap <= 2,  // violation of the revised conjecture (gap >= 4)
      pure: W === cl.span && Wmod4 === 0,
    };
    if (cl.fam === 'A') { rec.e = cl.e; rec.a = cl.a; rec.nb = nb; rec.Weq2w = W === 2 * cl.w; }
    else { rec.a2 = cl.a2; rec.Weq8k = W === 8 * cl.k; rec.Weq8km2 = W === 8 * cl.k - 2; }
    out.push(rec);
    if (onProgress) onProgress(idx, classes.length, rec);
  }
  return out;
}

// ---------------- main ----------------
// modes:
//   famB <MBOUND> <WMAX>   : family B w-scan
//   famA <MBOUND> <KMAX>   : family A k-scan
//   full  <MBOUND>         : both, with complete bounds for MBOUND
if (require.main !== module) {
  // required as a library: do not run the CLI experiment
} else {
const mode = process.argv[2] || 'full';
const MBOUND = Number(process.argv[3] || MBOUND_DEFAULT);

function runFamB(WMAX) {
  const t0 = Date.now();
  const { marks, nPrimes, nMarks } = squareSieve('B', WMAX);
  const sieveMs = Date.now() - t0;
  const { classes, nSkippedYmax0 } = famBScan(WMAX, MBOUND, marks);
  const t1 = Date.now();
  const recs = analyzeClasses(classes, MBOUND);
  const t2 = Date.now();
  const summary = {
    fam: 'B', WMAX, MBOUND, nPrimes1mod4: nPrimes, nMarks: nMarks,
    nParamClasses: classes.length, nSkippedYmax0,
    nClasses: recs.length,
    nUniqueM: new Set(recs.map(r => r.m)).size,
    nW2: recs.filter(r => r.w2).length,
    nW2threatGap8: recs.filter(r => r.w2threatGap8).length,
    nGap4violation: recs.filter(r => r.gap4violation).length,
    nPure: recs.filter(r => r.pure).length,
    sieveMs, scanMs: t1 - t0, wdMs: t2 - t1,
  };
  const tag = MBOUND === 1e12 ? '1e12' : String(MBOUND);
  fs.writeFileSync(__dirname + '/../outputs/famB-' + tag + '.jsonl', recs.map(r => JSON.stringify(r)).join('\n') + '\n');
  fs.writeFileSync(__dirname + '/../outputs/famB-' + tag + '-summary.json', JSON.stringify(summary, null, 1));
  console.log(JSON.stringify(summary));
}

function runFamA(KMAX) {
  const t0 = Date.now();
  const { marks, nPrimes, nMarks } = squareSieve('A', KMAX);
  const sieveMs = Date.now() - t0;
  const classes = famAScan(KMAX, MBOUND, marks);
  const t1 = Date.now();
  const recs = analyzeClasses(classes, MBOUND);
  const t2 = Date.now();
  const summary = {
    fam: 'A', KMAX, MBOUND, nPrimes1mod4: nPrimes, nMarks: nMarks,
    nParamClasses: classes.length,
    nClasses: recs.length,
    nUniqueM: new Set(recs.map(r => r.m)).size,
    nW2: recs.filter(r => r.w2).length,
    nW2threatGap8: recs.filter(r => r.w2threatGap8).length,
    nGap4violation: recs.filter(r => r.gap4violation).length,
    nPure: recs.filter(r => r.pure).length,
    sieveMs, scanMs: t1 - t0, wdMs: t2 - t1,
  };
  const tag = MBOUND === 1e12 ? '1e12' : String(MBOUND);
  fs.writeFileSync(__dirname + '/../outputs/famA-' + tag + '.jsonl', recs.map(r => JSON.stringify(r)).join('\n') + '\n');
  fs.writeFileSync(__dirname + '/../outputs/famA-' + tag + '-summary.json', JSON.stringify(summary, null, 1));
  console.log(JSON.stringify(summary));
}

if (mode === 'famB') {
  runFamB(Number(process.argv[4] || Math.floor(Math.sqrt(2 * MBOUND))));
} else if (mode === 'famA') {
  runFamA(Number(process.argv[4] || Math.floor(Math.sqrt(MBOUND / 8))));
} else if (mode === 'full') {
  runFamB(Math.floor(Math.sqrt(2 * MBOUND)));
  runFamA(Math.floor(Math.sqrt(MBOUND / 8)));
} else {
  throw new Error('unknown mode ' + mode);
}
}

module.exports = { bisqrt, getPrimes, factorize, sqrtNeg1, liftNeg1ToP2, squareSieve, sfFromMarks, pellM1, pellM4, repsOfM2, rungsOf, pointsOf, WD, WDbrute, famBScan, famAScan, analyzeClasses };
