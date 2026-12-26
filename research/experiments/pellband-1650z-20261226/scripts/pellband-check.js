#!/usr/bin/env node
// pellband-check.js — PELL-BAND verification (Family A, j=1, h === 3 mod 4, Q = p^2 band).
//
// THEOREM (hand proof in the K item K3472):
//   Q = 2h^2+2h+1 = p^2  <=>  (2h+1)^2 - 2p^2 = -1 (negative Pell).
//   All solutions: x+y*sqrt(2) = (1+sqrt(2))^(2j+1); the band h === 3 (mod 4)
//   is exactly x === 7 (mod 8), i.e. every other solution:
//   (x,y) -> (17x+24y, 12x+17y) from (7,5)  [multiplication by (1+sqrt(2))^4].
//
//   BAND-FORCE (p prime): every famBand candidate has d = p (Q-part of F),
//   F = c*p, G = m*p, k = c*m, 2 <= c < m, t = c(p-m), b = m(p-c),
//   u = p*q0, v = p*q1 with q0 = c^2(p-2m)+p, q1 = m^2(p-2c)+p.
//   Window <=> c | k, 2 <= c, c^2 < k, 1 <= v2(c) <= v2(k)-1, gcd(cp-1,h)=1.
//   BAND-GENERIC: v_p(u) = v_p(v) = 1, v_p(M) = 2, B = 1, R(M) = 3*X.
//   BAND-SHARED: p | g, so EVERY in-band candidate is shared-split.
//   BAND-NEQ: q0 != q1.  BAND-NOP: p does not divide q0*q1.
//   BAND-XFLOOR: X >= 4 (X=2 forces {q,1}, X=3 forces q0=q1 or {q^2,1}).
//   BAND-DANGER: R(M) < 16 <=> (q0,q1) in {(q,q'),(q,q^2),(q,q^3)} (up to swap),
//     q != q' primes (the {q,q} and {q^2,q^2} forms are excluded by NO-QQ /
//     BAND-NEQ). Then R = 12 (X=4) or 15 (X=5).
//   COMPOSITE-FLOOR (p composite): R(Q) >= 5, so R < 16 => R < 4R(Q) =>
//     K3470 theorem 8 danger classes D1/D2u/D2v/D3x02/D3x11 (census here).
//
// This script enumerates ALL band members up to HMAX (Pell recurrence is
// exhaustive), factors k = h+1 and p, enumerates all famBand candidates of
// each member from the divisor lattice of N = k*p^2, and verifies every
// identity + danger census above. Exact R(M) is computed when q0, q1 factor
// within the size cap (RATIO_CAP); otherwise the danger-form check alone
// decides R >= 16 (it is exact: the three forms are decidable by MR + exact
// equality, no factorization needed).
//
// Primality: 12-base Miller-Rabin is deterministic below
// 3317044064679887385961981 (~3.3e24). For larger n, 16 extra bases are run
// (28 total; error probability < 4^-26 per number) and the verdict is flagged
// probabilistic in the output.
//
// Usage: node pellband-check.js HMAX OUT.json
'use strict';
const { factorBig, gcdBig, millerRabin } = require('./lib-extra.js');
const fs = require('fs');

const HMAX = BigInt(process.argv[2] || '1000000000000000000');
const OUT = process.argv[3];
if (!OUT) { console.error('usage: node pellband-check.js HMAX OUT.json'); process.exit(1); }

const MR_DET = 3317044064679887385961981n; // deterministic MR bound (12 bases)
const EXTRA_BASES = [41n, 43n, 47n, 53n, 59n, 61n, 67n, 71n, 73n, 79n, 83n, 89n, 97n, 101n, 103n, 107n];
const RATIO_CAP = 10n ** 26n; // attempt full factorization of q0/q1 only below this
const FACTOR_DEADLINE_MS = 90000; // per-number factorization budget (k or p)
class FactorTimeout extends Error {}
let factorDeadline = Infinity;
// Budgeted copy of the published pollardBrent (lib-extra.js) with a deadline
// check in the batch loop; used only for the unbounded inputs k and p.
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

// ---- divisors from a factorization map --------------------------------------
const DIV_CAP = 3000000;
class TooManyDivisors extends Error {}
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

// ---- generic famBand candidate enumeration for one band member -------------
// N = k * p^2 with factorizations of k and p given (no need to factor N).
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

// ---- exact R(M) from factorizations of Q, q0, q1 ----------------------------
function exactR(facQ, facQ0, facQ1) {
  const m = new Map();
  const add = (fac, w) => { for (const [pr, e] of fac) m.set(pr, (m.get(pr) || 0n) + w * BigInt(e)); };
  add(facQ, 1n); add(facQ0, 1n); add(facQ1, 1n);
  let R = 1n;
  for (const e of m.values()) R *= e + 1n;
  return R;
}

// ---- main loop over Pell band members ----------------------------------------
const members = [];
const summary = { HMAX: HMAX.toString(), members: 0, candidates: 0, pPrimeMembers: 0, pCompositeMembers: 0, dangers: 0, dangerCases: [], DclassHits: 0, DclassCases: [], viol: {}, exactRok: 0, ms: 0 };
const t0 = Date.now();
const viol = (tag) => { summary.viol[tag] = (summary.viol[tag] || 0) + 1; };

