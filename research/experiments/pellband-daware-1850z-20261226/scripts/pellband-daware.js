#!/usr/bin/env node
// pellband-daware.js — d-aware famBand enumeration for Q = p^2 band members.
//
// K3472 open (3): the 1740Z divisor-cap skips (j = 28, 30; N = k*p^2 has
// 201,553,920 / 134,369,280 divisors > DIV_CAP) and the tail members
// j = 31..46 (p-composite, D-class census not yet run) need an
// enumeration that does not materialize all divisors of N.
//
// Method (d-aware): every divisor F of N = k*p^2 decomposes UNIQUELY as
// F = c*d with c | k (k-part) and d | p^2 (p^2-part), because
// gcd(k, p) = 1 (p | k together with p^2 = 2k^2-2k+1 would force p | 1).
// v2(F) = v2(c) since p is odd.  The famBand window
//   F >= 2k, F^2 < N, 1 <= v2(F) <= v2(k)-1, gcd(F-1, h) = 1
// is imposed as: loop over the sorted divisors c of k with the exponent
// of 2 restricted to [1, v2(k)-1]; per c, d ranges over the sorted
// divisors of p^2 inside [ceil(2k/c), floor(SQ/c)] where SQ = isqrt(N-1);
// the gcd(c*d-1, h) = 1 test uses h's prime factors found by trial
// division below 10^6 as a modular residue filter (exact rejections),
// and each surviving pair gets one authoritative BigInt gcd against the
// cofactor C = h / (small part).  This is exact, not heuristic.
//
// The per-candidate verification block (identities, boost product,
// danger census for p-prime members, K3470 theorem-8 D-class census for
// p-composite members, exact R below RATIO_CAP) is copied verbatim from
// the published pellband-check.js, with d additionally re-derived from F
// by p-prime stripping and checked against the enumeration parameter
// (so the verification stays independent of the enumeration logic), and
// with the window bounds (F >= 2k, F^2 < N, v2 range) re-checked per
// candidate.
//
// Modes:
//   census JSTART JEND OUT.json [FACTOR_BUDGET_MS [CLO CHI SLICE_OUT.jsonl]]
//       d-aware enumeration + verification for members j = JSTART..JEND.
//       If CLO/CHI are given, only c in [CLO, CHI] is enumerated and each
//       verified record is appended to SLICE_OUT (JSONL) for independent
//       slice verification.
//   regress JSTART JEND OUT.json [FACTOR_BUDGET_MS]
//       for each member: published generic enumeration (all divisors of
//       N, DIV_CAP applies) vs d-aware; full sorted F-set equality,
//       field-by-field record equality for every candidate, and
//       independent aggregate counters on both sides.
//   slice JSTART JEND STATE.json [BUDGET_MS [DUMP.jsonl]]
//       checkpointed census: member state (factorizations cached) is
//       written to STATE.json after every c-decade [10^e, 10^(e+1)),
//       so repeated calls resume where the previous call stopped.
//       DUMP_DECADES="e1,e2" additionally dumps the smallest-50 records
//       of the given decades to DUMP.jsonl.
//       NOTE: argv[6] serves as both the per-member FACTOR_BUDGET_MS and
//       the overall BUDGET_MS of the call.
//
// 11x11 empty board UNKNOWN; verdicts NOT consumed; adoption-pending.
'use strict';
const { factorBig, gcdBig, millerRabin } = require('./lib-extra.js');
const fs = require('fs');
const crypto = require('crypto');

const MODE = process.argv[2];
const JSTART = parseInt(process.argv[3]);
const JEND = parseInt(process.argv[4]);
const OUT = process.argv[5];
const FACTOR_BUDGET_MS = parseInt(process.argv[6] || '300000');
const CLO = process.argv[7] ? BigInt(process.argv[7]) : null; // census slice lower bound on c (inclusive)
const CHI = process.argv[8] ? BigInt(process.argv[8]) : null; // census slice upper bound on c (inclusive)
const SLICE_OUT = process.argv[9] || null;
if (!MODE || !JSTART || !JEND || !OUT) {
  console.error('usage: node pellband-daware.js census|regress JSTART JEND OUT.json [FACTOR_BUDGET_MS [CLO CHI SLICE_OUT]]');
  console.error('       node pellband-daware.js slice   JSTART JEND STATE.json [BUDGET_MS [DUMP.jsonl]]');
  process.exit(1);
}

const MR_DET = 3317044064679887385961981n; // deterministic MR bound (12 bases)
const EXTRA_BASES = [41n, 43n, 47n, 53n, 59n, 61n, 67n, 71n, 73n, 79n, 83n, 89n, 97n, 101n, 103n, 107n];
const RATIO_CAP = 10n ** 26n;
const DIV_CAP = 3000000;

// ---- primes below 10^6 (for the h small-factor split) ----------------------
function sievePrimes(lim) {
  const s = new Uint8Array(lim + 1);
  const ps = [];
  for (let i = 2; i <= lim; i++) {
    if (!s[i]) { ps.push(i); for (let k = i * i; k <= lim; k += i) s[k] = 1; }
  }
  return ps;
}
const SIEVE6 = sievePrimes(1000000);

