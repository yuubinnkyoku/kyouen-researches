#!/usr/bin/env node
// qparam-eq.js — census of the Diophantine equation q0 = q1 over ALL
// divisors F of N = kQ (not just window-passing candidates), Family A
// (h === 3 mod 4). q0 = q1 is the necessary condition of danger case (a)
// for the finite law R >= 4R(Q) (M = Q*q^2 with q prime outside Q).
// For each solution we record the window flags to see which condition
// kills it: F>=2k? F^2<N? 1<=v2(F)<=v2(k)-1? gcd(F-1,h)=1? t>k? b<h^2?
// Usage: node qparam-eq.js HMIN HMAX OUT.json
'use strict';
const { factorBig, gcdBig } = require('./lib-extra.js');
const fs = require('fs');

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3]);
const OUT = process.argv[4];
if (!HMAX || !OUT) { console.error('usage: node qparam-eq.js HMIN HMAX OUT.json'); process.exit(1); }

const stats = { HMIN, HMAX, bands: 0, divs: 0, eq: 0, eqCases: [], ms: 0 };
const t0 = Date.now();

for (let h = HMIN; h <= HMAX; h += 4) {
  const k = BigInt(h + 1), H = BigInt(h);
  const Q = 2n * H * H + 2n * H + 1n;
  const N = k * Q;
  let fac;
  try { fac = factorBig(N); } catch (e) { continue; }
  const fQ = [];
  {
    let q = Q;
    for (const [p, e] of fac) { let c = 0; while (q % p === 0n) { q /= p; c++; } if (c) fQ.push([p, c]); }
  }
  const ps = [...fac.entries()];
  const divs = [];
  (function rec(i, d) {
    if (i === ps.length) { divs.push(d); return; }
    const [p, e] = ps[i];
    for (let j = 0; j <= e; j++) rec(i + 1, d * p ** BigInt(j));
  })(0, 1n);
  stats.bands++; stats.divs += divs.length;
  let v2k = 0n, kk = k;
  while (kk % 2n === 0n) { kk /= 2n; v2k++; }
  for (const F of divs) {
    if (F <= k) continue; // need t = F-k >= 1 for u = t^2+h^2 to be the band form
    // d = Q-part of F, c = F/d
    let d = 1n;
    for (const [p, e] of fQ) {
      let phi = 0n, ff = F;
      while (ff % p === 0n) { ff /= p; phi++; }
      d *= p ** phi;
    }
    const c = F / d;
    const q0 = c * c * d - 2n * k * c + Q / d;
    const q1 = (k / c) * (k / c) * (Q / d) - 2n * k * (k / c) + d;
    if (q0 !== q1) continue;
    stats.eq++;
    const G = N / F;
    let v2F = 0n, ff = F;
    while (ff % 2n === 0n) { ff /= 2n; v2F++; }
    const flags = {
      Fge2k: F >= 2n * k,
      F2ltN: F * F < N,
      v2ok: v2F >= 1n && v2F <= v2k - 1n,
      gcdok: gcdBig(F - 1n, H) === 1n,
      tgtk: F - k > k,
      blth2: G - k < H * H,
    };
    if (stats.eqCases.length < 50) {
      stats.eqCases.push({ h, F: F.toString(), c: c.toString(), d: d.toString(), q: q0.toString(), flags });
    }
  }
}
stats.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(stats, null, 1) + '\n');
console.error(JSON.stringify({ HMIN, HMAX, eq: stats.eq, bands: stats.bands, ms: stats.ms }));
