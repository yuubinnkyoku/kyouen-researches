// pnegsmallg.js — PNEG small-EVEN-g emptiness scan extension (K3454)
//
// PNEG-CENSUS (K3444): den<0 region (sigma > h, t < sigma-h), even sigma.
// Observed minimum g = 2h-sigma is 10 for h <= 1000; the even g values
// {2,4,6,8,12,16} are EMPTY at h <= 1000 (gDist of pnegcensus-2-1000).
// This script direct-scans t for those small g over a much larger h
// range to extend the empirical emptiness bound (or find the first hit).
//
// For each (h, g): sigma = 2h-g, k = sigma-h = h-g, t in [1, k-1],
//   b = sigma*h*(k-t) / (sigma*h - g*t)  must be a positive integer,
//   b > t, t = b (mod 2) (root-2 integrality, sigma even); then
//   m = h*sigma, n = 2htb/sigma, MN system verified with BigInt.
// Deterministic; exact Number arithmetic (< 2^53), BigInt on every hit.

'use strict';

const HMIN = +(process.argv[2] || 2);
const HMAX = +(process.argv[3] || 1000);
const GS = (process.argv[4] || "2,4,6,8,12,16").split(",").map(Number);

const hits = [];
const perG = {};
for (const g of GS) perG[String(g)] = 0;
let candidates = 0;

for (let h = Math.max(HMIN, 2); h <= HMAX; h++) {
  for (const g of GS) {
    const k = h - g;
    if (k < 2) continue;
    const sig = 2 * h - g;
    const sh = sig * h;
    for (let t = 1; t <= k - 1; t++) {
      candidates++;
      const den = sh - g * t;
      const num = sh * (k - t);
      if (num % den !== 0) continue;
      const b = num / den;
      if (b <= t) continue;
      if ((b - t) % 2 !== 0) continue;
      const B = (x) => BigInt(x);
      const m = B(h) * B(sig);
      const tb = B(t) * B(b);
      const n = (2n * B(h) * tb) / B(sig);
      if (n <= 0n) throw new Error('n<=0');
      if (m + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch ' + [h, g, t, b]);
      if (m * n !== 2n * B(h * h) * tb) throw new Error('mn mismatch ' + [h, g, t, b]);
      if (m >= 2n * B(h * h)) throw new Error('Case A violated');
      perG[String(g)]++;
      if (hits.length < 40) hits.push({ h, sig, g, t, b, m: h * sig });
    }
  }
}

const totalHits = Object.values(perG).reduce((a, c) => a + c, 0);
console.log(JSON.stringify({ HMIN, HMAX, gs: GS, candidates, perG, totalHits, hits }, null, 1));