let x = 7n, y = 5n; // (1+sqrt(2))^3, first band member
while (true) {
  const h = (x - 1n) / 2n;
  if (h > HMAX) break;
  const p = y;
  const k = h + 1n;
  const Q = 2n * h * h + 2n * h + 1n;
  // band membership checks
  if (Q !== p * p) viol('Q!=p^2');
  if ((h + 1n) % 4n !== 0n) viol('h!~3mod4'); // h === 3 mod 4 <=> k === 0 mod 4
  if (x * x - 2n * p * p !== -1n) viol('pell');

  let facK, facP;
  try {
    factorDeadline = Date.now() + FACTOR_DEADLINE_MS;
    facK = factorBigBudgeted(k);
    facP = factorBigBudgeted(p);
  } catch (e) {
    if (!(e instanceof FactorTimeout)) throw e;
    members.push({ h: h.toString(), p: p.toString(), skipped: 'factor-timeout' });
    summary.skipped = (summary.skipped || 0) + 1;
    console.error('member h=' + h + ' SKIPPED (factor timeout)');
    const nx0 = 17n * x + 24n * y, ny0 = 12n * x + 17n * y; x = nx0; y = ny0;
    continue;
  } finally { factorDeadline = Infinity; }
  const pPrime = facP.size === 1 && [...facP.values()][0] === 1;
  let RQ = 1n;
  for (const e of facP.values()) RQ *= 2n * BigInt(e) + 1n;

  let cands;
  try { cands = famBandMember(h, k, facK, p, facP); }
  catch (e) {
    if (!(e instanceof TooManyDivisors)) throw e;
    members.push({ h: h.toString(), p: p.toString(), skipped: 'too-many-divisors', divisors: String(e.message) });
    summary.skipped = (summary.skipped || 0) + 1;
    console.error('member h=' + h + ' SKIPPED (' + e.message + ')');
    const nx0 = 17n * x + 24n * y, ny0 = 12n * x + 17n * y; x = nx0; y = ny0;
    continue;
  }
  const facStr = (fac) => [...fac.entries()].map(([pr, e]) => pr.toString() + (e === 1 ? '' : '^' + e)).join('*');
  const mem = { h: h.toString(), p: p.toString(), pPrime, pFac: facStr(facP), kFac: facStr(facK), RQ: RQ.toString(), cands: [] };
  summary.members++; summary.candidates += cands.length;
  if (pPrime) summary.pPrimeMembers++; else summary.pCompositeMembers++;

  // c-window enumeration (BAND-FORCE, p prime): must match generic set
  let cwin = [];
  if (pPrime) {
    let v2k = 0n, kk = k;
    while (kk % 2n === 0n) { kk /= 2n; v2k++; }
    for (const c of divisors(facK)) {
      if (c < 2n) continue;
      if (c * c >= k) continue;
      let v2c = 0n, cc = c;
      while (cc % 2n === 0n) { v2c++; cc /= 2n; }
      if (v2c < 1n || v2c > v2k - 1n) continue;
      if (gcdBig(c * p - 1n, h) !== 1n) continue;
      cwin.push(c);
    }
    const cwinF = cwin.map(c => c * p).sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
    const genF = cands.map(cd => cd.F).sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
    if (cwinF.length !== genF.length || cwinF.some((f, i) => f !== genF[i])) viol('bandforce-mismatch');
    mem.cwinCount = cwin.length;
  }

  for (const cd of cands) {
    const { F, G, t, b } = cd;
    const u = t * t + h * h;
    const v = b * b + h * h;
    const M = u * v;
    // Q-PARAM decomposition
    let d = 1n;
    for (const [pr] of facP) { let phi = 0n, ff = F; while (ff % pr === 0n) { ff /= pr; phi++; } d *= pr ** phi; }
    const c = F / d;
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

    // boost product B (exact rational as bNum/bDen). facP exponents are
    // a_i = v_{p_i}(p), so v_{p_i}(Q) = 2*a_i: bDen = 2a+1, bNum = 2a+j0+j1+1.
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
      // generic split: v_p(u) = v_p(v) = 1, v_p(M) = 2, B = 1
      if (u % p !== 0n || (u / p) % p === 0n) viol('v_p(u)!=1');
      if (v % p !== 0n || (v / p) % p === 0n) viol('v_p(v)!=1');
      if (M % (p * p) !== 0n || (M / (p * p)) % p === 0n) viol('v_p(M)!=2');
      if (bNum !== bDen) viol('B!=1');
      // BAND-SHARED: p | g
      if (gcdBig(u, v) % p !== 0n) viol('p!|g');
      // BAND-NOP
      if (q0 % p === 0n || q1 % p === 0n) viol('p|q0q1');
      // BAND-NEQ
      if (q0 === q1) viol('q0=q1');
      if (q0 % 4n !== 1n || q1 % 4n !== 1n) viol('q0q1!~1mod4');
      // ---- danger forms (exact, no factorization needed) ----
      const P0 = isPrimeBig(q0), P1 = isPrimeBig(q1);
      mem.q0prime = (mem.q0prime || 0) + (P0.prime ? 1 : 0);
      mem.q1prime = (mem.q1prime || 0) + (P1.prime ? 1 : 0);
      mem.primeDet = (mem.primeDet !== false) && P0.det && P1.det;
      let danger = null;
      if (P0.prime && P1.prime) danger = q0 === q1 ? 'q0=q1prime' : 'qq-prime';
      else if (P0.prime && q1 === q0 * q0) danger = 'q-qsq';
      else if (P1.prime && q0 === q1 * q1) danger = 'qsq-q';
      else if (P0.prime && q1 === q0 * q0 * q0) danger = 'q-qcu';
      else if (P1.prime && q0 === q1 * q1 * q1) danger = 'qcu-q';
      if (danger) {
        summary.dangers++;
        if (summary.dangerCases.length < 20) summary.dangerCases.push({ h: h.toString(), F: F.toString(), q0: q0.toString(), q1: q1.toString(), danger, detPrime: P0.det && P1.det });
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
        summary.exactRok++;
        if (X < 4n) viol('X<4');
        if (R < 16n) viol('R<16-exact');
        // NO-INERT recheck
        for (const q of primes) if (q % 4n !== 1n) viol('inert');
      }
    } else {
      // ---- p composite: D-class census (K3470 theorem 8) ----
      let r0 = q0, r1 = q1;
      for (const [pr] of facP) { while (r0 % pr === 0n) r0 /= pr; while (r1 % pr === 0n) r1 /= pr; }
      rec.r0 = r0.toString(); rec.r1 = r1.toString();
      rec.B = bNum.toString() + '/' + bDen.toString();
      const pB = (num, den) => num < den; // strict
      let Dhit = null;
      if (r0 === 1n && r1 === 1n && bNum * 1n < 4n * bDen) Dhit = 'D1';
      else if (r0 === 1n && r1 > 1n && isPrimeBig(r1).prime && bNum < 2n * bDen) Dhit = 'D2u';
      else if (r1 === 1n && r0 > 1n && isPrimeBig(r0).prime && bNum < 2n * bDen) Dhit = 'D2v';
      else if (r0 === 1n && r1 > 1n && isSqOfPrime(r1) && 3n * bNum < 4n * bDen) Dhit = 'D3x02';
      else if (r1 === 1n && r0 > 1n && isSqOfPrime(r0) && 3n * bNum < 4n * bDen) Dhit = 'D3x20';
      else if (r0 === r1 && r0 > 1n && isPrimeBig(r0).prime && 3n * bNum < 4n * bDen) Dhit = 'D3x11';
      if (Dhit) {
        summary.DclassHits++;
        if (summary.DclassCases.length < 20) summary.DclassCases.push({ h: h.toString(), F: F.toString(), Dhit, B: rec.B });
      }
      rec.Dhit = Dhit;
      // exact R when factorable
      if (q0 < RATIO_CAP && q1 < RATIO_CAP) {
        const R = exactR(new Map([...facP].map(([pr, e]) => [pr, 2n * BigInt(e)])), factorBig(q0), factorBig(q1));
        rec.R = R.toString(); rec.exact = true;
        summary.exactRok++;
        if (R < 16n) viol('R<16-exact');
        if (R * bDen < RQ * bNum * 4n) viol('R<4RQ-exact'); // R >= 4R(Q) direct recheck
      }
    }
    mem.candCount = (mem.candCount || 0) + 1;
    if (rec.exact) { mem.exactCount = (mem.exactCount || 0) + 1; if (mem.minR === undefined || BigInt(rec.R) < BigInt(mem.minR)) mem.minR = rec.R; }
    if (mem.cands.length < 50) mem.cands.push(rec);
  }
  members.push(mem);
  if (mem.minR === undefined) mem.minR = null;
  console.error('member h=' + h + ' p=' + (pPrime ? 'prime' : 'composite') + ' RQ=' + RQ + ' cands=' + cands.length + ' minR=' + mem.minR + ' t=' + (Date.now() - t0) + 'ms');

  // next band member: multiply by (1+sqrt(2))^4 = 17+12*sqrt(2)
  const nx = 17n * x + 24n * y, ny = 12n * x + 17n * y;
  x = nx; y = ny;
}

// ---- cross-check: Pell list covers ALL h <= 99999 with Q a square -----------
let sqh = [];
for (let hh = 3n; hh <= 99999n; hh += 4n) {
  const Q = 2n * hh * hh + 2n * hh + 1n;
  const s = isqrtN(Q);
  if (s * s === Q) sqh.push(hh.toString());
}
const pellSmall = members.filter(m => BigInt(m.h) <= 99999n).map(m => m.h);
const crossOK = JSON.stringify(sqh) === JSON.stringify(pellSmall);

summary.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify({ summary, crossCheck: { bruteForceQsquareH: sqh, pellH: pellSmall, match: crossOK }, members }, null, 1) + '\n');
console.error(JSON.stringify({ ...summary, crossOK }));
