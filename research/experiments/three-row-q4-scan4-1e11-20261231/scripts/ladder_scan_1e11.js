// ladder_scan.js — absence ladder for forced mult values <= 200 (3xM q=4 comp2)
// Kit: three-row-q4-absence-ladder-20261231 (fast lane 0510z, declared in commit 96580bad).
//
// Math background (K8268, K8269, K8270, K8272, K8274, K8277):
//   span s (losing position) -> n = s^2+8 = 2^a * prod p_i^f_i (p = 1 mod 8, split)
//                                        * prod q_j^{2g_j} (q = 3 mod 8, inert, even exp).
//   Primes 5,7 mod 8 never divide s^2+8 (QR: (-8/p) = -1), and s = 2 mod 4 forces
//   n/4 = (s/2)^2+2 = 3 mod 8, i.e. an inert prime to an odd power -> non-span.
//   mult(s) = (D - S)/2, D = prod (f_i+1), S = 1 iff all f_i even.
//   S=0 patterns: D = 2m (some f_i odd);  S=1 patterns: D = 2m+1 (all f_i even).
//   Forced mult m (no pattern with all f <= 5) has K_min^odd(m) = min over S=0
//   patterns of max f  >= 6.  scan_F(Smax) enumerates ALL s <= Smax with some
//   split p <= (Smax^2+8)^(1/F) and p^F | s^2+8 (Hensel progressions) — exhaustive
//   for spans with max split exponent >= F.  So "scan_F complete + no hit with
//   mult m" proves the S=0 side of m absent <= Smax.
//   S=1 spans: s=1 (n=9) or v2=3 and n = 8W^2 -> s = 4y with W^2 - 2y^2 = 1
//   (positive Pell, W_k + y_k sqrt2 = (3+2sqrt2)^k).  mult(s_k) = (D_k-1)/2 with
//   D_k = prod (2g+1) over W_k's 1-mod-8 exponents g.  K8274/K8277 table k<=60
//   (s_60 = 1.21e46) gives the S=1 side for free.
//
// D-cap: ladder targets mult <= 200 -> D = 2m or 2m+1 <= 401.  Candidates whose
//   partial D exceeds 401 are rejected (their mult is > 200, outside the ladder).
//
// Modes:
//   selftest            — validate factorSBig against the published search11 dump
//   pell60              — recompute/verify the Pell table (k<=60), emit pell60_table.json
//   classify2           — K_min^odd + S=1 patterns + Pell membership per forced mult <= 200
//   cands F Smax        — generate candidate file for scan_F @ Smax
//   run F Smax [sec]    — process next chunk (checkpointed), default 240s budget
//   finish F Smax       — gates + absence report for the scan
//
// All arithmetic on s and s^2+8 uses BigInt.  Trial division uses an exact
// Number limb decomposition of s (26-bit limbs; sums stay < 2^53).

'use strict';
const fs = require('fs');
const path = require('path');

// ---------------- Number utilities (copied verbatim from first_occurrence.js, K8270) ----------------
function powmod(b, e, m) {
  b %= m; let r = 1;
  while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e = Math.floor(e / 2); }
  return r;
}
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  if (p === 2) return a;
  if (powmod(a, (p - 1) / 2, p) !== 1) throw new Error('not a QR: ' + a + ' mod ' + p);
  if (p % 4 === 3) return powmod(a, (p + 1) / 4, p);
  let q = p - 1, e = 0;
  while (q % 2 === 0) { q /= 2; e++; }
  let z = 2;
  while (powmod(z, (p - 1) / 2, p) !== p - 1) z++;
  let y = powmod(z, q, p), x = powmod(a, (q + 1) / 2, p), w = powmod(a, q, p);
  let m = e;
  while (w !== 1) {
    let i = 0, t = w;
    while (t !== 1) { t = (t * t) % p; i++; }
    let yy = y;
    for (let j = 0; j < m - i - 1; j++) yy = (yy * yy) % p;
    x = (x * yy) % p; y = (yy * yy) % p; w = (w * y) % p; m = i;
  }
  return x;
}
function sievePrimes(B) {
  const comp = new Uint8Array(B + 1);
  const primes = [];
  for (let i = 2; i <= B; i++) {
    if (!comp[i]) { primes.push(i); for (let j = i * i; j <= B && j >= 0; j += i) comp[j] = 1; }
  }
  return primes;
}

