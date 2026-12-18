#!/usr/bin/env node
// fam20_density.js - finite-support census for the size-20 family (m = p^2)
// failure density. Enumerates primes p = 1 mod 4 <= limit via (u,v) pairs
// (u > v > 0), applies the K2617 criterion in EXACT integer arithmetic
// (BigInt; b^2 >= 15 a^2), and reports the running failure fraction against
// the asymptotic prediction 4/pi * atan(1/sqrt(15)) derived from Hecke
// equidistribution of Gaussian prime arguments.
// Independent re-derivation (definition of (a,b) only, no kit imports).
// Usage: node fam20_density.js <limit1> [limit2 ...]
"use strict";
const targets = process.argv.slice(2).map(Number);
const NMAX = Math.max(...targets);
const n = NMAX + 1;
const sieve = new Uint8Array(n);
sieve.fill(1); sieve[0] = 0; sieve[1] = 0;
for (let i = 2; i * i < n; i++) if (sieve[i]) for (let j = i * i; j < n; j += i) sieve[j] = 0;
const perTarget = new Map(targets.map(t => [t, { total: 0, fail: 0 }]));
let count = 0;
const small = [];
for (let u = 1; u * u < n; u++) {
  for (let v = 1; v < u; v++) {
    const p = u * u + v * v;
    if (p > NMAX) break;
    if (!sieve[p]) continue;
    const x = Math.abs(u * u - v * v), y = 2 * u * v;
    const a = Math.min(x, y), b = Math.max(x, y);
    // exact: t = b/a >= sqrt(15)  iff  b^2 >= 15 a^2
    const fail = BigInt(b) * BigInt(b) >= 15n * BigInt(a) * BigInt(a);
    count++;
    for (const [cut, o] of perTarget) {
      if (p <= cut) { o.total++; if (fail) o.fail++; }
    }
    if (p <= 400 && fail) small.push({ p, u, v, a, b });
  }
}
const D = 4 / Math.PI * Math.atan(1 / Math.sqrt(15));
const rows = targets.map(cut => {
  const o = perTarget.get(cut);
  return { limit: cut, pythagorean_primes: o.total, failures: o.fail,
    fraction: o.fail / o.total, asymptotic: D, absdiff: Math.abs(o.fail / o.total - D) };
});
console.log(JSON.stringify({
  schema: "fam20-density-census-1",
  criterion: "b^2 >= 15 a^2 (exact BigInt integer form of t = b/a >= sqrt(15))",
  asymptotic_density: D,
  asymptotic_density_expr: "4/pi*atan(1/sqrt(15)) = 2 - 4/pi*atan(sqrt(15))",
  census: rows,
  total_enumerated: count,
  small_failures_p_le_400: small
}, null, 1));