// ---- budgeted factoring (verbatim from pellband-check.js) -------------------
class FactorTimeout extends Error {}
class TooManyDivisors extends Error {}
let factorDeadline = Infinity;
function pollardBrentBudgeted(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  let seed = 1n;
  while (true) {
    let y = 2n, x, c = seed, m = 128n, g = 1n, r = 1n, q = 1n, ys;
    while (g === 1n) {
      x = y;
      for (let i = 0n; i < r; i++) y = (y * y + c) % n;
      for (let i = 0n, j = 0n; j < r && g === 1n;) {
        ys = y;
        const lim = m < r - j ? m : r - j;
        for (i = 0n; i < lim; i++) { y = (y * y + c) % n; q = q * (x - y < 0n ? y - x : x - y) % n; }
        g = gcdBig(q, n);
        j += m;
      }
      r <<= 1n;
      if (Date.now() > factorDeadline) throw new FactorTimeout('rho deadline');
    }
    if (g === n) { g = 1n; y = ys; while (g === 1n) { y = (y * y + c) % n; g = gcdBig((x - y < 0n ? y - x : x - y), n); } }
    if (g !== n) return g;
    seed++;
  }
}
function factorBigBudgeted(n) {
  const n0 = n;
  const f = new Map();
  const push = (p, e) => f.set(p, (f.get(p) || 0) + e);
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n]) { while (n % p === 0n) { push(p, 1); n /= p; } }
  const stack = n > 1n ? [n] : [];
  while (stack.length) {
    const v = stack.pop();
    if (v === 1n) continue;
    if (millerRabin(v)) { push(v, 1); continue; }
    const g = pollardBrentBudgeted(v);
    stack.push(g, v / g);
  }
  let prod = 1n; for (const [p, e] of f) prod *= p ** BigInt(e);
  if (prod !== n0) throw new Error('factorBig mismatch ' + n0);
  return f;
}

