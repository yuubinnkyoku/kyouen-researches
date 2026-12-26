// gcdexact.js — GCD-EXACT corollary verifier
//
// Corollary of GCD-REFINE (K3443): h1 = h/d | sigma and h1 | h, so
// h1 | gcd(sigma, h). Hence gcd(tb, h) >= h / gcd(sigma, h), and
// in particular gcd(sigma, h) = 1  =>  gcd(tb, h) = h exactly.
// This explains the observed dominance of gcd(tb,h) = h (94.7% of
// canonical root-2 integral solutions, h=2..120).
//
// This script enumerates the canonical (b > t > h, t = b mod 2) Case-A
// root-2 integral MN solutions via the divisor census (K3440/K3443
// DIV-CENSUS route) and cross-tabulates d = gcd(tb,h) against
// e = gcd(sigma, h).
//
// Deterministic; BigInt MN verification of every row.

'use strict';

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

const HMIN = +(process.argv[2] || 2), HMAX = +(process.argv[3] || 120);

let total = 0, dEqH = 0, dLtH = 0;
let e1 = 0;               // gcd(sigma,h) = 1
let dLtH_with_e1 = 0;     // violations of the corollary (must be 0)
let dLtH_eMax = 0, dLtH_eSum = 0;
const dLtH_ex = [];
let mnChecked = 0;

for (let h = HMIN; h <= HMAX; h++) {
  for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
    const g = 2 * h - sig;
    const N = h * sig * ((sig - h) * (sig - h) + h * h);
    // d1 = g*t - sig*h must be > 0 and t > h => d1 > g*h - sig*h = h(2h-sig) - sig*h... 
    // t > h <=> d1 > h(g - sig) = 2h(h - sig); for sig >= h this is <= 0.
    const d1Min = Math.max(1, 2 * h * (h - sig) + 1);
    for (let d1 = d1Min; d1 * d1 < N; d1++) {
      if (N % d1 !== 0) continue;
      const d2 = N / d1;
      if ((d1 + sig * h) % g !== 0) continue;
      if ((d2 + sig * h) % g !== 0) continue;
      if ((d1 - d2) % (2 * g) !== 0) continue;
      const t = (d1 + sig * h) / g;
      const b = (d2 + sig * h) / g;
      if (t <= h || b <= t) continue;
      if ((b - t) % 2 !== 0) continue;
      // canonical Case-A root-2 integral solution; verify MN with BigInt
      const B = (x) => BigInt(x);
      const m = h * sig;
      const tb = B(t) * B(b);
      const n = (2n * B(h) * tb) / B(sig);
      if (B(m) + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch');
      if (B(m) * n !== 2n * B(h * h) * tb) throw new Error('mn mismatch');
      mnChecked++;
      const d = gcd(t * b, h);
      const e = gcd(sig, h);
      total++;
      if (d === h) dEqH++; else {
        dLtH++;
        dLtH_eSum += e;
        if (e > dLtH_eMax) dLtH_eMax = e;
        if (e === 1) { dLtH_with_e1++; if (dLtH_ex.length < 8) dLtH_ex.push({ h, sig, t, b, d, e }); }
        else if (dLtH_ex.length < 8) dLtH_ex.push({ h, sig, t, b, d, e });
      }
      if (e === 1) e1++;
    }
  }
}

// also verify the lower bound d >= h/e for every row (implied by h1 | e)
// h1 = h/d must divide e:
let h1DivE_viol = 0;
for (let h = HMIN; h <= HMAX; h++) {
  for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
    const g = 2 * h - sig;
    const N = h * sig * ((sig - h) * (sig - h) + h * h);
    const d1Min = Math.max(1, 2 * h * (h - sig) + 1);
    for (let d1 = d1Min; d1 * d1 < N; d1++) {
      if (N % d1 !== 0) continue;
      const d2 = N / d1;
      if ((d1 + sig * h) % g !== 0 || (d2 + sig * h) % g !== 0) continue;
      if ((d1 - d2) % (2 * g) !== 0) continue;
      const t = (d1 + sig * h) / g, b = (d2 + sig * h) / g;
      if (t <= h || b <= t || (b - t) % 2 !== 0) continue;
      const d = gcd(t * b, h), e = gcd(sig, h);
      if (e % (h / d) !== 0) h1DivE_viol++;
    }
  }
}

console.log(JSON.stringify({
  HMIN, HMAX,
  total, dEqH, dLtH,
  e1_count: e1,
  e1_share: total ? +(100 * e1 / total).toFixed(2) : 0,
  dEqH_share: total ? +(100 * dEqH / total).toFixed(2) : 0,
  dLtH_with_e1: dLtH_with_e1,
  dLtH_eMax: dLtH_eMax,
  h1DivE_viol,
  mnChecked,
  dLtH_ex: dLtH_ex.slice(0, 6),
}, null, 1));
