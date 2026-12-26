#!/usr/bin/env node
// z3redist-verify.js — constructive machine verification of Z3-REDISTRIBUTE.
//
// THEOREM (hand proof in the K item), Family A j=1 candidate (h,t,b):
//   Z3 = |A3| + 2h*y3*i  (A3 = A1-2kh^2 < 0, y3 = kh - y2)  satisfies
//   Z3 = unit * X * Y   with  N(X) = t^2+h^2,  N(Y) = b^2+h^2,
//   X not associate to t±hi,  Y not associate to b±hi.
// (Consequence: roster(t^2+h^2) contains a non-corner element X, hence
//  r1 >= 3; likewise r2 >= 3.)
//
// This script constructs X explicitly for every candidate (greedy exponent
// assignment: for each split prime p = pi*pib, x_p = min(a_p, e_A),
// xb_p = e_A - x_p, which the hand proof shows is always feasible because
// a_p + ab_p = e_A + e_B >= e_A), then checks EVERYTHING by exact Gaussian
// arithmetic: N(Z3) = M, Z3/X integral, N(X) = t^2+h^2, N(Y) = b^2+h^2,
// X,Y non-associate to the corner factors, and X not associate to X-conj
// (which would force t^2+h^2 = square or 2*square).
// Usage: node z3redist-verify.js HMIN HMAX OUT.json
'use strict';
const { famBand } = require('./conic-class.js');
const { factorBig } = require('./lib-extra.js');
const fs = require('fs');

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3] || 9999);
const OUT = process.argv[4];

// exact Gaussian integer arithmetic on [BigInt, BigInt]
function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function gdiv(a, b) {
  const n = b[0] * b[0] + b[1] * b[1];
  const num = gmul(a, [b[0], -b[1]]);
  if (num[0] % n !== 0n || num[1] % n !== 0n) return null;
  return [num[0] / n, num[1] / n];
}
function gnorm(a) { return a[0] * a[0] + a[1] * a[1]; }
function gassoc(a, b) { // a ~ b up to units {±1, ±i}?
  return gdiv(a, b) !== null || gdiv(b, a) !== null ? true : false;
}
// prime element above split prime p (Cornacchia-free: sqrt(-1) then gcd chain)
function sqrtMinus1(p) {
  for (let g = 2n; g < p; g++) {
    let x = 1n, e = (p - 1n) / 4n, base = g % p;
    while (e > 0n) { if (e & 1n) x = x * base % p; base = base * base % p; e >>= 1n; }
    if ((x * x) % p === p - 1n) return x;
  }
  throw new Error('no sqrt-1 ' + p);
}
function gp(p) {
  const x = sqrtMinus1(p);
  let r0 = [p, 0n], r1 = [x % p, 1n];
  for (let g = 0; g < 200; g++) {
    const n1 = r1[0] * r1[0] + r1[1] * r1[1];
    if (n1 === p) return r1;
    const num0 = r0[0] * r1[0] + r0[1] * r1[1], num1 = -r0[0] * r1[1] + r0[1] * r1[0];
    const q0 = num0 / n1, q1 = num1 / n1;
    const qq0 = num0 - q0 * n1 > n1 / 2n ? q0 + 1n : q0, qq1 = num1 - q1 * n1 > n1 / 2n ? q1 + 1n : q1;
    const r2 = [r0[0] - qq0 * r1[0] + qq1 * r1[1], r0[1] - qq0 * r1[1] - qq1 * r1[0]];
    r0 = r1; r1 = r2[0] < 0n ? [-r2[0], -r2[1]] : r2;
  }
  throw new Error('gp fail ' + p);
}
function piExp(g, pi) { // exact exponent of prime element pi in g (g != 0)
  let a = 0, cur = [g[0], g[1]];
  for (;;) { const q = gdiv(cur, pi); if (!q) break; cur = q; a++; }
  return a;
}