// ---------------- BigInt utilities (copied verbatim from first_occurrence.js, K8270) ----------------
function bigPowmod(b, e, m) {
  b = ((b % m) + m) % m; let r = 1n;
  while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; }
  return r;
}
function bigInv(a, p) { return bigPowmod(a, p - 2n, p); }
function isqrtBig(n) {
  if (n < 2n) return n;
  // robust: Newton (quadratic) from a double-precision start, then a small bisection window.
  // (The published first_occurrence.js version linearly decrements, which hangs for n > ~1e50
  //  where the double start is off by ~1e12; identical results for all n.)
  let x = BigInt(Math.floor(Math.sqrt(Number(n))));
  if (x < 1n) x = 1n;
  for (let i = 0; i < 12; i++) { x = (x + n / x) >> 1n; if (x * x <= n) break; }
  let lo = x - 4n, hi = x + 4n;
  if (lo < 0n) lo = 0n;
  while (lo < hi) {
    const mid = (lo + hi + 1n) >> 1n;
    if (mid * mid <= n) lo = mid; else hi = mid - 1n;
  }
  return lo;
}
function isSquareBig(n) { if (n < 0n) return false; const r = isqrtBig(n); return r * r === n; }
function bigGcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; }
const MR_BASES = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n];
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n]) {
    if (n % p === 0n) return n === p;
  }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of MR_BASES) {
    let x = bigPowmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r - 1n; i++) { x = (x * x) % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
// Pollard-Brent rho with an iteration cap (returns null on cap -> caller discloses).
function pollardRhoCapped(n, maxIters) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  let iters = 0;
  for (let c = 1n; c < 200n; c++) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => ((v * v) % n + c) % n;
    let prod = 1n, count = 0;
    while (d === 1n) {
      for (let i = 0; i < 128; i++) {
        x = f(x); y = f(f(y));
        const diff = x > y ? x - y : y - x;
        if (diff === 0n) { d = bigGcd(prod, n); if (d === 1n) { c++; x = 2n; y = 2n; prod = 1n; count = 0; } break; }
        prod = (prod * diff) % n;
        if (++count === 64) { d = bigGcd(prod, n); prod = 1n; count = 0; }
        if (++iters > maxIters) return null;
      }
      if (d === 1n && count !== 0) { d = bigGcd(prod, n); prod = 1n; count = 0; }
    }
    if (d !== n) return d;
  }
  return null;
}
function factorBigCapped(m, maxIters) {
  const out = [];
  const stack = [m];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isPrimeBig(v)) { out.push(v); continue; }
    if (isSquareBig(v)) { const r = isqrtBig(v); stack.push(r, r); continue; }
    const d = pollardRhoCapped(v, maxIters);
    if (d === null) return null;
    stack.push(d, v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
// uncapped rho (same algorithm as pell46.js, K8274/K8277 published path) for the Pell table
function pollardRhoUncapped(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 200n; c++) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => ((v * v) % n + c) % n;
    let prod = 1n, count = 0;
    while (d === 1n) {
      for (let i = 0; i < 128; i++) {
        x = f(x); y = f(f(y));
        const diff = x > y ? x - y : y - x;
        if (diff === 0n) { d = bigGcd(prod, n); if (d === 1n) { c++; x = 2n; y = 2n; prod = 1n; count = 0; } break; }
        prod = (prod * diff) % n;
        if (++count === 64) { d = bigGcd(prod, n); prod = 1n; count = 0; }
      }
      if (d === 1n && count !== 0) { d = bigGcd(prod, n); prod = 1n; count = 0; }
    }
    if (d !== n) return d;
  }
  throw new Error('rho failed ' + n.toString());
}
function factorBigUncapped(m) {
  const out = [];
  const stack = [m];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isPrimeBig(v)) { out.push(v); continue; }
    if (isSquareBig(v)) { const r = isqrtBig(v); stack.push(r, r); continue; }
    const d = pollardRhoUncapped(v);
    stack.push(d, v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}

// ---------------- small primes and limb tables ----------------
const TRIAL_BOUND = 316300;
const ALL_SMALL = sievePrimes(TRIAL_BOUND);
// Only primes 1,3 mod 8 can divide s^2+8 (QR: (-8/p) = -1 for p = 5,7 mod 8).
const RES_SMALL = ALL_SMALL.filter(p => p % 8 === 1 || p % 8 === 3);
const SPLIT_SMALL = ALL_SMALL.filter(p => p % 8 === 1);
const POW26 = new Float64Array(RES_SMALL.length);
const POW52 = new Float64Array(RES_SMALL.length);
const POW78 = new Float64Array(RES_SMALL.length);
for (let i = 0; i < RES_SMALL.length; i++) {
  const p = RES_SMALL[i];
  POW26[i] = 67108864 % p;                    // 2^26 mod p (exact)
  POW52[i] = 4503599627370496 % p;            // 2^52 mod p (exact, 2^52 < 2^53)
  POW78[i] = Number((1n << 78n) % BigInt(p)); // 2^78 mod p
}
const M26 = (1n << 26n) - 1n;

