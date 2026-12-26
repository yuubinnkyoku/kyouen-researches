// oddr1.js — ODD-R1-EXCLUSION empirical verification (K3455).
//
// ODD-R1-EXCLUSION (hand-proved, universal): no odd-sigma root-2 integral
// MN-solution is root-1 integral. Proof: root-1 integrality is
// 2h | tb + h^2 - m = tb - h*k (k = sigma-h). For odd sigma, h is even
// (ODD-H-EXCLUSION), k is odd, t+b is odd (root-2), so S = t+b-k is even.
// From (C) g*tb = sigma*h*S with g, sigma odd: v2(tb) = v2(h) + v2(S) >=
// v2(h)+1 > v2(h) = v2(h*k). Unequal 2-adic valuations force
// v2(tb - h*k) = v2(h), so 2h does NOT divide tb - h*k. QED.
//
// This script re-scans the FULL odd-sigma den>0 region (all odd sigma in
// [1, 2h-1], same loop shape as pnegoddp.js) and the den<0 census region
// (same loop shape as pnegodd.js), counting root-1 integral hits.
// Expected: ZERO in both populations. Every hit is BigInt-verified
// against the full MN system. Deterministic.
//
// modes: denpos (default) | denneg

'use strict';

const HMIN = +(process.argv[2] || 2);
const HMAX = +(process.argv[3] || 1000);
const MODE = process.argv[4] || "denpos";

let candidates = 0, hits = 0, r1Hits = 0, hOdd = 0;

for (let h = Math.max(HMIN, 2); h <= HMAX; h++) {
  for (let sig = 1; sig <= 2 * h - 1; sig += 2) { // odd sigma only
    const g = 2 * h - sig;              // odd, >= 1
    const k = sig - h;
    const sh = sig * h;
    const W = sh - g * k;              // = h^2+(h-g)^2 > 0
    let tLo, tHi;
    if (MODE === "denpos") {
      const pole = sh / g;
      const tPlus = (sh + Math.sqrt(sh * W)) / g;
      tLo = Math.max(1, Math.floor(pole) + 1, k + 1);
      tHi = Math.ceil(tPlus) - 1;
    } else {
      if (k < 2) continue;
      tLo = 1; tHi = k - 1;
    }
    for (let t = tLo; t <= tHi; t++) {
      candidates++;
      let den, num;
      if (MODE === "denpos") { den = g * t - sh; num = sh * (t - k); }
      else { den = sh - g * t; num = sh * (k - t); }
      if (den <= 0 || num <= 0) continue;
      if (num % den !== 0) continue;
      const b = num / den;
      if (b <= t) continue;
      if ((t + b) % 2 !== 1) continue; // root-2 integrality (sigma odd)
      const B = (x) => BigInt(x);
      const m = B(h) * B(sig), tb = B(t) * B(b);
      if ((2n * B(h) * tb) % B(sig) !== 0n) throw new Error('n not integer');
      const n = (2n * B(h) * tb) / B(sig);
      if (m + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch ' + [h, sig, t, b]);
      if (m * n !== 2n * B(h * h) * tb) throw new Error('mn mismatch ' + [h, sig, t, b]);
      if (m >= 2n * B(h * h)) throw new Error('Case A violated');
      if (h % 2 === 1) { hOdd++; throw new Error('ODD-H-EXCLUSION violated ' + [h, sig, t, b]); }
      hits++;
      if ((t * b + h * h - h * sig) % (2 * h) === 0) {
        r1Hits++;
        console.error('ODD-R1-EXCLUSION VIOLATED: ' + [h, sig, t, b].join(','));
      }
    }
  }
}

console.log(JSON.stringify({ HMIN, HMAX, mode: MODE, candidates, hits, r1Hits, hOdd }));