const stats = { HMIN, HMAX, cand: 0, viol: {}, minR1: null, minR2: null, sqA: 0, sqB: 0, ms: 0 };
const t0 = Date.now();
for (let h = HMIN; h <= HMAX; h += 4) {
  for (const c of famBand(h)) {
    stats.cand++;
    const { t, b } = c;
    const k = h + 1;
    const A1 = BigInt(t) * BigInt(b) + BigInt(h * h);
    const A3 = A1 - 2n * BigInt(k) * BigInt(h * h);
    if (A3 >= 0n) { stats.viol['A3notNEG'] = (stats.viol['A3notNEG'] || 0) + 1; continue; }
    const y2 = BigInt(t + b) / 2n, y3 = BigInt(k * h) - y2;
    const Z3 = [-A3, BigInt(2 * h) * y3];          // |A3| + 2h*y3 i
    const th2 = BigInt(t) * BigInt(t) + BigInt(h * h);
    const bh2 = BigInt(b) * BigInt(b) + BigInt(h * h);
    const M = th2 * bh2;
    if (gnorm(Z3) !== M) { stats.viol['NZ3!=M'] = (stats.viol['NZ3!=M'] || 0) + 1; continue; }
    // factor both norms; all primes must be 1 mod 4 (no inert: gcd(t,h)=gcd(b,h)=1, no 2: odd)
    const fa = factorBig(th2), fb = factorBig(bh2);
    for (const [p] of fa) if (p % 4n !== 1n) stats.viol['inertOr2inA'] = (stats.viol['inertOr2inA'] || 0) + 1;
    for (const [p] of fb) if (p % 4n !== 1n) stats.viol['inertOr2inB'] = (stats.viol['inertOr2inB'] || 0) + 1;
    // greedy assignment: X = prod pi^x_p * pib^xb_p
    let X = [1n, 0n];
    for (const [p, e] of fa) {
      const pi = gp(p), pib = [pi[0], -pi[1]];
      const a = piExp(Z3, pi), ab = piExp(Z3, pib);   // a + ab = e_A + e_B (N(Z3) = M)
      const x = Math.min(a, e);                       // greedy: always feasible
      const xb = e - x;
      for (let i = 0; i < x; i++) X = gmul(X, pi);
      for (let i = 0; i < xb; i++) X = gmul(X, pib);
    }
    const Y = gdiv(Z3, X);
    if (!Y) { stats.viol['XnotDividing'] = (stats.viol['XnotDividing'] || 0) + 1; continue; }
    if (gnorm(X) !== th2) stats.viol['NX'] = (stats.viol['NX'] || 0) + 1;
    if (gnorm(Y) !== bh2) stats.viol['NY'] = (stats.viol['NY'] || 0) + 1;
    if (gmul(X, Y)[0] !== Z3[0] || gmul(X, Y)[1] !== Z3[1]) stats.viol['XY!=Z3'] = (stats.viol['XY!=Z3'] || 0) + 1;
    if (gassoc(X, [BigInt(t), BigInt(h)])) stats.viol['X~t+hi'] = (stats.viol['X~t+hi'] || 0) + 1;
    if (gassoc(X, [BigInt(t), -BigInt(h)])) stats.viol['X~t-hi'] = (stats.viol['X~t-hi'] || 0) + 1;
    if (gassoc(Y, [BigInt(b), BigInt(h)])) stats.viol['Y~b+hi'] = (stats.viol['Y~b+hi'] || 0) + 1;
    if (gassoc(Y, [BigInt(b), -BigInt(h)])) stats.viol['Y~b-hi'] = (stats.viol['Y~b-hi'] || 0) + 1;
    // X ~ X-conj  <=>  t^2+h^2 = square (or 2*square, impossible: odd)
    if (gassoc(X, [X[0], -X[1]])) { stats.viol['X~Xbar'] = (stats.viol['X~Xbar'] || 0) + 1; stats.sqA++; }
    if (gassoc(Y, [Y[0], -Y[1]])) { stats.viol['Y~Ybar'] = (stats.viol['Y~Ybar'] || 0) + 1; stats.sqB++; }
  }
}
stats.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(stats, null, 1) + '\n');
console.error(JSON.stringify(stats));
