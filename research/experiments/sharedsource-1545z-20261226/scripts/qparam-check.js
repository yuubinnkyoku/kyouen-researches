#!/usr/bin/env node
// qparam-check.js — Q-PARAM verification (Family A, j=1, h === 3 mod 4).
//
// THEOREM (hand proof in the K item): F | N = kQ with gcd(k,Q)=1 gives the
// exact parametrization F = c*d with c | k, d | Q (d = Q-part of F,
// gcd(c,d)=1), and the identities
//   u = t^2+h^2 = d * q0,  q0 = c^2*d - 2kc + Q/d  >= 2,
//   v = b^2+h^2 = (Q/d) * q1,  q1 = (k^2/c^2)(Q/d) - 2k^2/c + d  >= 2,
//   M = u*v = Q * q0 * q1.
// (q0 >= 2 because u > Q >= d; q1 >= 2 because v > Q >= Q/d.)
// Danger cases for the finite law R >= 4R(Q) reduce to:
//   (a) q0 = q1 = q prime, q not dividing Q  (M = Q*q^2), or
//   (b) q0 Q-smooth with all boost exponents j <= e_p and exactly one
//       new prime in q1 with exponent 1.
// This script verifies the identities, the >= 2 bounds, and records the
// q0/q1 structure: equality q0=q1, gcd(q0,Q), gcd(q1,Q), gcd(q0,q1),
// new-prime content, and the danger-case census.
// Usage: node qparam-check.js HMIN HMAX OUT.json
'use strict';
const { famBand } = require('./conic-class.js');
const { factorBig, gcdBig, millerRabin } = require('./lib-extra.js');
const fs = require('fs');

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3]);
const OUT = process.argv[4];
if (!HMAX || !OUT) { console.error('usage: node qparam-check.js HMIN HMAX OUT.json'); process.exit(1); }

const stats = {
  HMIN, HMAX, bands: 0, cand: 0,
  viol: {},
  q0eq1: 0, q0eq1Cases: [],        // q0 === q1 (danger case (a) candidates)
  q0smooth: 0, q0smoothCases: [],  // all primes of q0 divide Q
  q1smooth: 0,                      // all primes of q1 divide Q (=> v Q-smooth)
  dangerA: 0, dangerACases: [],     // q0=q1=q prime, q not | Q
  dangerB: 0, dangerBCases: [],    // q0 Q-smooth, q1 = q prime new, boosts small
  minQ0: null, minQ1: null,
  ms: 0,
};
const t0 = Date.now();
const viol = (tag) => { stats.viol[tag] = (stats.viol[tag] || 0) + 1; };

