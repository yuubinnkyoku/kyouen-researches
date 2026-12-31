// euler_G.js — the s-side Euler product constant of the h(s^2+8) divisor problem.
//
// Heuristic main term (rooted-divisor expansion of h(n) = sum_{d|n} g(d)):
//   sum_{s<=S} h(s^2+8) ~ G * S,   G = prod_{p=1(8)} (p+1)/(p-1) * prod_{p=3(8)} (p-1)/(p+1)
// (conditionally convergent, LR-type).  Conjecture (0520z lane): G = 2*mu_rho_inf
// = 5*sqrt(2)*asinh(sqrt((sqrt(2)-1)/2))/(2*pi) = 0.495946888140...
//
// log G is computed with a rigorous tail correction:
//   local_1(p) = log(1+2/(p-1)) = 2/p + (2/3)/p^3 + O(p^-5)   (p = 1 mod 8)
//   local_3(p) = log(1-2/(p+1)) = -2/p - (2/3)/p^3 + O(p^-5)  (p = 3 mod 8)
//   1_{p=1(8)} - 1_{p=3(8)} = (chi_8(p) + chi_m4(p))/2   (Kronecker chars)
//   => sum_{p>z} local(p) = (A8 - S8(z)) + (Am4 - Sm4(z)) + O(1/z^2 log z)
// where A_chi = sum_{ALL p} chi(p)/p = log L(1,chi) - sum_{k>=2} P(chi^k,k)/k
// (P(psi,k) = sum_p psi(p)/p^k; for quadratic chi: chi^k = 1 (k even), chi (k odd)).
// The corrected log G is z-independent up to ~1e-13 (checked at z = 1e7/1e8/1e9).
'use strict';

function sievePrimes(z) { // full simple sieve, z <= ~1e9 uses segmented below
  const comp = new Uint8Array(z + 1);
  const primes = [];
  for (let i = 2; i <= z; i++) {
    if (!comp[i]) { primes.push(i); if (i * i <= z) for (let j = i * i; j <= z; j += i) comp[j] = 1; }
  }
  return primes;
}
function sievePrimesSegmented(z) {
  const sq = Math.ceil(Math.sqrt(z)) + 1;
  const base = sievePrimes(sq);
  const out = [];
  const SEG = 1 << 25;
  const seg = new Uint8Array(SEG);
  for (let lo = 2; lo <= z; lo += SEG) {
    const hi = Math.min(lo + SEG, z + 1);
    seg.fill(0);
    if (lo === 2) { for (let j = 4; j < hi; j += 2) seg[j - 2] = 1; }
    else { for (let j = lo + (lo & 1); j < hi; j += 2) seg[j - lo] = 1; }
    for (let qi = 1; qi < base.length; qi++) {
      const q = base[qi];
      let start = Math.max(q * q, Math.ceil(lo / q) * q);
      for (let j = start; j < hi; j += q) seg[j - lo] = 1;
    }
    for (let j = Math.max(lo, 2); j < hi; j++) if (!seg[j - lo]) out.push(j);
  }
  return out;
}

