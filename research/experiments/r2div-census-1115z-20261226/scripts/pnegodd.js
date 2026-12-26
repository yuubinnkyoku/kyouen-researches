// pnegodd.js — PNEG-ODD census: the odd-sigma den<0 region (K3454)
//
// The published PNEG census (K3444 pnegcensus.js) scans only EVEN sigma.
// The ODD-sigma den<0 region (sigma odd, root-2 integrality <=> t+b odd)
// was never scanned. This script scans it directly.
//
// ODD-H-EXCLUSION (hand-proved, universal): no odd-sigma den<0 root-2
// integral solution exists at h odd. Proof: g*tb = sigmah*S with
// S = t+b-(sig-h); at h odd, k = sig-h is even, so S = t+b-k is odd
// (t+b odd by integrality); reducing mod 2 (g, sig odd) gives
// tb = h*S = 1 mod 2, so t,b both odd, so t+b even - contradiction.
// Hence only h even can bear solutions (census mode still scans h odd
// to keep the empirical confirmation; small mode skips it).
//
// For each h, odd sigma in (h, 2h-2], g = 2h-sigma (odd), k = sigma-h,
// t in [1, k-1]: b = sigma*h*(k-t)/(sigma*h - g*t) must be a positive
// integer, b > t, t+b odd; n = 2htb/sigma integral automatically
// ((C) mod sigma => sigma | 2htb), BigInt-verified with the full MN
// system and Case A on every hit. Deterministic; exact Number arithmetic.

'use strict';

const HMIN = +(process.argv[2] || 2);
const HMAX = +(process.argv[3] || 1000);
const MODE = process.argv[4] || "census"; // census = all odd sigma; small = odd g <= 17

const rows = [];
const gDist = {};
let candidates = 0, hOddChecked = 0, hOddHits = 0;

for (let h = Math.max(HMIN, 2); h <= HMAX; h++) {
  if (h % 2 === 1) { hOddChecked++; if (MODE === "small") continue; }
  for (let sig = h + 1; sig <= 2 * h - 1; sig++) {
    if (sig % 2 === 0) continue;      // odd sigma only
    const g = 2 * h - sig;            // odd
    if (MODE === "small" && g > 17) continue;
    const k = sig - h;
    if (k < 2) continue;
    const sh = sig * h;
    for (let t = 1; t <= k - 1; t++) {
      candidates++;
      const den = sh - g * t;         // > 0 in this range
      const num = sh * (k - t);
      if (num % den !== 0) continue;
      const b = num / den;
      if (b <= t) continue;
      if ((t + b) % 2 !== 1) continue; // root-2 integrality (sigma odd)
      const B = (x) => BigInt(x);
      const m = B(h) * B(sig);
      const tb = B(t) * B(b);
      if ((2n * B(h) * tb) % B(sig) !== 0n) throw new Error('n not integer');
      const n = (2n * B(h) * tb) / B(sig);
      if (n <= 0n) throw new Error('n<=0');
      if (m + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch ' + [h, sig, t, b]);
      if (m * n !== 2n * B(h * h) * tb) throw new Error('mn mismatch ' + [h, sig, t, b]);
      if (m >= 2n * B(h * h)) throw new Error('Case A violated');
      if (h % 2 === 1) hOddHits++;
      gDist[String(g)] = (gDist[String(g)] || 0) + 1;
      if (rows.length < 400) rows.push({ h, sig, g, t, b, m: h * sig });
    }
  }
}

// TB-EXACT (K3453) per-row checks on every hit (population-free theorem)
function vpf(x, p) { let v = 0; while (x % p === 0) { x /= p; v++; } return v; }
function primesOfF(h) { const ps = []; let x = h; for (let p = 2; p * p <= x; p++) { if (x % p === 0) { ps.push(p); while (x % p === 0) x /= p; } } if (x > 1) ps.push(x); return ps; }
function gcdf(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
let tbxIdViol = 0, tbxIffViol = 0, tbxLocViol = 0, tbxAutoViol = 0, tbxDEqH = 0;
for (const r of rows) {
  const h = r.h, sig = r.sig, t = r.t, b = r.b;
  const g = 2 * h - sig, k = sig - h, S = t + b - k;
  let failed = false, locusNonempty = false;
  for (const p of primesOfF(h)) {
    const a = vpf(h, p), vs = vpf(sig, p), vg = vpf(g, p), vS = vpf(S, p), vtb = vpf(t * b, p);
    if (vtb !== a + vs - vg + vS) tbxIdViol++;
    const fail = vtb < a, exact = vg > vs + vS; if (fail !== exact) tbxIffViol++;
    const locus = (p === 2) ? (vs >= a + 1) : (vs >= a); if (fail && !locus) tbxLocViol++;
    if (locus) locusNonempty = true; if (fail) failed = true;
  }
  if (!locusNonempty && failed) tbxAutoViol++;
  if (gcdf(t * b, h) === h) tbxDEqH++;
}
const tbx = { idViol: tbxIdViol, iffViol: tbxIffViol, locViol: tbxLocViol, autoViol: tbxAutoViol, dEqH: tbxDEqH };
const total = Object.values(gDist).reduce((a, c) => a + c, 0);
console.log(JSON.stringify({ HMIN, HMAX, mode: MODE, candidates, total, hOddChecked, hOddHits, gDist, tbx, rows }, null, 1));
