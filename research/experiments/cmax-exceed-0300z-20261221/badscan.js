// famlane 0300z: BAD_c/BAD_s event scan (log-law test) + window-cover margin scan
// For each j: K_hi = min{k>=2j+5: T_hi<1}, K_lo' = max{k: T_lo>1} (binary search, monotone PROVED).
// Events (minimal offsets only; m=2 events are PROVED blocked by step bound):
//   K_lo' even -> BAD_c at k1=K_lo'+1: T_lo(k1) > cos(7u/4) && T_hi(k1) < cos(w)
//                 (witness r*=(k1+1)/2, c = K_lo'/2 = ceil(K_lo'/2) = formula+1)
//   K_lo' odd  -> BAD_s at k1=K_lo'+1: T_lo(k1) > cos(3u/4) && T_hi(k1) < cos(w/2)
//                 (witness r_s=k1/2, s = (K_lo'+1)/2-j = formula+1)
// Window-cover (K2756 (1)(a)) margin at k=K_lo': cos(3w/2)-T_hi (k even) / cos(w)-T_hi (k odd).
// Deterministic: no time, no randomness. Usage: node badscan.js J
'use strict';
const PI = Math.PI;

function tLo(j, k) {
  const u = PI / (4 * k - 3);
  return Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
}
function tHi(j, k) {
  const w = PI / (2 * k - 2);
  return Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
}
function khi(j) { // min k>=2j+5 with T_hi<1 (binary search; T_hi strictly decreasing)
  let lo = 2 * j + 5, hi = Math.ceil(4.5 * j + 40);
  while (lo < hi) { const mid = (lo + hi) >> 1; if (tHi(j, mid) < 1) hi = mid; else lo = mid + 1; }
  return lo;
}
function klo(j, kLo0) { // max k in [kLo0, hi] with T_lo>1 (T_lo strictly decreasing)
  let lo = kLo0, hi = Math.ceil(4.5 * j + 40);
  if (tLo(j, lo) <= 1) return lo - 1; // shouldn't happen (BIRTH-UNIV)
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (tLo(j, mid) > 1) lo = mid; else hi = mid - 1; }
  return lo;
}

const J = parseInt(process.argv[2] || "100000", 10);
let nEven = 0, nOdd = 0;
const cFires = [], sFires = [];
let cLoMin = Infinity, cLoMinJ = 0, sLoMin = Infinity, sLoMinJ = 0;
let cHiMin = Infinity, sHiMin = Infinity;      // h_hi side margins (cos-thr minus T; negative = fire)
let coverMin = Infinity, coverMinJ = 0, coverFails = 0;
let etaMax = 0, etaMaxJ = 0;                    // max eta/s1 ratio
const ratios = [];                              // top eta/s1 (j, ratio)
let gap01 = { 0: 0, 1: 0, 2: 0 };

for (let j = 1; j <= J; j++) {
  const Kh = khi(j), Kl = klo(j, Kh);
  gap01[Math.min(2, Kl - Kh)] = (gap01[Math.min(2, Kl - Kh)] || 0) + 1;
  const k1 = Kl + 1, u1 = PI / (4 * k1 - 3), w1 = PI / (2 * k1 - 2);
  const TL = tLo(j, k1), TH = tHi(j, k1);
  const eta = tLo(j, Kl) - 1, s1 = tLo(j, Kl) - TL;
  const ratio = eta / s1;
  if (ratio > etaMax) { etaMax = ratio; etaMaxJ = j; }
  ratios.push([j, ratio]);
  if (Kl % 2 === 0) {
    nEven++;
    const mLo = Math.cos(7 * u1 / 4) - TL;   // negative = h_lo fires
    const mHi = Math.cos(w1) - TH;           // positive = h_hi fires (T_hi < cos(w))
    if (mLo < cLoMin) { cLoMin = mLo; cLoMinJ = j; }
    if (mHi < cHiMin) cHiMin = mHi;
    if (mLo < 0 && mHi > 0) cFires.push(j);
    // window-cover at k=K_lo' (even): T_hi(K_lo') < cos(3w/2)
    const wL = PI / (2 * Kl - 2), cv = Math.cos(3 * wL / 2) - tHi(j, Kl);
    if (cv < coverMin) { coverMin = cv; coverMinJ = j; }
    if (cv <= 0) coverFails++;
  } else {
    nOdd++;
    const mLo = Math.cos(3 * u1 / 4) - TL;
    const mHi = Math.cos(w1 / 2) - TH;       // positive = h_hi fires
    if (mLo < sLoMin) { sLoMin = mLo; sLoMinJ = j; }
    if (mHi < sHiMin) sHiMin = mHi;
    if (mLo < 0 && mHi > 0) sFires.push(j);
    // window-cover at k=K_lo' (odd): T_hi(K_lo') < cos(w)
    const wL = PI / (2 * Kl - 2), cv = Math.cos(wL) - tHi(j, Kl);
    if (cv < coverMin) { coverMin = cv; coverMinJ = j; }
    if (cv <= 0) coverFails++;
  }
}
ratios.sort((a, b) => b[1] - a[1]);
console.log(`J=${J}  Klo even/odd: ${nEven}/${nOdd}  gap Klo-Khi: ${JSON.stringify(gap01)}`);
console.log(`BAD_c fires (even Klo, m=1): ${cFires.length} ${JSON.stringify(cFires)}`);
console.log(`BAD_s fires (odd Klo, m=1): ${sFires.length} ${JSON.stringify(sFires)}`);
console.log(`h_lo margins (cos-thr minus T; negative = fire): cLo min ${cLoMin.toExponential(6)} (j=${cLoMinJ})  sLo min ${sLoMin.toExponential(6)} (j=${sLoMinJ})`);
console.log(`h_hi fire margins (cos-thr minus T; positive = fire): cHi min ${cHiMin.toExponential(6)}  sHi min ${sHiMin.toExponential(6)}`);
console.log(`window-cover at k=K_lo': min margin ${coverMin.toExponential(6)} (j=${coverMinJ})  fails ${coverFails}`);
console.log(`eta/s1 max ${etaMax.toFixed(6)} (j=${etaMaxJ})  top8: ${JSON.stringify(ratios.slice(0, 8).map(x => [x[0], +x[1].toFixed(6)]))}`);
// log-law check: expected fires ~ integral of P(j) dj; report empirical constant
const fires = cFires.length + sFires.length;
console.log(`log-law: total fires ${fires} up to J=${J}; 0.8*ln(J)=${(0.8 * Math.log(J)).toFixed(2)}; empirical c = fires/ln(J) = ${(fires / Math.log(J)).toFixed(4)}`);