// ---------------- Hensel root (copied verbatim from first_occurrence.js, K8270) ----------------
function henselRoot(p, k) {
  let r = BigInt(sqrtModP(((-8) % p + p) % p, p));
  let pj = BigInt(p);
  for (let j = 1; j < k; j++) {
    const num = (BigInt(-8) - r * r) / pj;
    const t = ((num % BigInt(p)) * bigInv((2n * r) % BigInt(p), BigInt(p))) % BigInt(p);
    r = r + t * pj;
    pj *= BigInt(p);
  }
  r = ((r % pj) + pj) % pj;
  return r;
}

// ---------------- factorization of n = s^2+8 for BigInt s ----------------
const RHO_CAP = 20000000; // 2e7 iterations per rho call; beyond -> unresolved

// returns {kind:'span', n, fac, mult, D, S} | {kind:'reject', reason, ...} | {kind:'unresolved', ...}
function factorSBig(sBig, Dcap) {
  if (sBig < 3n) return { kind: 'reject', reason: 's<3' };
  if (sBig % 2n === 1n) {
    // s odd: n odd, v2 = 0
    return factorSBigCore(sBig, 0n, Dcap);
  }
  if (sBig % 4n !== 0n) {
    // s = 2 mod 4: n/4 = (s/2)^2 + 2 = 3 mod 8 -> some inert prime to odd power -> non-span
    return { kind: 'reject', reason: 'v2' };
  }
  // s = 0 mod 4: v2(n) = 3 exactly (s^2 = 16u -> n = 8(2u+1))
  return factorSBigCore(sBig, 3n, Dcap);
}

function factorSBigCore(sBig, a, Dcap) {
  const n = sBig * sBig + 8n;
  const fac = [];
  let rem = n;
  if (a > 0n) { fac.push([2n, Number(a)]); rem = n >> a; }
  // limbs for exact Number trial division (s < 2^104; sums < 2^53)
  const L0 = Number(sBig & M26);
  const L1 = Number((sBig >> 26n) & M26);
  const L2 = Number((sBig >> 52n) & M26);
  const L3 = Number(sBig >> 78n);
  let D_partial = 1, allEven = true;
  for (let i = 0; i < RES_SMALL.length; i++) {
    const p = RES_SMALL[i];
    const t = (L3 * POW78[i] + L2 * POW52[i] + L1 * POW26[i] + L0) % p;
    if ((t * t + 8) % p !== 0) continue;
    const pb = BigInt(p);
    let e = 0;
    while (rem % pb === 0n) { rem /= pb; e++; }
    if (e === 0) throw new Error('integrity: p divides s^2+8 but not rem, s=' + sBig.toString());
    fac.push([pb, e]);
    if (p % 8 === 3) {
      if (e & 1) return { kind: 'reject', reason: 'inert', p, e };
    } else {
      D_partial *= (e + 1);
      if (D_partial > Dcap) return { kind: 'reject', reason: 'D', D_partial };
      if (e & 1) allEven = false;
    }
    if (rem === 1n) break;
  }
  if (rem > 1n) {
    const m8 = Number(rem & 7n);
    if (m8 === 3) return { kind: 'reject', reason: 'inert-big' }; // odd # of odd-exponent 3mod8 primes
    if (m8 === 5 || m8 === 7) throw new Error('integrity: cofactor 5,7 mod 8 impossible, s=' + sBig.toString());
    // m8 === 1: factor the cofactor
    const fr = factorBigCapped(rem, RHO_CAP);
    if (fr === null) return { kind: 'unresolved', stage: 'cofactor', rem: rem.toString(), s: sBig.toString() };
    for (const pb of fr) {
      let e = 0;
      while (rem % pb === 0n) { rem /= pb; e++; }
      fac.push([pb, e]);
      if (pb % 8n === 3n) {
        if (e & 1) return { kind: 'reject', reason: 'inert-big-prime', p: pb.toString(), e };
      } else {
        D_partial *= (e + 1);
        if (D_partial > Dcap) return { kind: 'reject', reason: 'D', D_partial };
        if (e & 1) allEven = false;
      }
    }
  }
  // verify product
  let prod = 1n;
  for (const [p, e] of fac) { let t = 1n; for (let j = 0; j < e; j++) t *= p; prod *= t; }
  if (prod !== n) throw new Error('factorization product mismatch, s=' + sBig.toString());
  // residue sanity
  for (const [p] of fac) {
    if (p === 2n) continue;
    const m8 = p % 8n;
    if (m8 !== 1n && m8 !== 3n) throw new Error('impossible prime ' + p.toString() + ' divides s^2+8, s=' + sBig.toString());
  }
  const D = D_partial;
  const S = allEven ? 1 : 0;
  const d2 = D - S;
  if (d2 % 2 !== 0) throw new Error('D-S odd, s=' + sBig.toString());
  return { kind: 'span', n, fac, mult: d2 / 2, D, S };
}

