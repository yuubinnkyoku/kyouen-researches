// g1slice.js — G1-SLICE: the odd-sigma sigma=2h-1 (g=1) slice of the
// den>0 region (K3455).
//
// By R2-ODD-CENSUS (K3454) with g = 1, the sigma = 2h-1 slice solutions
// (b > t >= 1, t+b odd, den = t - sigma*h > 0) correspond bijectively to
// divisor pairs (X, Y) of C = h*sigma*W with X < Y, X + Y odd, where
// W = (sigma-h)^2 + h^2 = 2h^2 - 2h + 1, t = X + sigma*h, b = Y + sigma*h.
// The congruence X = -sigma*h (mod g) is trivial at g = 1.
//
// G1-SLICE (universal, hand-proved):
//   h odd  => N(h) = 0            (C odd => X+Y even; = ODD-H-EXCLUSION)
//   h even => N(h) = d(ho)*d(2h-1)*d(W),  ho = h / 2^v2(h), W = 2h^2-2h+1
//     (X+Y odd <=> exactly one of X, Y is odd <=> the pair is counted by
//      its odd member; odd divisors of C = ho*(2h-1)*W are in bijection
//      with valid pairs, since the three parts are pairwise coprime and
//      v2(C) = v2(h) >= 1 forces C/X even for every odd divisor X.
//      NOTE: floor(d(C)/2) OVERCOUNTS - the 2-power can split between
//      X and Y, making both even; the odd-member count is exact.)
//   G1-NONEMPTY: N(h) >= 4 for every even h >= 2 (d(2h-1), d(W) >= 2).
//
// Three-way per-h verification:
//   (a) closed form from factorizations of the three coprime parts
//   (b) divisor-pair enumeration (every hit BigInt-verified against the
//       full MN system + root-2 + Case A + den>0 + b>t)
//   (c) independent direct t-scan (same loop shape as pnegoddp.js)
// Also checks root-1 integrality 2h | tb + h^2 - m on every hit
// (ODD-R1-EXCLUSION predicts ZERO root-1 integral hits).
// Deterministic; exact Number arithmetic (< 2^53), BigInt on every hit.

'use strict';

const HMIN = +(process.argv[2] || 2);
const HMAX = +(process.argv[3] || 1000);

function divisorsOf(x) { // trial division; x >= 1
  const ds = [];
  for (let p = 2; p * p <= x; p++) {
    while (x % p === 0) { ds.push(p); x /= p; }
  }
  if (x > 1) ds.push(x);
  // build all divisors from prime factorization
  const divs = [1];
  const cnt = {};
  for (const p of ds) cnt[p] = (cnt[p] || 0) + 1;
  let all = [1];
  for (const [ps, c] of Object.entries(cnt)) {
    const p = +ps, next = [];
    for (const d of all) { let v = 1; for (let e = 0; e <= c; e++) { next.push(d * v); v *= p; } }
    all = next;
  }
  return all;
}
function dCount(x) { return divisorsOf(x).length; }

const rows = [];
let hOddSkipped = 0, mismatches = 0, evenPairs = 0, r1Hits = 0, totalSol = 0;
let sumForm = 0;

for (let h = Math.max(HMIN, 2); h <= HMAX; h++) {
  const sig = 2 * h - 1, k = h - 1, W = 2 * h * h - 2 * h + 1;
  const sh = sig * h, C = h * sig * W;
  if (h % 2 === 1) { hOddSkipped++; continue; } // N=0 by G1-SLICE / ODD-H-EXCLUSION
  // (a) closed form
  let ho = h; while (ho % 2 === 0) ho /= 2;
  const dC = dCount(ho) * dCount(2 * h - 1) * dCount(W);
  const Nform = dC;
  sumForm += Nform;
  // (b) divisor-pair enumeration
  const divs = divisorsOf(h).flatMap(a => divisorsOf(2 * h - 1).flatMap(b2 => divisorsOf(W).map(w => a * b2 * w)));
  let Ndiv = 0;
  const sqrtC = Math.sqrt(C);
  for (const X of divs) {
    if (X >= sqrtC) continue;
    const Y = C / X;
    if (X * Y !== C) continue; // guard (should not happen: X | C)
    if ((X + Y) % 2 !== 1) { evenPairs++; continue; } // both-even pair (2-power split): correctly excluded
    const t = X + sh, b = Y + sh;
    const B = (x) => BigInt(x);
    const m = B(h) * B(sig), tb = B(t) * B(b);
    const n = (2n * B(h) * tb) / B(sig);
    if ((2n * B(h) * tb) % B(sig) !== 0n) throw new Error('n not integer ' + [h, t, b]);
    if (m + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch ' + [h, t, b]);
    if (m * n !== 2n * B(h * h) * tb) throw new Error('mn mismatch ' + [h, t, b]);
    if (m >= 2n * B(h * h)) throw new Error('Case A violated ' + h);
    if (t + b !== X + Y + 2 * sh || (t + b) % 2 !== 1) throw new Error('parity ' + h);
    if ((t * b + h * h - h * sig) % (2 * h) === 0) { r1Hits++; throw new Error('ODD-R1-EXCLUSION violated ' + [h, sig, t, b]); }
    Ndiv++;
  }
  // (c) direct t-scan
  let Nscan = 0;
  const tHi = Math.ceil(sh + Math.sqrt(sh * W)) - 1;
  for (let t = sh + 1; t <= tHi; t++) {
    const den = t - sh; if (den <= 0) continue;
    const num = sh * (t - k); if (num <= 0) continue;
    if (num % den !== 0) continue;
    const b = num / den;
    if (b <= t) continue;
    if ((t + b) % 2 !== 1) continue;
    const B = (x) => BigInt(x);
    const m = B(h) * B(sig), tb = B(t) * B(b);
    const n = (2n * B(h) * tb) / B(sig);
    if (m + n !== B(t + h) * B(b + h)) throw new Error('scan m+n ' + [h, t, b]);
    if (m * n !== 2n * B(h * h) * tb) throw new Error('scan mn ' + [h, t, b]);
    if ((t * b + h * h - h * sig) % (2 * h) === 0) { r1Hits++; throw new Error('scan ODD-R1-EXCLUSION violated ' + [h, sig, t, b]); }
    Nscan++;
  }
  const match = (Nform === Ndiv && Ndiv === Nscan);
  if (!match) mismatches++;
  totalSol += Nscan;
  if (rows.length < 400) rows.push({ h, sig, dC, Nform, Ndiv, Nscan, match });
}

console.log(JSON.stringify({ HMIN, HMAX, hOddSkipped, mismatches, evenPairs, r1Hits, totalSol, sumForm, rows }, null, 1));
