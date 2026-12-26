#!/usr/bin/env node
// z3free-check.js — machine verification of the Z3-FACTOR-FREE hand proof.
//
// THEOREM (hand proof in the K item), Family A j=1 candidate (h,t,b),
// k=h+1, window F=t+k >= 2k, primitivity (=> gcd(t,h)=gcd(b,h)=1, b<h^2):
//   (t+hi) | Z3  =>  D | kt-h^2      (never: 0 < kt-h^2 < D)
//   (t-hi) | Z3  =>  D | kt+b-kh     (never: 0 < kt+b-kh < D)
//   (b+hi) | Z3  =>  E | kb-h^2      (never: 0 < kb-h^2 < E)
//   (b-hi) | Z3  =>  E | kb+t-kh     (never: 0 < kb+t-kh < E)
// where D = t^2+h^2, E = b^2+h^2, Z3 = |A3| + 2h*y3*i,
// A3 = A1-2kh^2 < 0, y3 = kh - y2.  Each line comes from reducing one part
// of the two-part Gaussian divisibility test mod the corner norm; the
// reduced part is 2*h^2 * (the small quantity), coprime to the norm.
//
// This script checks the ACTUAL divisibility (exact Gaussian division) and
// the four small-quantity punchlines for every candidate, and asserts that
// both are false everywhere (mismatch would expose an algebra error).
// Usage: node z3free-check.js HMIN HMAX OUT.json
'use strict';
const { famBand, classPointsConic } = require('./conic-class.js');
const fs = require('fs');

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3] || 9999);
const OUT = process.argv[4];

// direct test: does (x + yi) divide gamma = (O, I) in Z[i]?
// (x+yi) | gamma <=> x^2+y^2 | O*x + I*y  and  x^2+y^2 | I*x - O*y
// (multiply gamma by conj(x+yi): (O+Ii)(x-yi) = (Ox+Iy) + (Ix-Oy)i, both parts
//  must be divisible by x^2+y^2)
function gdivides(x, y, O, I) {
  const n = x * x + y * y;
  return (O * x + I * y) % n === 0n && (I * x - O * y) % n === 0n;
}

const stats = { HMIN, HMAX, cand: 0, mismatches: {}, hits: {}, r1odd: 0, r2odd: 0, ms: 0 };
const t0 = Date.now();
outer:
for (let h = HMIN; h <= HMAX; h += 4) {
  for (const cand of famBand(h)) {
    stats.cand++;
    const { t, b } = cand;
    const k = h + 1;
    const A1 = BigInt(t) * BigInt(b) + BigInt(h * h);
    const A3 = A1 - 2n * BigInt(k) * BigInt(h * h);
    if (A3 >= 0n) { stats.mismatches['A3notNEG'] = (stats.mismatches['A3notNEG'] || 0) + 1; continue; }
    const O = -A3, I = BigInt(2 * h) * BigInt(k * h - (t + b) / 2); // Z3 = |A3| + 2h*y3 i
    const th2 = BigInt(t) * BigInt(t) + BigInt(h * h);
    const bh2 = BigInt(b) * BigInt(b) + BigInt(h * h);
    // four direct divisibility tests
    const d1 = gdivides(BigInt(t), BigInt(h), O, I);        // (t+hi) | Z3 ?
    const d2 = gdivides(BigInt(t), -BigInt(h), O, I);       // (t-hi) | Z3 ?
    const d3 = gdivides(BigInt(b), BigInt(h), O, I);        // (b+hi) | Z3 ?
    const d4 = gdivides(BigInt(b), -BigInt(h), O, I);       // (b-hi) | Z3 ?
    // four explicit integer punchlines from the hand proof
    const c1 = (BigInt(k) * BigInt(t) - BigInt(h * h)) % th2 === 0n;   // kt-h^2
    const c2 = (BigInt(k) * BigInt(t) + BigInt(b) - BigInt(k) * BigInt(h)) % th2 === 0n; // kt+b-kh
    const c3 = (BigInt(k) * BigInt(b) - BigInt(h * h)) % bh2 === 0n;   // kb-h^2
    const c4 = (BigInt(k) * BigInt(b) + BigInt(t) - BigInt(k) * BigInt(h)) % bh2 === 0n; // kb+t-kh
    const pairs = [[d1, c1, 't+hi'], [d2, c2, 't-hi'], [d3, c3, 'b+hi'], [d4, c4, 'b-hi']];
    for (const [d, c, name] of pairs) {
      if (d !== c) stats.mismatches['eqv_' + name] = (stats.mismatches['eqv_' + name] || 0) + 1;
      if (d) stats.hits['div_' + name] = (stats.hits['div_' + name] || 0) + 1;
      if (c) stats.hits['cond_' + name] = (stats.hits['cond_' + name] || 0) + 1;
    }
    // square check: t^2+h^2 or b^2+h^2 a perfect square <=> r odd (coprime legs)
    const sq = n => { let x = BigInt(Math.floor(Math.sqrt(Number(n)))); while (x * x < n) x++; while (x * x > n) x--; return x * x === n; };
    if (sq(th2)) { stats.r1odd++; if (stats.r1odd < 4) console.error('t2+h2 SQUARE h=' + h + ' t=' + t); }
    if (sq(bh2)) { stats.r2odd++; if (stats.r2odd < 4) console.error('b2+h2 SQUARE h=' + h + ' b=' + b); }
  }
}
stats.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(stats, null, 1) + '\n');
console.error(JSON.stringify(stats));