function fmtFac(fac) {
  return fac.map(([p, e]) => p.toString() + (e > 1 ? '^' + e : '')).join(' * ');
}

// ---------------- candidate generation ----------------
function pboundOf(F, SmaxBig) {
  const nMax = SmaxBig * SmaxBig + 8n;
  const ls = Math.log10(Number(SmaxBig));
  let est = Math.floor(Math.pow(10, (2 * ls) / F)) + 2;
  let p = Math.max(1, est);
  while (BigInt(p) ** BigInt(F) > nMax) p--;
  while (BigInt(p + 1) ** BigInt(F) <= nMax) p++;
  return p;
}

function genCandidates(F, SmaxBig) {
  const pb = pboundOf(F, SmaxBig);
  const plist = SPLIT_SMALL.filter(p => p <= pb);
  const raw = [];
  for (const p of plist) {
    const r = henselRoot(p, F);
    const pk = BigInt(p) ** BigInt(F);
    const bases = [r, pk - r];
    if (pk <= SmaxBig) {
      for (const b of bases) {
        for (let s = b; s <= SmaxBig; s += pk) if (s >= 3n) raw.push(s);
      }
    } else {
      for (const b of bases) if (b >= 3n && b <= SmaxBig) raw.push(b);
    }
  }
  raw.sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
  const cands = [];
  for (const c of raw) if (cands.length === 0 || cands[cands.length - 1] !== c) cands.push(c);
  return { pbound: pb, nPrimes: plist.length, rawCount: raw.length, cands };
}

// ---------------- achievability classification (copied verbatim from first_occurrence.js) ----------------
function is5Smooth(m) { let v = m; for (const p of [2, 3, 5]) while (v % p === 0) v /= p; return v === 1; }
function is35Power(m) { let v = m; while (v % 3 === 0) v /= 3; while (v % 5 === 0) v /= 5; return v === 1; }
function isAchievableF5(m) { return is5Smooth(2 * m) || is35Power(2 * m + 1); }
function patternsOf(m) {
  const pats = [];
  const enumFactorizations = (D, minFactor, acc) => {
    if (D === 1) { pats.push({ S: null, fs: acc.slice() }); return; }
    for (let f = minFactor; f <= D; f++) {
      if (D % f !== 0) continue;
      acc.push(f - 1);
      enumFactorizations(D / f, f, acc);
      acc.pop();
    }
  };
  enumFactorizations(2 * m, 2, []);
  const p0 = pats.splice(0);
  const enumOdd = (D, minFactor, acc) => {
    if (D === 1) { pats.push({ S: 1, fs: acc.slice() }); return; }
    for (let f = minFactor; f <= D; f += 2) {
      if (D % f !== 0) continue;
      acc.push(f - 1);
      enumOdd(D / f, f, acc);
      acc.pop();
    }
  };
  if (2 * m + 1 > 1) enumOdd(2 * m + 1, 3, []);
  return p0.concat(pats);
}

// ---------------- Pell table (k <= 60) ----------------
function pell60() {
  // (W_k, y_k) with W_k + y_k sqrt2 = (3+2sqrt2)^k; s_k = 4 y_k; n = s^2+8 = 8 W^2.
  let W = 1n, y = 0n; // k = 0
  const table = [];
  for (let k = 1; k <= 60; k++) {
    const Wn = 3n * W + 4n * y; // hmm: (W+y√2)(3+2√2) = (3W+4y) + (2W+3y)√2
    const yn = 2n * W + 3n * y;
    W = Wn; y = yn;
    const s = 4n * y;
    // identity check
    if (s * s + 8n !== 8n * W * W) throw new Error('Pell identity FAIL k=' + k);
    // factor W (primes of W are 1,3 mod 8 automatically: q|W -> q^2 | s^2+8, impossible for 5,7 mod 8)
    const fac = [];
    let rem = W;
    for (const p of RES_SMALL) {
      if (rem === 1n) break;
      const pb = BigInt(p);
      if (rem % pb === 0n) { let e = 0; while (rem % pb === 0n) { rem /= pb; e++; } fac.push([pb, e]); }
    }
    if (rem > 1n) {
      const fr = factorBigUncapped(rem);
      for (const pb of fr) { let e = 0; while (rem % pb === 0n) { rem /= pb; e++; } fac.push([pb, e]); }
    }
    let prod = 1n;
    for (const [p, e] of fac) { let t = 1n; for (let j = 0; j < e; j++) t *= p; prod *= t; }
    if (prod !== W) throw new Error('W factor product FAIL k=' + k);
    for (const [p] of fac) { const m8 = p % 8n; if (m8 !== 1n && m8 !== 3n) throw new Error('W_' + k + ' has 5,7mod8 prime (impossible)'); }
    const split = fac.filter(([p]) => p % 8n === 1n);
    let D = 1, maxg = 0;
    for (const [p, e] of split) { D *= (2 * e + 1); if (e > maxg) maxg = e; }
    table.push({
      k, s: s.toString(), W: W.toString(),
      split: split.map(([p, e]) => p.toString() + '^' + e),
      D, mult: (D - 1) / 2, maxf: 2 * maxg
    });
  }
  return table;
}

