// pnegoddp.js — ODD-sigma den>0 region scan (K3454)
//
// The third unscanned population: MN-solutions with h | m, sigma ODD
// (root-2 integrality <=> t+b odd), den>0 side (t > pole = sig*h/g),
// b > t >= 1. All published censuses (K3440 R2-COUNT canonical,
// K3444 PNEG-CENSUS den<0) scan even sigma only.
//
// For each (h, odd sigma in [1, 2h-1]), g = 2h-sigma (odd >= 1),
// k = sigma-h, W = h^2+(h-g)^2 = sigma*h - g*k:
//   t in [tLo, tHi], tLo = max(1, floor(pole)+1, k+1),
//   pole = sigma*h/g, tHi = ceil((sigma*h + sqrt(sigma*h*W))/g) - 1
//   (b > t <=> g*t^2 - 2*sigma*h*t + sigma*h*k < 0 <=> t- < t < t+).
//   b = sigma*h*(t-k)/(g*t - sigma*h) integer, b > t, t+b odd.
//   BigInt MN verification on every hit. Deterministic.

'use strict';
const HMIN = +(process.argv[2] || 2), HMAX = +(process.argv[3] || 1000);
const rows = [];
const COUNT_ONLY = process.argv[4] === "count";
let candidates = 0, hOdd = 0, nTotal = 0, nGtH = 0;
for (let h = Math.max(HMIN, 2); h <= HMAX; h++) {
  for (let sig = 1; sig <= 2 * h - 1; sig += 2) {
    const g = 2 * h - sig;
    const k = sig - h;
    const sh = sig * h;
    const W = sh - g * k;            // = h^2+(h-g)^2 > 0
    const pole = sh / g;
    const tPlus = (sh + Math.sqrt(sh * W)) / g;
    const tLo = Math.max(1, Math.floor(pole) + 1, k + 1);
    const tHi = Math.ceil(tPlus) - 1;
    for (let t = tLo; t <= tHi; t++) {
      candidates++;
      const den = g * t - sh;
      if (den <= 0) continue;
      const num = sh * (t - k);
      if (num <= 0) continue;
      if (num % den !== 0) continue;
      const b = num / den;
      if (b <= t) continue;
      if ((t + b) % 2 !== 1) continue;
      const B = (x) => BigInt(x);
      const m = B(h) * B(sig);
      const tb = B(t) * B(b);
      if ((2n * B(h) * tb) % B(sig) !== 0n) throw new Error('n not integer');
      const n = (2n * B(h) * tb) / B(sig);
      if (m + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch ' + [h, sig, t, b]);
      if (m * n !== 2n * B(h * h) * tb) throw new Error('mn mismatch ' + [h, sig, t, b]);
      if (m >= 2n * B(h * h)) throw new Error('Case A violated');
      if (h % 2 === 1) hOdd++;
      if (!COUNT_ONLY && rows.length < 50000) rows.push({ h, sig, g, t, b, tGtH: t > h, m: h * sig });
      if (COUNT_ONLY) { nTotal++; if (t > h) nGtH++; }
    }
  }
}
console.log(JSON.stringify({ HMIN, HMAX, candidates, total: COUNT_ONLY ? nTotal : rows.length, tGtH: COUNT_ONLY ? nGtH : undefined, hOdd, rows: COUNT_ONLY ? [] : rows }, null, 1));