function isPrimeBig(n) {
  if (n < 2n) return { prime: false, det: true };
  const r = millerRabin(n); // 12 bases
  if (!r) return { prime: false, det: true }; // composite verdict is always certain
  if (n < MR_DET) return { prime: true, det: true };
  for (const a of EXTRA_BASES) {
    let d = n - 1n, s = 0n;
    while (d % 2n === 0n) { d /= 2n; s++; }
    let x = 1n, e = d, base = a % n;
    while (e > 0n) { if (e & 1n) x = x * base % n; base = base * base % n; e >>= 1n; }
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 1n; i < s; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return { prime: false, det: true };
  }
  return { prime: true, det: false };
}
function isqrtN(n) {
  if (n < 0n) return -1n;
  if (n < 2n) return n;
  let x = n, y = (n + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}
function icbrtN(n) {
  if (n < 2n) return n;
  let x = 1n << (BigInt(n.toString(2).length) / 3n + 1n);
  while (true) {
    const y = (2n * x + n / (x * x)) / 3n;
    if (y >= x) break;
    x = y;
  }
  return x;
}
function isSqOfPrime(n) {
  if (n < 4n) return false;
  const s = isqrtN(n);
  if (s * s !== n) return false;
  return isPrimeBig(s).prime;
}

// ---- divisors from a factorization map (verbatim from pellband-check.js) ----
function divisors(fac) {
  let cnt = 1;
  for (const e of fac.values()) cnt *= Number(e) + 1;
  if (cnt > DIV_CAP) throw new TooManyDivisors('divisor count ' + cnt);
  const ps = [...fac.entries()];
  const out = [];
  (function rec(i, d) {
    if (i === ps.length) { out.push(d); return; }
    const [p, e] = ps[i];
    for (let j = 0; j <= e; j++) rec(i + 1, d * p ** BigInt(j));
  })(0, 1n);
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}

// ---- generic famBand candidate enumeration (verbatim from pellband-check.js)
function famBandMember(h, k, facK, p, facP) {
  const Q = p * p;
  const N = k * Q;
  const facN = new Map(facK);
  for (const [pr, e] of facP) facN.set(pr, (facN.get(pr) || 0n) + 2n * BigInt(e));
  let v2k = 0n, kk = k;
  while (kk % 2n === 0n) { kk /= 2n; v2k++; }
  const out = [];
  const divsN = divisors(facN);
  for (const F of divsN) {
    if (F < 2n * k) continue;
    if (F * F >= N) continue;
    let v2F = 0n, ff = F;
    while (ff % 2n === 0n) { v2F++; ff /= 2n; }
    if (v2F < 1n || v2F > v2k - 1n) continue;
    if (gcdBig(F - 1n, BigInt(h)) !== 1n) continue;
    const G = N / F;
    out.push({ F, G, t: F - k, b: G - k });
  }
  return out;
}

// ---- exact R(M) (verbatim from pellband-check.js) ---------------------------
function exactR(facQ, facQ0, facQ1) {
  const m = new Map();
  const add = (fac, w) => { for (const [pr, e] of fac) m.set(pr, (m.get(pr) || 0n) + w * BigInt(e)); };
  add(facQ, 1n); add(facQ0, 1n); add(facQ1, 1n);
  let R = 1n;
  for (const e of m.values()) R *= e + 1n;
  return R;
}

// ---- band member list (Pell recurrence, exhaustive) -------------------------
function memberList(jMax) {
  const out = [];
  let xx = 7n, yy = 5n; // (1+sqrt(2))^3, first band member
  for (let j = 1; j <= jMax; j++) {
    out.push({ j, h: (xx - 1n) / 2n, p: yy });
    const nx = 17n * xx + 24n * yy, ny = 12n * xx + 17n * yy;
    xx = nx; yy = ny;
  }
  return out;
}

// ---- h small-prime split (trial division below 10^6) ------------------------
function hSmallSplit(h) {
  const small = [];
  let cof = h;
  for (const pr of SIEVE6) {
    if (cof === 1n) break;
    const P = BigInt(pr);
    if (cof % P === 0n) { small.push(pr); while (cof % P === 0n) cof /= P; }
  }
  return { small, cof };
}

// ---- d-aware enumeration -----------------------------------------------------
// Enumerates F = c*d, c | k in [cLo, cHi], d | p^2, window-exact, and calls
// cb(F, c, d) for every famBand candidate. Returns {pairChecks, gcdChecks}.
function dawareEnumerate(h, k, facK, p, facP, hSmallPrimes, hCof, cb, cLo, cHi) {
  const Q = p * p;
  const N = k * Q;
  const SQ = isqrtN(N - 1n); // F^2 < N  <=>  F <= SQ
  let v2k = 0n, kk = k;
  while (kk % 2n === 0n) { kk /= 2n; v2k++; }
  const facQ = new Map([...facP].map(([pr, e]) => [pr, 2n * BigInt(e)]));
  const dvs = divisors(facQ); // sorted divisors of p^2
  const dmax = dvs[dvs.length - 1]; // == p^2
  const cs = divisors(facK); // sorted divisors of k
  const lo = cLo ? cLo : 2n;
  const hi = cHi ? cHi : SQ;
  const cMinAny = (2n * k + dmax - 1n) / dmax; // c*p^2 >= 2k needed for any pair
  const hsp = hSmallPrimes.map(BigInt);
  const lowerBound = (v) => {
    let a = 0, b = dvs.length;
    while (a < b) { const mid = (a + b) >> 1; if (dvs[mid] < v) a = mid + 1; else b = mid; }
    return a;
  };
  let pairChecks = 0, gcdChecks = 0;
  for (const c of cs) {
    if (c < lo) continue;
    if (c > hi || c > SQ) break;
    if (c < 2n) continue;
    if (c < cMinAny) continue;
    let v2c = 0n, cc = c;
    while (cc % 2n === 0n) { v2c++; cc /= 2n; }
    if (v2c < 1n || v2c > v2k - 1n) continue;
    const dLo = (2n * k + c - 1n) / c; // ceil(2k/c)
    const dHi = SQ / c; // floor(SQ/c); d <= p^2 automatic (dvs entries)
    let i = lowerBound(dLo);
    for (; i < dvs.length; i++) {
      const d = dvs[i];
      if (d > dHi) break;
      const F = c * d;
      pairChecks++;
      // exact modular filter: no small prime of h may divide F-1
      let bad = false;
      for (const s of hsp) { if ((F - 1n) % s === 0n) { bad = true; break; } }
      if (bad) continue;
      gcdChecks++;
      if (gcdBig(F - 1n, hCof) !== 1n) continue;
      cb(F, c, d);
    }
  }
  return { pairChecks, gcdChecks };
}

// ---- per-candidate verification (pellband-check.js block + d re-derivation) -
function verifyCandidate(h, k, facP, pPrime, cd, c, d, stm) {
  const { F, G, t, b } = cd;
  const p = stm.p, Q = stm.Q, N = stm.N;
  const viol = (tag) => { stm.summary.viol[tag] = (stm.summary.viol[tag] || 0) + 1; };
  // window re-checks (exact, independent of the enumeration)
  if (F < 2n * k) viol('F<2k');
  if (F * F >= N) viol('F2>=N');
  let v2F = 0n, ff = F;
  while (ff % 2n === 0n) { v2F++; ff /= 2n; }
  if (v2F < 1n || v2F > stm.v2k - 1n) viol('v2F-range');
  // d re-derivation from F by p-prime stripping (independent of enumeration)
  let d2 = 1n;
  for (const [pr] of facP) { let phi = 0n, fx = F; while (fx % pr === 0n) { fx /= pr; phi++; } d2 *= pr ** phi; }
  if (d2 !== d) viol('d-mismatch');
  if (F / d2 !== c) viol('c-mismatch');
  // ---- verbatim identity block from pellband-check.js ----
  const u = t * t + h * h;
  const v = b * b + h * h;
  const M = u * v;
  if (F !== c * d) viol('F!=cd');
  if (k % c !== 0n) viol('c!|k');
  if (Q % d !== 0n) viol('d!|Q');
  if (gcdBig(c, d) !== 1n) viol('gcd(c,d)>1');
  const q0 = c * c * d - 2n * k * c + Q / d;
  const q1 = (k / c) * (k / c) * (Q / d) - 2n * k * (k / c) + d;
  if (u !== d * q0) viol('u!=d*q0');
  if (v !== (Q / d) * q1) viol('v!=(Q/d)*q1');
  if (M !== Q * q0 * q1) viol('M!=Q*q0*q1');
  if (q0 < 2n) viol('q0<2');
  if (q1 < 2n) viol('q1<2');

  const rec = { F: F.toString(), c: c.toString(), d: d.toString(), t: t.toString(), b: b.toString(), q0: q0.toString(), q1: q1.toString() };

  // boost product B (exact rational as bNum/bDen)
  let bNum = 1n, bDen = 1n;
  for (const [pr, e] of facP) {
    let j0 = 0n, x0 = q0; while (x0 % pr === 0n) { x0 /= pr; j0++; }
    let j1 = 0n, x1 = q1; while (x1 % pr === 0n) { x1 /= pr; j1++; }
    bNum *= 2n * BigInt(e) + j0 + j1 + 1n;
    bDen *= 2n * BigInt(e) + 1n;
  }

  if (pPrime) {
    // ---- in-band universal structure (BAND-*) ----
    if (d !== p) viol('bandforce-d!=p');
    const m = k / c;
    if (F !== c * p) viol('F!=cp');
    if (G !== m * p) viol('G!=mp');
    if (t !== c * (p - m)) viol('t!=c(p-m)');
    if (b !== m * (p - c)) viol('b!=m(p-c)');
    if (q0 !== c * c * (p - 2n * m) + p) viol('q0-formula');
    if (q1 !== m * m * (p - 2n * c) + p) viol('q1-formula');
    if (u % p !== 0n || (u / p) % p === 0n) viol('v_p(u)!=1');
    if (v % p !== 0n || (v / p) % p === 0n) viol('v_p(v)!=1');
    if (M % (p * p) !== 0n || (M / (p * p)) % p === 0n) viol('v_p(M)!=2');
    if (bNum !== bDen) viol('B!=1');
    if (gcdBig(u, v) % p !== 0n) viol('p!|g');
    if (q0 % p === 0n || q1 % p === 0n) viol('p|q0q1');
    if (q0 === q1) viol('q0=q1');
    if (q0 % 4n !== 1n || q1 % 4n !== 1n) viol('q0q1!~1mod4');
    // ---- danger forms (exact, no factorization needed) ----
    const P0 = isPrimeBig(q0), P1 = isPrimeBig(q1);
    stm.mem.q0prime = (stm.mem.q0prime || 0) + (P0.prime ? 1 : 0);
    stm.mem.q1prime = (stm.mem.q1prime || 0) + (P1.prime ? 1 : 0);
    stm.mem.primeDet = (stm.mem.primeDet !== false) && P0.det && P1.det;
    let danger = null;
    if (P0.prime && P1.prime) danger = q0 === q1 ? 'q0=q1prime' : 'qq-prime';
    else if (P0.prime && q1 === q0 * q0) danger = 'q-qsq';
    else if (P1.prime && q0 === q1 * q1) danger = 'qsq-q';
    else if (P0.prime && q1 === q0 * q0 * q0) danger = 'q-qcu';
    else if (P1.prime && q0 === q1 * q1 * q1) danger = 'qcu-q';
    if (danger) {
      stm.mem.dangers = (stm.mem.dangers || 0) + 1;
      if (!stm.mem.dangerCases) stm.mem.dangerCases = [];
      if (stm.mem.dangerCases.length < 40) stm.mem.dangerCases.push({ h: h.toString(), F: F.toString(), q0: q0.toString(), q1: q1.toString(), danger, detPrime: P0.det && P1.det });
    }
    rec.danger = danger;
    // exact X / R when factorable
    if (q0 < RATIO_CAP && q1 < RATIO_CAP) {
      const f0 = factorBig(q0), f1 = factorBig(q1);
      let X = 1n;
      const primes = new Set([...f0.keys(), ...f1.keys()]);
      for (const q of primes) {
        if (f0.has(q) || f1.has(q)) X *= (BigInt(f0.get(q) || 0) + BigInt(f1.get(q) || 0)) + 1n;
      }
      const R = 3n * X;
      rec.X = X.toString(); rec.R = R.toString(); rec.exact = true;
      stm.mem.exactRok = (stm.mem.exactRok || 0) + 1;
      if (X < 4n) viol('X<4');
      if (R < 16n) viol('R<16-exact');
      for (const q of primes) if (q % 4n !== 1n) viol('inert');
    }
  } else {
    // ---- p composite: D-class census (K3470 theorem 8) ----
    let r0 = q0, r1 = q1;
    for (const [pr] of facP) { while (r0 % pr === 0n) r0 /= pr; while (r1 % pr === 0n) r1 /= pr; }
    rec.r0 = r0.toString(); rec.r1 = r1.toString();
    rec.B = bNum.toString() + '/' + bDen.toString();
    let Dhit = null;
    if (r0 === 1n && r1 === 1n && bNum < 4n * bDen) Dhit = 'D1';
    else if (r0 === 1n && r1 > 1n && isPrimeBig(r1).prime && bNum < 2n * bDen) Dhit = 'D2u';
    else if (r1 === 1n && r0 > 1n && isPrimeBig(r0).prime && bNum < 2n * bDen) Dhit = 'D2v';
    else if (r0 === 1n && r1 > 1n && isSqOfPrime(r1) && 3n * bNum < 4n * bDen) Dhit = 'D3x02';
    else if (r1 === 1n && r0 > 1n && isSqOfPrime(r0) && 3n * bNum < 4n * bDen) Dhit = 'D3x20';
    else if (r0 === r1 && r0 > 1n && isPrimeBig(r0).prime && 3n * bNum < 4n * bDen) Dhit = 'D3x11';
    if (Dhit) {
      stm.mem.DclassHits = (stm.mem.DclassHits || 0) + 1;
      if (!stm.mem.DclassCases) stm.mem.DclassCases = [];
      if (stm.mem.DclassCases.length < 40) stm.mem.DclassCases.push({ h: h.toString(), F: F.toString(), Dhit, B: rec.B });
    }
    rec.Dhit = Dhit;
    // exact R when factorable
    if (q0 < RATIO_CAP && q1 < RATIO_CAP) {
      const R = exactR(stm.facQ, factorBig(q0), factorBig(q1));
      rec.R = R.toString(); rec.exact = true;
      stm.mem.exactRok = (stm.mem.exactRok || 0) + 1;
      if (R < 16n) viol('R<16-exact');
      if (R * bDen < stm.RQ * bNum * 4n) viol('R<4RQ-exact');
    }
  }
  stm.mem.candCount = (stm.mem.candCount || 0) + 1;
  if (rec.exact) {
    stm.mem.exactCount = (stm.mem.exactCount || 0) + 1;
    if (stm.mem.minR === undefined || BigInt(rec.R) < BigInt(stm.mem.minR)) stm.mem.minR = rec.R;
  }
  return rec;
}

// ---- slice mode helpers -------------------------------------------------------
function parseFac(s) {
  const fac = new Map();
  for (const part of s.split('*')) {
    const [p, e] = part.split('^');
    fac.set(BigInt(p), parseInt(e || '1'));
  }
  return fac;
}

function mergeAgg(dst, src) {
  for (const f of ['candCount', 'exactCount', 'exactRok', 'q0prime', 'q1prime', 'dangers', 'DclassHits', 'pairChecks', 'gcdChecks']) {
    dst[f] = (dst[f] || 0) + (src[f] || 0);
  }
  if (src.minR !== undefined && src.minR !== null) {
    if (dst.minR === undefined || dst.minR === null || BigInt(src.minR) < BigInt(dst.minR)) dst.minR = src.minR;
  }
  if (src.primeDet === false) dst.primeDet = false;
  if (dst.dangerCases === undefined) dst.dangerCases = [];
  if (src.dangerCases) { dst.dangerCases.push(...src.dangerCases); dst.dangerCases = dst.dangerCases.slice(0, 40); }
  if (dst.DclassCases === undefined) dst.DclassCases = [];
  if (src.DclassCases) { dst.DclassCases.push(...src.DclassCases); dst.DclassCases = dst.DclassCases.slice(0, 40); }
  if (src.dHist) {
    if (!dst.dHist) dst.dHist = {};
    for (const [k2, n] of Object.entries(src.dHist)) dst.dHist[k2] = (dst.dHist[k2] || 0) + n;
  }
  if (src.smallest50) {
    if (!dst.smallest50) dst.smallest50 = [];
    dst.smallest50.push(...src.smallest50);
    dst.smallest50.sort((A, B) => (BigInt(A.F) < BigInt(B.F) ? -1 : BigInt(A.F) > BigInt(B.F) ? 1 : 0));
    dst.smallest50 = dst.smallest50.slice(0, 50);
  }
}

function runSliceMode() {
  const STATE = process.argv[5];
  const BUDGET_MS = parseInt(process.argv[6] || '240000');
  const DUMP = process.argv[7] || null;
  const DUMP_DECADES = (process.env.DUMP_DECADES || '').split(',').filter(s => s).map(Number);
  let st = { members: {} };
  try { st = JSON.parse(fs.readFileSync(STATE, 'utf8')); } catch (e) {}
  const t0 = Date.now();
  const plist = memberList(JEND);
  for (const { j, h, p } of plist) {
    if (j < JSTART) continue;
    let m = st.members[j];
    if (m && m.done) continue;
    const k = h + 1n, Q = p * p, N = k * Q;
    if (!m) {
      // factor k and p (budgeted), cache in state
      let facK, facP;
      try {
        factorDeadline = Date.now() + FACTOR_BUDGET_MS;
        facK = factorBigBudgeted(k);
        facP = factorBigBudgeted(p);
      } catch (e) {
        if (!(e instanceof FactorTimeout)) throw e;
        st.members[j] = { j, h: h.toString(), p: p.toString(), skipped: 'factor-timeout', done: true };
        fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
        console.error(`j=${j} SKIPPED (factor timeout)`);
        continue;
      } finally { factorDeadline = Infinity; }
      const pPrime = facP.size === 1 && [...facP.values()][0] === 1;
      let RQ = 1n; for (const e of facP.values()) RQ *= 2n * BigInt(e) + 1n;
      const hs = hSmallSplit(h);
      const facStr = (fac) => [...fac.entries()].map(([pr, e]) => pr.toString() + (e === 1 ? '' : '^' + e)).join('*');
      m = st.members[j] = { j, h: h.toString(), p: p.toString(), pPrime, pFac: facStr(facP), kFac: facStr(facK), RQ: RQ.toString(), hSmall: hs.small.join(','), hCof: hs.cof.toString(), cNext: '1', agg: {}, done: false };
      fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
    }
    if (m.skipped) continue;
    const facK = parseFac(m.kFac), facP = parseFac(m.pFac), hBig = BigInt(m.h), pBig = BigInt(m.p), kBig = hBig + 1n, QBig = pBig * pBig, NBig = kBig * QBig;
    const hSmallPrimes = m.hSmall ? m.hSmall.split(',').filter(s => s).map(Number) : [];
    const hCof = BigInt(m.hCof || '1');
    const pPrime = m.pPrime;
    let v2k = 0n, kk2 = kBig; while (kk2 % 2n === 0n) { kk2 /= 2n; v2k++; }
    while (BigInt(m.cNext) <= kBig) {
      if (Date.now() - t0 > BUDGET_MS && m.agg.candCount !== undefined) { fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n'); console.error(`j=${j} budget stop at cNext=${m.cNext} cands=${m.agg.candCount || 0}`); process.exit(0); }
      const e = BigInt(m.cNext.toString().length) - 1n; // decade exponent of cNext
      const cLo = 10n ** e, cHi = cLo * 10n - 1n;
      const agg = {};
      const stm = { p: pBig, Q: QBig, N: NBig, facQ: new Map([...facP].map(([pr, e2]) => [pr, 2n * BigInt(e2)])), RQ: BigInt(m.RQ), v2k, summary: { viol: {} }, mem: agg };
      const smallest = [];
      let thresh = null;
      const stats = dawareEnumerate(hBig, kBig, facK, pBig, facP, hSmallPrimes, hCof, (F, c, d) => {
        const rec = verifyCandidate(hBig, kBig, facP, pPrime, { F, G: NBig / F, t: F - kBig, b: NBig / F - kBig }, c, d, stm);
        const ds = d.toString();
        agg.dHist = agg.dHist || {}; agg.dHist[ds] = (agg.dHist[ds] || 0) + 1;
        if (smallest.length < 50) { let i = smallest.length; smallest.push({ F, rec }); while (i > 0 && smallest[i - 1].F > F) { smallest[i] = smallest[i - 1]; i--; } smallest[i] = { F, rec }; thresh = smallest[smallest.length - 1].F; }
        else if (F < thresh) { smallest.pop(); let i = 49; while (i > 0 && smallest[i - 1].F > F) { smallest[i] = smallest[i - 1]; i--; } smallest[i] = { F, rec }; thresh = smallest[49].F; }
      }, cLo, cHi);
      agg.pairChecks = stats.pairChecks; agg.gcdChecks = stats.gcdChecks;
      agg.smallest50 = smallest.map(s => s.rec);
      mergeAgg(m.agg, agg);
      m.cNext = (cHi + 1n).toString();
      if (DUMP && DUMP_DECADES.includes(Number(e))) {
        const recs = smallest.map(s => s.rec).sort((A, B) => (BigInt(A.F) < BigInt(B.F) ? -1 : 1));
        fs.appendFileSync(DUMP, JSON.stringify({ j, h: m.h, cLo: cLo.toString(), cHi: cHi.toString(), count: recs.length, recs }) + '\n');
      }
      const violNow = JSON.stringify(stm.summary.viol);
      if (violNow !== '{}') { m.viol = (m.viol ? m.viol + ';' : '') + `dec${e}:` + violNow; }
      fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
      console.error(`j=${j} decade 1e${e} cands+${agg.candCount || 0} total=${m.agg.candCount || 0} viol=${violNow} t=${Date.now() - t0}ms`);
    }
    // member complete
    m.done = true;
    if (pPrime) {
      let dcnt = 1; for (const ev of facK.values()) dcnt *= Number(ev) + 1;
      if (dcnt <= DIV_CAP) {
        let v2k2 = 0n, kk3 = kBig; while (kk3 % 2n === 0n) { kk3 /= 2n; v2k2++; }
        let cwinCount = 0;
        for (const c of divisors(facK)) {
          if (c < 2n || c * c >= kBig) continue;
          let v2c = 0n, cc = c; while (cc % 2n === 0n) { v2c++; cc /= 2n; }
          if (v2c < 1n || v2c > v2k2 - 1n) continue;
          if (gcdBig(c * pBig - 1n, hBig) !== 1n) continue;
          cwinCount++;
        }
        m.cwinCount = cwinCount;
        m.cwinOK = cwinCount === (m.agg.candCount || 0);
      }
    }
    fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
    console.error(`j=${j} DONE cands=${m.agg.candCount} minR=${m.agg.minR} viol=${m.viol || 'none'} t=${Date.now() - t0}ms`);
    if (Date.now() - t0 > BUDGET_MS) { console.error('budget stop after member completion'); process.exit(0); }
  }
  st.complete = true;
  fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
  console.error('slice mode: all members done');
}

// ---- main ----------------------------------------------------------------------
if (MODE === 'slice') { runSliceMode(); process.exit(0); }
const members = [];
const summary = { mode: MODE, jStart: JSTART, jEnd: JEND, members: 0, candidates: 0, pPrimeMembers: 0, pCompositeMembers: 0, dangers: 0, dangerCases: [], DclassHits: 0, DclassCases: [], viol: {}, exactRok: 0, skipped: 0, ms: 0 };
const t0 = Date.now();
const viol = (tag) => { summary.viol[tag] = (summary.viol[tag] || 0) + 1; };
const plist = memberList(JEND);
let sliceStream = null;
if (SLICE_OUT) sliceStream = fs.createWriteStream(SLICE_OUT, { flags: 'a' });

for (const { j, h, p } of plist) {
  if (j < JSTART) continue;
  const k = h + 1n, Q = p * p, N = k * Q;
  let facK, facP;
  try {
    factorDeadline = Date.now() + FACTOR_BUDGET_MS;
    facK = factorBigBudgeted(k);
    facP = factorBigBudgeted(p);
  } catch (e) {
    if (!(e instanceof FactorTimeout)) throw e;
    members.push({ j, h: h.toString(), p: p.toString(), skipped: 'factor-timeout' });
    summary.skipped++;
    console.error(`j=${j} SKIPPED (factor timeout)`);
    continue;
  } finally { factorDeadline = Infinity; }
  const pPrime = facP.size === 1 && [...facP.values()][0] === 1;
  let RQ = 1n; for (const e of facP.values()) RQ *= 2n * BigInt(e) + 1n;
  const hs = hSmallSplit(h);
  const facStr = (fac) => [...fac.entries()].map(([pr, e]) => pr.toString() + (e === 1 ? '' : '^' + e)).join('*');
  let v2k = 0n, kk = k; while (kk % 2n === 0n) { kk /= 2n; v2k++; }
  const facQ = new Map([...facP].map(([pr, e]) => [pr, 2n * BigInt(e)]));
  summary.members++;
  if (pPrime) summary.pPrimeMembers++; else summary.pCompositeMembers++;

  if (MODE === 'census') {
    const tMem = Date.now();
    const mem = { j, h: h.toString(), p: p.toString(), pPrime, pFac: facStr(facP), kFac: facStr(facK), RQ: RQ.toString(), cands: [] };
    const agg = {};
    const stm = { p, Q, N, facQ, RQ, v2k, summary: { viol: {} }, mem: agg };
    let stats;
    try {
      stats = dawareEnumerate(h, k, facK, p, facP, hs.small, hs.cof, (F, c, d) => {
        const rec = verifyCandidate(h, k, facP, pPrime, { F, G: N / F, t: F - k, b: N / F - k }, c, d, stm);
        const ds = d.toString();
        agg.dHist = agg.dHist || {}; agg.dHist[ds] = (agg.dHist[ds] || 0) + 1;
        if (mem.cands.length < 50) mem.cands.push(rec);
        if (sliceStream) sliceStream.write(JSON.stringify(rec) + '\n');
      }, CLO, CHI);
    } catch (e) {
      if (!(e instanceof TooManyDivisors)) throw e;
      members.push({ j, h: h.toString(), p: p.toString(), skipped: 'too-many-divisors', divisors: String(e.message) });
      summary.skipped++;
      console.error(`j=${j} SKIPPED (${e.message})`);
      continue;
    }
    for (const [tag, n] of Object.entries(stm.summary.viol)) viol(tag);
    summary.candidates += agg.candCount || 0;
    summary.dangers += agg.dangers || 0;
    if (agg.dangerCases) summary.dangerCases.push(...agg.dangerCases);
    summary.DclassHits += agg.DclassHits || 0;
    if (agg.DclassCases) summary.DclassCases.push(...agg.DclassCases);
    summary.exactRok += agg.exactRok || 0;
    mem.candCount = agg.candCount || 0;
    mem.exactCount = agg.exactCount || 0;
    mem.minR = agg.minR !== undefined ? agg.minR : null;
    mem.q0prime = agg.q0prime || 0; mem.q1prime = agg.q1prime || 0;
    mem.dangers = agg.dangers || 0; mem.DclassHits = agg.DclassHits || 0;
    mem.dHist = agg.dHist || {};
    mem.pairChecks = stats.pairChecks; mem.gcdChecks = stats.gcdChecks;
    mem.viol = stm.summary.viol;
    // c-window cross-check (p prime, full range only) — verbatim from pellband-check.js
    if (pPrime && !CLO && !CHI) {
      let cwin = [];
      for (const c of divisors(facK)) {
        if (c < 2n) continue;
        if (c * c >= k) continue;
        let v2c = 0n, cc = c; while (cc % 2n === 0n) { v2c++; cc /= 2n; }
        if (v2c < 1n || v2c > v2k - 1n) continue;
        if (gcdBig(c * p - 1n, h) !== 1n) continue;
        cwin.push(c);
      }
      mem.cwinCount = cwin.length;
      if (cwin.length !== (agg.candCount || 0)) viol('bandforce-mismatch');
    }
    members.push(mem);
    console.error(`j=${j} h=${h.toString().slice(0, 20)}.. p=${pPrime ? 'prime' : 'composite'} RQ=${RQ} cands=${mem.candCount} minR=${mem.minR} viol=${JSON.stringify(stm.summary.viol)} t=${Date.now() - tMem}ms total=${Date.now() - t0}ms`);
  } else if (MODE === 'regress') {
    // generic path (published enumeration, DIV_CAP applies)
    let gen;
    const tMem = Date.now();
    try { gen = famBandMember(h, k, facK, p, facP); }
    catch (e) {
      if (!(e instanceof TooManyDivisors)) throw e;
      members.push({ j, h: h.toString(), p: p.toString(), skipped: 'generic-too-many-divisors', divisors: String(e.message) });
      summary.skipped++;
      console.error(`j=${j} SKIPPED generic (${e.message})`);
      continue;
    }
    const aggG = {}, aggD = {};
    const stmG = { p, Q, N, facQ, RQ, v2k, summary: { viol: {} }, mem: aggG };
    const stmD = { p, Q, N, facQ, RQ, v2k, summary: { viol: {} }, mem: aggD };
    // store SHA-1 digests of the record JSON (not the records) to keep memory
    // bounded on members with several hundred thousand candidates
    const recsG = new Map(), recsD = new Map();
    for (const cd of gen) {
      let d2 = 1n;
      for (const [pr] of facP) { let phi = 0n, fx = cd.F; while (fx % pr === 0n) { fx /= pr; phi++; } d2 *= pr ** phi; }
      const c2 = cd.F / d2;
      const rec = verifyCandidate(h, k, facP, pPrime, cd, c2, d2, stmG);
      recsG.set(cd.F.toString(), crypto.createHash('sha1').update(JSON.stringify(rec)).digest('hex'));
    }
    dawareEnumerate(h, k, facK, p, facP, hs.small, hs.cof, (F, c, d) => {
      const rec = verifyCandidate(h, k, facP, pPrime, { F, G: N / F, t: F - k, b: N / F - k }, c, d, stmD);
      recsD.set(F.toString(), crypto.createHash('sha1').update(JSON.stringify(rec)).digest('hex'));
    }, null, null);
    // F-set equality
    const keysG = [...recsG.keys()].sort((a, b) => (BigInt(a) < BigInt(b) ? -1 : BigInt(a) > BigInt(b) ? 1 : 0));
    const keysD = [...recsD.keys()].sort((a, b) => (BigInt(a) < BigInt(b) ? -1 : BigInt(a) > BigInt(b) ? 1 : 0));
    const setOK = keysG.length === keysD.length && keysG.every((k2, i) => k2 === keysD[i]);
    if (!setOK) viol('set-mismatch@' + j);
    // record equality
    let recBad = 0;
    for (const [key, recG] of recsG) {
      const recD = recsD.get(key);
      if (!recD || JSON.stringify(recG) !== JSON.stringify(recD)) recBad++;
    }
    if (recBad) viol('rec-mismatch@' + j);
    // aggregate equality
    const aggFields = ['candCount', 'exactCount', 'minR', 'q0prime', 'q1prime', 'primeDet', 'dangers', 'DclassHits', 'exactRok'];
    let aggBad = 0;
    for (const f of aggFields) {
      const a = aggG[f] === undefined ? null : aggG[f];
      const b2 = aggD[f] === undefined ? null : aggD[f];
      if (String(a) !== String(b2)) { aggBad++; console.error(`j=${j} AGG MISMATCH ${f}: generic=${a} daware=${b2}`); }
    }
    if (aggBad) viol('agg-mismatch@' + j);
    for (const [tag, n] of Object.entries(stmG.summary.viol)) viol('generic:' + tag + '@' + j);
    for (const [tag, n] of Object.entries(stmD.summary.viol)) viol('daware:' + tag + '@' + j);
    summary.candidates += aggD.candCount || 0;
    summary.exactRok += aggD.exactRok || 0;
    summary.dangers += aggD.dangers || 0;
    if (aggD.dangerCases) summary.dangerCases.push(...aggD.dangerCases);
    summary.DclassHits += aggD.DclassHits || 0;
    if (aggD.DclassCases) summary.DclassCases.push(...aggD.DclassCases);
    members.push({ j, h: h.toString(), p: p.toString(), pPrime, candCount: aggD.candCount || 0, setOK, recBad, aggBad, minR: aggD.minR !== undefined ? aggD.minR : null, dangers: aggD.dangers || 0, DclassHits: aggD.DclassHits || 0 });
    console.error(`j=${j} cands=${aggD.candCount || 0} setOK=${setOK} recBad=${recBad} aggBad=${aggBad} t=${Date.now() - tMem}ms total=${Date.now() - t0}ms`);
  } else {
    console.error('unknown mode ' + MODE);
    process.exit(1);
  }
}
summary.ms = Date.now() - t0;
if (sliceStream) { sliceStream.end(); }
fs.writeFileSync(OUT, JSON.stringify({ summary, members }, null, 1) + '\n');
console.error(JSON.stringify(summary));