// ---------------- scan plan ----------------
// F -> Smax (declared in commit 96580bad).  F=6: published search6@1e13 (K8270+K8272).
const SCAN_PLAN = {
  10: 100000000000000000n,        // 1e17
  12: 10000000000000000000n,      // 1e19
  16: 100000000000000000000000n,  // 1e23
  18: 1000000000000000000000000n, // 1e24
  22: 10000000000000000000000000000n, // 1e28
  28: 10000000000000000000000000000n,
  30: 10000000000000000000000000000n,
  36: 10000000000000000000000000000n,
  40: 10000000000000000000000000000n,
  42: 10000000000000000000000000000n,
};

// ---------------- modes ----------------
const WORK = process.env.LADDER_WORK || '.';

function classify2(pellTable) {
  // mult -> min Pell s_k realizing it (S=1 side)
  const pellMult = new Map();
  for (const t of pellTable) {
    if (!pellMult.has(t.mult)) pellMult.set(t.mult, BigInt(t.s));
    else { const cur = pellMult.get(t.mult); const s = BigInt(t.s); if (s < cur) pellMult.set(t.mult, s); }
  }
  const found = new Map([
    [11, '2176072747695'], [14, '146335776'], [21, '14749565021'], [28, '1953632727'],
    [42, '158512925985'], [44, '4192066648144'], [56, '9098353151'], [63, '1065169016901'],
    [84, '90831182509'], [168, '8082200976753'],
    [17, '1364235543532185324760'], [22, '70399707668469'],
    [88, '20320017851736'], // search11@1e15 (K8270 kit): exhaustive for maxf>=10 <= 1e15
  ]);
  const rows = [];
  for (let m = 1; m <= 200; m++) {
    if (isAchievableF5(m)) continue;
    const pats = patternsOf(m);
    const s0 = pats.filter(p => p.S === null);
    const s1 = pats.filter(p => p.S === 1);
    let Kodd = Infinity, best0 = null;
    for (const p of s0) { const mx = Math.max(...p.fs); if (mx < Kodd) { Kodd = mx; best0 = p.fs.slice().sort((a, b) => a - b); } }
    let s1min = Infinity, best1 = null;
    for (const p of s1) { const mx = Math.max(...p.fs); if (mx < s1min) { s1min = mx; best1 = p.fs.slice().sort((a, b) => a - b); } }
    const isFound = found.has(m);
    rows.push({
      m, Kodd, best0, nS0: s0.length, nS1: s1.length, s1min, best1,
      pellS: pellMult.has(m) ? pellMult.get(m).toString() : null,
      found: isFound, foundS: found.get(m) || null
    });
  }
  return rows;
}

function trivialBound(F) {
  // any span with a split exponent >= F has 17^F <= s^2+8 -> s >= isqrt(17^F - 8)
  const t = 17n ** BigInt(F) - 8n;
  return isqrtBig(t) - 1n; // absent for s <= this
}