for (let h = HMIN; h <= HMAX; h += 4) {
  const cands = famBand(h);
  if (!cands.length) continue;
  stats.bands++;
  const k = BigInt(h + 1), H = BigInt(h);
  const Q = 2n * H * H + 2n * H + 1n;
  const fQ = factorBig(Q);
  for (const cand of cands) {
    stats.cand++;
    const F = BigInt(cand.F), t = cand.t, b = cand.b;
    // d = Q-part of F
    let d = 1n;
    for (const [p, e] of fQ) {
      let phi = 0n, ff = F;
      while (ff % p === 0n) { ff /= p; phi++; }
      if (phi > BigInt(e)) viol('phi>e');
      d *= p ** phi;
    }
    const c = F / d;
    if (F !== c * d) viol('F!=cd');
    if (k % c !== 0n) viol('c!|k');
    if (Q % d !== 0n) viol('d!|Q');
    if (gcdBig(c, d) !== 1n) viol('gcd(c,d)>1');
    const u = BigInt(t) * BigInt(t) + H * H;
    const v = BigInt(b) * BigInt(b) + H * H;
    const q0 = c * c * d - 2n * k * c + Q / d;
    const q1 = (k / c) * (k / c) * (Q / d) - 2n * k * (k / c) + d;
    if (u !== d * q0) viol('u!=d*q0');
    if (v !== (Q / d) * q1) viol('v!=(Q/d)*q1');
    if (u * v !== Q * q0 * q1) viol('M!=Q*q0*q1');
    if (q0 < 2n) viol('q0<2');
    if (q1 < 2n) viol('q1<2');
    if (stats.minQ0 === null || q0 < stats.minQ0) stats.minQ0 = q0.toString();
    if (stats.minQ1 === null || q1 < stats.minQ1) stats.minQ1 = q1.toString();
    // r1 >= 4 / r2 >= 4 kill conditions (negative-discriminant proofs):
    // r1 = 3 <=> u = p^2 <=> d = q0; r2 = 3 <=> v = p^2 <=> Q/d = q1.
    if (q0 === d) viol('q0=d');
    if (q1 === Q / d) viol('q1=Q/d');
    // structure census. r0/r1 = new parts of q0/q1 (all Q-primes stripped,
    // full exponents). q0smooth <=> r0 === 1; q1smooth <=> r1 === 1.
    let r0 = q0, r1 = q1;
    for (const [p] of fQ) { while (r0 % p === 0n) r0 /= p; while (r1 % p === 0n) r1 /= p; }
    const q0smooth = r0 === 1n;
    const q1smooth = r1 === 1n;
    if (q0smooth) { stats.q0smooth++; if (stats.q0smoothCases.length < 20) stats.q0smoothCases.push({ h, F: cand.F, t, b, q0: q0.toString(), q1: q1.toString(), d: d.toString(), c: c.toString() }); }
    if (q1smooth) stats.q1smooth++;
    if (r0 === r1) { stats.r0eq1 = (stats.r0eq1 || 0) + 1; if (r0 > 1n && stats.r0eq1Cases === undefined) { stats.r0eq1Cases = []; } if (r0 > 1n && stats.r0eq1Cases.length < 20) stats.r0eq1Cases.push({ h, F: cand.F, r: r0.toString() }); }
    if (q0 === q1) {
      stats.q0eq1++;
      const qq = q0;
      const inQ = gcdBig(qq, Q) !== 1n; // q | Q
      let isPrime = false;
      try { const f = factorBig(qq); isPrime = f.size === 1 && [...f.values()][0] === 1; } catch (e) { }
      if (isPrime && !inQ) {
        stats.dangerA++;
        if (stats.dangerACases.length < 20) stats.dangerACases.push({ h, F: cand.F, t, b, q: qq.toString(), d: d.toString(), c: c.toString() });
      }
      if (isPrime && inQ) {
        stats.dangerA2 = (stats.dangerA2 || 0) + 1;
        if (!stats.dangerA2Cases) stats.dangerA2Cases = [];
        if (stats.dangerA2Cases.length < 20) stats.dangerA2Cases.push({ h, F: cand.F, t, b, q: qq.toString(), d: d.toString(), c: c.toString() });
      }
      if (stats.q0eq1Cases.length < 20) {
        stats.q0eq1Cases.push({ h, F: cand.F, t, b, q0: qq.toString(), d: d.toString(), c: c.toString(), prime: isPrime, inQ });
      }
    }
    // ---- exact boost product B = prod (e+j0+j1+1)/(e+1) as BigInts ----
    let bNum = 1n, bDen = 1n;
    for (const [p, e] of fQ) {
      let j0 = 0n, x0 = q0; while (x0 % p === 0n) { x0 /= p; j0++; }
      let j1 = 0n, x1 = q1; while (x1 % p === 0n) { x1 /= p; j1++; }
      bNum *= BigInt(e) + j0 + j1 + 1n;
      bDen *= BigInt(e) + 1n;
    }
    const isPrimeBig = (n) => n >= 2n && millerRabin(n); // deterministic for n < 3.3e24 with these bases
    const isqrt = (n) => { if (n < 2n) return n; let x = 1n << (BigInt(n.toString(2).length) / 2n + 1n); while (true) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; } return x; };
    const isSqOfPrime = (n) => { if (n < 4n) return false; const s = isqrt(n); if (s * s !== n) return false; return isPrimeBig(s); };
    // ---- full danger taxonomy for R >= 4R(Q) (ratio = B*X < 4) ----
    // D1: X=1 (both smooth), B < 4
    if (r0 === 1n && r1 === 1n) { stats.D1 = (stats.D1 || 0) + 1; if (bNum < 4n * bDen) { stats.D1danger = (stats.D1danger || 0) + 1; } }
    // D2u: r0=1, r1=q prime, B<2 / D2v: r1=1, r0=q prime, B<2
    if (r0 === 1n && isPrimeBig(r1) && bNum < 2n * bDen) { stats.D2u = (stats.D2u || 0) + 1; if (!stats.D2uCases) stats.D2uCases = []; if (stats.D2uCases.length < 20) stats.D2uCases.push({ h, F: cand.F, r1: r1.toString() }); }
    if (r1 === 1n && isPrimeBig(r0) && bNum < 2n * bDen) { stats.D2v = (stats.D2v || 0) + 1; }
    // D3x02: r0=1, r1=q^2, B<4/3
    if (r0 === 1n && isSqOfPrime(r1) && 3n * bNum < 4n * bDen) { stats.D3x02 = (stats.D3x02 || 0) + 1; }
    // D3x11: r0=r1=q prime, B<4/3 (includes M=Qq^2 when B=1)
    if (r0 === r1 && isPrimeBig(r0) && 3n * bNum < 4n * bDen) { stats.D3x11 = (stats.D3x11 || 0) + 1; if (!stats.D3x11Cases) stats.D3x11Cases = []; if (stats.D3x11Cases.length < 20) stats.D3x11Cases.push({ h, F: cand.F, q: r0.toString(), bNum: bNum.toString(), bDen: bDen.toString() }); }
    // structural: D3x11 regardless of B (shared single new prime)
    if (r0 === r1 && isPrimeBig(r0)) { stats.D3x11struct = (stats.D3x11struct || 0) + 1; }
    // danger case (b) legacy label = D2u
    if (q0smooth) {
      const r1prime = r1 > 1n && isPrimeBig(r1);
      const boostsSmall = bNum < 2n * bDen;
      if (r1prime && boostsSmall) {
        stats.dangerB++;
        if (stats.dangerBCases.length < 20) stats.dangerBCases.push({ h, F: cand.F, t, b, q0: q0.toString(), q1: q1.toString(), r1: r1.toString() });
      }
      if (!r1prime || !boostsSmall) {
        stats.q0smoothSafe = (stats.q0smoothSafe || 0) + 1;
      }
    }
  }
  if ((h - HMIN) % 4000 === 0) console.error('h=' + h + ' cand=' + stats.cand + ' viol=' + JSON.stringify(stats.viol));
}
stats.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(stats, null, 1) + '\n');
console.error(JSON.stringify({ HMIN, HMAX, cand: stats.cand, viol: stats.viol, q0eq1: stats.q0eq1, dangerA: stats.dangerA, dangerB: stats.dangerB, q0smooth: stats.q0smooth, q1smooth: stats.q1smooth, ms: stats.ms }));