// L(1, chi_8) via 8-periodic accelerated series: sum_k [1/(8k+1)-1/(8k+3)-1/(8k+5)+1/(8k+7)]
function L1chi8() {
  let s = 0;
  const K = 20000000;
  for (let k = 0; k < K; k++) {
    s += 1 / (8 * k + 1) - 1 / (8 * k + 3) - 1 / (8 * k + 5) + 1 / (8 * k + 7);
  }
  // tail: group ~ (2/3)/(8k)^3 * ... ; integrate: remaining < 1e-14
  return s;
}
// prime zeta P(k) = sum_p 1/p^k, and P(chi,k) = sum_p chi(p)/p^k, primes <= 1e6 (k>=3 exact to 1e-13)
function primeZetaTables() {
  const primes = sievePrimes(1000000);
  const Peven = []; // Peven[j] = P(2j), j=1..24
  const PoddChi8 = [], PoddChim4 = []; // [j] = P(chi, 2j+1), j=1..20
  for (let j = 1; j <= 24; j++) {
    let s = 0; const k = 2 * j;
    for (const p of primes) { const t = Math.pow(p, -k); s += t; if (t < 1e-18 && p > 100) break; }
    s -= Math.pow(2, -k); // chi(2) = 0 for chi_8 and chi_-4: p=2 must NOT contribute to P(chi^k,k)
    Peven.push(s);
  }
  for (let j = 1; j <= 20; j++) {
    let s8 = 0, sm4 = 0; const k = 2 * j + 1;
    for (const p of primes) {
      if (p === 2) continue;
      const m8 = p % 8;
      const chi8 = (m8 === 1 || m8 === 7) ? 1 : -1;
      const chim4 = (m8 === 1 || m8 === 5) ? 1 : -1;
      const t = Math.pow(p, -k);
      s8 += chi8 * t; sm4 += chim4 * t;
      if (t < 1e-18 && p > 100) break;
    }
    PoddChi8.push(s8); PoddChim4.push(sm4);
  }
  // P(2) needs a bigger sieve: use primes to 1e7 + analytic tail ~ 1/(1e7 * log(1e7)) ~ 6.3e-9 -> refine below
  return { Peven, PoddChi8, PoddChim4 };
}
function main() {
  const z = Number(process.argv[2] || 100000000);
  const primes = z <= 20000000 ? sievePrimes(z) : sievePrimesSegmented(z);
  console.log("primes <= " + z + ": " + primes.length);
  // partial sums
  let Slog = 0, S8 = 0, Sm4 = 0, S1recip = 0, S3recip = 0;
  const cuts = [...new Set([1e6, 1e7, 1e8, 1e9, z].filter(v => v <= z))].sort((a, b) => a - b);
  const partial = [];
  let cutIdx = 0;
  for (const p of primes) {
    while (cutIdx < cuts.length && p > cuts[cutIdx]) {
      partial.push({ z: cuts[cutIdx], Slog, S8, Sm4, S1recip, S3recip }); cutIdx++;
    }
    if (p === 2) continue;
    const m8 = p % 8;
    if (m8 === 1) { Slog += Math.log(1 + 2 / (p - 1)); S1recip += 1 / p; }
    else if (m8 === 3) { Slog += Math.log(1 - 2 / (p + 1)); S3recip += 1 / p; }
    const chi8 = (m8 === 1 || m8 === 7) ? 1 : -1;
    const chim4 = (m8 === 1 || m8 === 5) ? 1 : -1;
    S8 += chi8 / p; Sm4 += chim4 / p;
  }
  // infinite character sums A_chi = log L(1,chi) - sum_{k>=2} P(chi^k,k)/k
  const L8 = L1chi8();
  const Lm4 = Math.PI / 4;
  console.log("L(1,chi_8) = " + L8.toFixed(15) + "  (candidate ln(1+sqrt2)/sqrt2 = " + (Math.log(1 + Math.SQRT2) / Math.SQRT2).toFixed(15) + ")");
  console.log("L(1,chi_-4) = " + Lm4.toFixed(15));
  const { Peven, PoddChi8, PoddChim4 } = primeZetaTables();
  // P(2) refine with primes to 1e7 (already have if z>=1e7) + tail
  let P2v = 0;
  for (const p of primes) P2v += 1 / (p * p);
  P2v -= 0.25; // exclude p=2 (chi(2)=0)
  const tailP2 = (1 / (z * Math.log(z))) * (1 - 1 / Math.log(z) + 2 / Math.log(z) ** 2 - 6 / Math.log(z) ** 3); // E1 asymptotic
  P2v += tailP2;
  // sum_{k>=2} P(chi^k,k)/k = sum_j P(2j)/(2j) + sum_j P(chi,2j+1)/(2j+1)
  let corr8 = 0, corrm4 = 0;
  for (let j = 1; j <= 24; j++) {
    const Pk = j === 1 ? P2v : Peven[j - 1];
    corr8 += Pk / (2 * j); corrm4 += Pk / (2 * j);
  }
  for (let j = 1; j <= 20; j++) { corr8 += PoddChi8[j - 1] / (2 * j + 1); corrm4 += PoddChim4[j - 1] / (2 * j + 1); }
  const A8 = Math.log(L8) - corr8;
  const Am4 = Math.log(Lm4) - corrm4;
  console.log("A_chi8 = sum_p chi8(p)/p = " + A8.toFixed(12));
  console.log("A_chim4 = sum_p chi-4(p)/p = " + Am4.toFixed(12));
  const logG = Slog + (A8 - S8) + (Am4 - Sm4);
  const G = Math.exp(logG);
  const twoMuRho = 5 * Math.SQRT2 * Math.asinh(Math.sqrt((Math.SQRT2 - 1) / 2)) / (2 * Math.PI);
  console.log("z = " + z);
  console.log("Slog(z) = " + Slog.toFixed(12) + "  tail corr = " + ((A8 - S8) + (Am4 - Sm4)).toFixed(12));
  console.log("log G = " + logG.toFixed(12));
  console.log("G = " + G.toFixed(12));
  console.log("2*mu_rho_inf = " + twoMuRho.toFixed(12));
  console.log("G - 2mu = " + (G - twoMuRho).toExponential(4));
  for (const pt of partial) {
    const lg = pt.Slog + (A8 - pt.S8) + (Am4 - pt.Sm4);
    console.log("  partial z=" + pt.z + " logG=" + lg.toFixed(12) + " G=" + Math.exp(lg).toFixed(12) +
      "  [S8=" + pt.S8.toFixed(9) + " Sm4=" + pt.Sm4.toFixed(9) + " S1r=" + pt.S1recip.toFixed(9) + " S3r=" + pt.S3recip.toFixed(9) + "]");
  }
}
main();