// ---------------- main ----------------
if (require.main === module) {
  const mode = process.argv[2];
  if (mode === 'selftest') {
    // validate factorSBig against the published search11 dump (205 rows, K8270 kit)
    const dump = fs.readFileSync(path.join(WORK, 'search11_dump.txt'), 'utf8').trim().split('\n').slice(1);
    let nSpan = 0, nRej = 0, nBad = 0;
    for (const line of dump) {
      const [sStr, multStr] = line.split('\t');
      const s = BigInt(sStr);
      const r = factorSBig(s, 401);
      if (Number(multStr) > 0) {
        nSpan++;
        if (r.kind !== 'span' || String(r.mult) !== multStr) { nBad++; console.log('MISMATCH span', sStr, 'expect mult', multStr, 'got', r.kind, r.kind === 'span' ? r.mult : JSON.stringify(r)); }
      } else {
        nRej++;
        if (r.kind !== 'reject') { nBad++; console.log('MISMATCH reject', sStr, 'got', r.kind); }
      }
    }
    // D-cap and v2 unit checks
    const dcapTest = factorSBig(2835852079465n, 401); // mult 224 span, D=448 > 401 -> reject 'D'
    const v2Test = factorSBig(6n, 401); // s=2 mod 4 -> reject v2
    const ok1 = dcapTest.kind === 'reject' && dcapTest.reason === 'D';
    const ok2 = v2Test.kind === 'reject' && v2Test.reason === 'v2';
    // known span re-derivation: 17@1364235543532185324760 (K8273) via factorSBig
    const big = factorSBig(1364235543532185324760n, 401);
    const ok3 = big.kind === 'span' && big.mult === 17 && big.D === 34 && big.S === 0;
    console.log(`selftest: dump spans=${nSpan} rejects=${nRej} mismatches=${nBad}`);
    console.log(`Dcap-reject(2835852079465)=${ok1 ? 'PASS' : 'FAIL'} v2-reject(6)=${ok2 ? 'PASS' : 'FAIL'} mult17-bigint=${ok3 ? 'PASS' : 'FAIL'}`);
    console.log(nBad === 0 && ok1 && ok2 && ok3 ? 'SELFTEST PASS' : 'SELFTEST FAIL');
  } else if (mode === 'pell60') {
    const t0 = Date.now();
    const table = pell60();
    // cross-check against the published pell46_report.json (K8274/K8277, 60 entries)
    let cross = 'NO-REPORT';
    const repPath = path.join(WORK, 'pell46_report.json');
    if (fs.existsSync(repPath)) {
      const rep = JSON.parse(fs.readFileSync(repPath, 'utf8'));
      let bad = 0;
      for (let i = 0; i < 60; i++) {
        const mine = table[i], pub = rep[i];
        if (mine.k !== pub.k || mine.s !== pub.s) { bad++; console.log('k/s mismatch', JSON.stringify(mine), JSON.stringify(pub)); continue; }
        const mineSplit = mine.split.slice().sort().join(',');
        const pubSplit = (pub.split || []).slice().sort().join(',');
        if (mineSplit !== pubSplit) { bad++; console.log('split mismatch k=' + mine.k, mineSplit, 'vs', pubSplit); }
      }
      cross = bad === 0 ? 'MATCH-60/60' : 'MISMATCH-' + bad;
    }
    fs.writeFileSync(path.join(WORK, 'pell60_table.json'), JSON.stringify(table, null, 1));
    const s60 = table[59].s;
    console.log(`pell60: 60 members, s_60=${s60} (${s60.length} digits), cross-vs-pell46: ${cross}, elapsed ${((Date.now() - t0) / 1000).toFixed(1)}s`);
    const mm = new Map();
    for (const t of table) { if (!mm.has(t.mult)) mm.set(t.mult, []); mm.get(t.mult).push('k' + t.k); }
    console.log('pell mults (k<=60): ' + [...mm.entries()].sort((a, b) => a[0] - b[0]).map(([mv, ks]) => mv + '@' + ks.join('+')).join('  '));
  } else if (mode === 'classify2') {
    const pellPath = path.join(WORK, 'pell60_table.json');
    if (!fs.existsSync(pellPath)) { console.error('run pell60 first'); process.exit(1); }
    const pellTable = JSON.parse(fs.readFileSync(pellPath, 'utf8'));
    const rows = classify2(pellTable);
    const pellMult = new Set(pellTable.map(t => t.mult));
    const lines = ['m\tK_min_odd\tbestS0\tnS0\tnS1\tS1maxf\tbestS1\tpell_mult?\tfound?'];
    for (const r of rows) {
      lines.push([r.m, r.Kodd, '{' + r.best0.join(',') + '}', r.nS0, r.nS1, r.s1min === Infinity ? '-' : r.s1min, r.best1 ? '{' + r.best1.join(',') + '}' : '-', pellMult.has(r.m) ? 'PELL' : '-', r.found ? 'FOUND@' + r.foundS : 'ladder'].join('\t'));
    }
    fs.writeFileSync(path.join(WORK, 'ladder_classify2.txt'), lines.join('\n') + '\n');
    // distribution of K_min^odd over ladder mults
    const ladder = rows.filter(r => !r.found);
    const dist = new Map();
    for (const r of ladder) dist.set(r.Kodd, (dist.get(r.Kodd) || 0) + 1);
    console.log('forced mults <= 200: ' + rows.length + ' (ladder ' + ladder.length + ', found ' + (rows.length - ladder.length) + ')');
    console.log('K_min^odd distribution (ladder): ' + [...dist.entries()].sort((a, b) => a[0] - b[0]).map(([k, c]) => k + ':' + c).join(' '));
    const inPell = ladder.filter(r => pellMult.has(r.m));
    console.log('ladder mults realized by Pell k<=60: ' + (inPell.map(r => r.m + '@' + r.pellS).join(', ') || 'none'));
    // scan plan coverage
    for (const [F, Smax] of Object.entries(SCAN_PLAN)) {
      const ms = ladder.filter(r => r.Kodd === Number(F));
      console.log(`scan_${F}@${Smax} covers ${ms.length} ladder mults: ${ms.map(r => r.m).join(',')}`);
    }
    const bigF = ladder.filter(r => r.Kodd >= 46);
    for (const r of bigF) console.log(`  trivial-only m=${r.m} F=${r.Kodd} bound=${trivialBound(r.Kodd)}`);
  } else if (mode === 'cands') {
    const F = parseInt(process.argv[3]);
    const Smax = BigInt(process.argv[4]);
    const t0 = Date.now();
    const { pbound, nPrimes, rawCount, cands } = genCandidates(F, Smax);
    const f = path.join(WORK, `cand_${F}_${Smax}.txt`);
    fs.writeFileSync(f, cands.map(c => c.toString()).join('\n') + '\n');
    fs.writeFileSync(path.join(WORK, `cand_${F}_${Smax}.meta.json`), JSON.stringify({ F, Smax: Smax.toString(), pbound, nPrimes, rawCount, count: cands.length, genMs: Date.now() - t0 }, null, 1));
    console.log(`scan_${F}@${Smax}: pbound=${pbound} primes=${nPrimes} raw=${rawCount} dedup=${cands.length} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  } else if (mode === 'run') {
    const F = parseInt(process.argv[3]);
    const Smax = BigInt(process.argv[4]);
    const budget = parseFloat(process.argv[5] || '240') * 1000;
    const candFile = path.join(WORK, `cand_${F}_${Smax}.txt`);
    if (!fs.existsSync(candFile)) { console.error('no candidate file; run cands first'); process.exit(1); }
    const candTxt = fs.readFileSync(candFile, 'utf8').trim();
    const cands = candTxt ? candTxt.split('\n').map(BigInt) : [];
    const ckptFile = path.join(WORK, `ckpt_${F}_${Smax}.json`);
    let ck = { pos: 0, counts: { span: 0, rejV2: 0, rejInert: 0, rejD: 0, unresolved: 0 } };
    if (fs.existsSync(ckptFile)) ck = JSON.parse(fs.readFileSync(ckptFile, 'utf8'));
    const hitsFile = path.join(WORK, `hits_${F}_${Smax}.txt`);
    const unresFile = path.join(WORK, `unres_${F}_${Smax}.txt`);
    if (ck.pos === 0 && !fs.existsSync(hitsFile)) fs.writeFileSync(hitsFile, 's\tmult\tD\tS\tfactorization\n');
    const t0 = Date.now();
    let pos = ck.pos;
    for (; pos < cands.length; pos++) {
      if (Date.now() - t0 > budget) break;
      const s = cands[pos];
      const r = factorSBig(s, 401);
      if (r.kind === 'span') {
        ck.counts.span++;
        fs.appendFileSync(hitsFile, `${s}\t${r.mult}\t${r.D}\t${r.S}\t${fmtFac(r.fac)}\n`);
      } else if (r.kind === 'reject') {
        if (r.reason === 'v2') ck.counts.rejV2++;
        else if (r.reason === 'D') ck.counts.rejD++;
        else ck.counts.rejInert++;
      } else {
        ck.counts.unresolved++;
        fs.appendFileSync(unresFile, JSON.stringify(r) + '\n');
      }
    }
    ck.pos = pos;
    fs.writeFileSync(ckptFile, JSON.stringify(ck));
    const done = pos >= cands.length;
    console.log(`scan_${F}@${Smax}: pos=${pos}/${cands.length} ${done ? 'DONE' : 'checkpoint'} counts=${JSON.stringify(ck.counts)} chunkMs=${Date.now() - t0}`);
  } else if (mode === 'finish') {
    const F = parseInt(process.argv[3]);
    const Smax = BigInt(process.argv[4]);
    const meta = JSON.parse(fs.readFileSync(path.join(WORK, `cand_${F}_${Smax}.meta.json`), 'utf8'));
    const ck = JSON.parse(fs.readFileSync(path.join(WORK, `ckpt_${F}_${Smax}.json`), 'utf8'));
    const hits = fs.readFileSync(path.join(WORK, `hits_${F}_${Smax}.txt`), 'utf8').trim().split('\n').slice(1)
      .map(l => { const [s, mult, D, S, fac] = l.split('\t'); return { s: BigInt(s), mult: Number(mult), D: Number(D), S: Number(S), fac }; });
    let nUnres = 0;
    const unresFile = path.join(WORK, `unres_${F}_${Smax}.txt`);
    if (fs.existsSync(unresFile)) nUnres = fs.readFileSync(unresFile, 'utf8').trim().split('\n').filter(x => x).length;
    const complete = ck.pos >= meta.count && nUnres === 0;
    // ---- gates ----
    const gates = [];
    const hitSet = new Map(hits.map(h => [h.s.toString(), h]));
    // G1: search11 dump reproduction (spans <= 1e15 with maxf >= F)
    const dumpPath = path.join(WORK, 'search11_dump.txt');
    if (fs.existsSync(dumpPath)) {
      const dump = fs.readFileSync(dumpPath, 'utf8').trim().split('\n').slice(1).map(l => {
        const [s, mult, D, S, fac] = l.split('\t');
        // max split exponent from factorization
        let maxf = 0;
        for (const t of fac.split(' * ')) {
          const m = t.match(/^(\d+)\^(\d+)$/);
          const p = BigInt(m ? m[1] : t);
          const e = m ? Number(m[2]) : 1;
          if (p !== 2n && p % 8n === 1n && e > maxf) maxf = e;
        }
        return { s, mult: Number(mult), maxf };
      }).filter(r => r.mult > 0);
      const need = dump.filter(r => r.maxf >= F && BigInt(r.s) <= Smax);
      let miss = 0, bad = 0;
      for (const r of need) {
        const h = hitSet.get(r.s);
        if (!h) { miss++; if (miss <= 5) console.log('  G1 MISS', r.s, 'mult', r.mult); }
        else if (h.mult !== r.mult) { bad++; console.log('  G1 MULT MISMATCH', r.s, h.mult, 'vs', r.mult); }
      }
      gates.push({ gate: 'G1-search11-reproduction', need: need.length, miss, bad, pass: miss === 0 && bad === 0 });
    }
    // G2: known first occurrences with maxf >= F, s <= Smax
    const known = [
      [2176072747695n, 11, 10], [4192066648144n, 44, 10], [70399707668469n, 22, 10],
      [385214913833005n, 12, 11], [316671121217739n, 24, 11], [453758706448271n, 48, 11],
      [20320017851736n, 88, 10], [1364235543532185324760n, 17, 16],
    ];
    {
      let miss = 0;
      for (const [s, m, mf] of known) {
        if (mf >= F && s <= Smax) {
          const h = hitSet.get(s.toString());
          if (!h || h.mult !== m) { miss++; console.log('  G2 MISS', s.toString(), m); }
        }
      }
      gates.push({ gate: 'G2-known-first-occurrences', miss, pass: miss === 0 });
    }
    // G3: negative controls (maxf = 6 spans must NOT appear for F >= 7)
    {
      const neg = [146335776n, 14749565021n, 1953632727n, 158512925985n, 9098353151n, 1065169016901n, 90831182509n, 8082200976753n];
      let bad = 0;
      if (F >= 7) for (const s of neg) if (hitSet.has(s.toString())) { bad++; console.log('  G3 FALSE POSITIVE', s.toString()); }
      gates.push({ gate: 'G3-negative-maxf6', bad, pass: bad === 0 });
    }
    // G4: Pell members with s <= Smax, maxf >= F, D <= 401 must appear
    {
      const pellPath = path.join(WORK, 'pell60_table.json');
      let miss = 0, n = 0;
      if (fs.existsSync(pellPath)) {
        const table = JSON.parse(fs.readFileSync(pellPath, 'utf8'));
        for (const t of table) {
          if (BigInt(t.s) <= Smax && t.maxf >= F && t.D <= 401) {
            n++;
            const h = hitSet.get(t.s);
            if (!h || Number(h.mult) !== t.mult) { miss++; console.log('  G4 PELL MISS k=' + t.k, t.s, 'mult', t.mult); }
          }
        }
      }
      gates.push({ gate: 'G4-pell-members', need: n, miss, pass: miss === 0 });
    }
    // report
    const hist = new Map();
    for (const h of hits) hist.set(h.mult, (hist.get(h.mult) || 0) + 1);
    const lines = [];
    lines.push(`[scan_${F}] Smax=${Smax} pbound=${meta.pbound} primes=${meta.nPrimes} candidates=${meta.count}`);
    lines.push(`processed=${ck.pos}/${meta.count} complete=${complete} unresolved=${nUnres}`);
    lines.push(`counts: ${JSON.stringify(ck.counts)}`);
    lines.push(`span mult histogram: ` + [...hist.entries()].sort((a, b) => a[0] - b[0]).map(([m, c]) => m + ':' + c).join(' '));
    for (const g of gates) lines.push(`gate ${g.gate}: ${JSON.stringify(g)} ${g.pass ? 'PASS' : 'FAIL'}`);
    const allGates = gates.every(g => g.pass);
    lines.push(`gates: ${allGates ? 'ALL PASS' : 'FAIL'}`);
    fs.writeFileSync(path.join(WORK, `report_${F}_${Smax}.txt`), lines.join('\n') + '\n');
    console.log(lines.join('\n'));
  } else {
    console.log('usage: ladder_scan.js selftest | pell60 | classify2 | cands F Smax | run F Smax [sec] | finish F Smax');
  }
}
module.exports = { factorSBig, pell60, classify2, genCandidates, trivialBound, patternsOf, isAchievableF5, SCAN_PLAN };
