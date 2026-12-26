#!/usr/bin/env node
// r2count.js — R2-COUNT (K3440): exact per-(h, sigma) counting of Case-A
// root-2-integral MN-system solutions via the divisor bijection, plus the
// SIGMA-DOMAIN correction (erratum) for the unfiltered sigma-scans published
// in K3434 (scan3.js) / K3438 (r2prim-check.js).
//
// MN-system: m + n = (t+h)(b+h), mn = 2h^2*tb, b > t > h, t = b (mod 2),
// Case A: m < 2h^2. Root-2 integrality: 2h | m - h(t+b)  <=>  h | m and
// sigma := m/h even with sigma = t+b (mod 2)  [R2ONLY-STRUCTURE, K3434].
// Reduced system (m = h*sigma):  h(sigma^2 + 2tb) = sigma(t+h)(b+h).
//
// R2-COUNT bijection: fix h >= 2 and even sigma in [2, 2h-2], g := 2h - sigma
// > 0, C := h*sigma*((sigma-h)^2 + h^2). Put X := g*t - sigma*h,
// Y := g*b - sigma*h. Then (t,b) solves the reduced system iff X*Y = C, and
//   t integral      <=> X = -sigma*h (mod g)
//   b integral      <=> Y = -sigma*h (mod g)
//   t = b (mod 2)   <=> X = Y (mod 2g)   [given both = -sigma*h mod g]
//   b > t           <=> Y > X
//   t > h           <=> X > 2h(h - sigma)   (automatic when sigma >= h)
// so N(h, sigma) = #{X : X | C, X = -sigma*h (mod g), C/X = -sigma*h (mod g),
//                       X = C/X (mod 2g), X > max(0, 2h(h-sigma)), X^2 < C}.
// Finiteness per (h, sigma) is immediate (X^2 < C), which also closes the
// completeness gap the scan break-heuristics previously assumed.
// sigma = h slice: g = h, C = h^4, X = h*d => d = X/h condition reduces to
// M-H2-COUNT (K3439): d | h^2, d = h^2/d (mod 2), 0 < d < h.
//
// Three independent counters (per-(h,sigma) counts):
//   (1) sigscanT: sigma-scan (scan3/r2prim logic) + t > h filter; also
//       reports the unfiltered totals showing the t <= h contamination.
//   (2) mndirect: MN-direct m-loop (kparam-verify bounds, t >= h+1) with an
//       EXPLICIT root-2 check (independent of the sigma-reduction).
//   (3) divisor: the R2-COUNT divisor formula above (residue-stepped).
// Usage: node r2count.js HMIN HMAX [SIGSCAN_MAX_H]   (default sigscan <= 50)
'use strict';

function sigscanT(HMIN, HMAX) {
  const per = new Map();
  const tot = { nSol: 0, nSolTH: 0, r2only: 0, r2onlyTH: 0, mIsH2: 0, smallT: 0 };
  for (let h = HMIN; h <= HMAX; h++) {
    for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
      const den0 = 2 * h - sig;
      const pole = sig * h / den0;
      const tStart = Math.floor(pole) + 1;
      let c = 0;
      for (let t = tStart; t < 1e9; t++) {
        const den = den0 * t - sig * h;
        if (den <= 0) continue;
        const num = h * sig * (t + h - sig);
        if (num <= 0) { if (t > tStart + 2 && t + h - sig <= 0) break; continue; }
        if (num % den !== 0) { if (t - tStart > 2e6) break; continue; }
        const b = num / den;
        if (b <= t) { if (t - tStart > 1000) break; continue; }
        if ((b - t) % 2 !== 0) continue;
        if ((sig - t - b) % 2 !== 0) continue;
        tot.nSol++;
        const r1 = ((t - h) * (b - h)) % (2 * h) === 0;
        if (!r1) tot.r2only++;
        if (sig === h) tot.mIsH2++;
        if (t > h) { c++; tot.nSolTH++; if (!r1) tot.r2onlyTH++; }
        else tot.smallT++;
        if (t - tStart > 5e6) break;
      }
      per.set(h + ':' + sig, c);
    }
  }
  return { per, tot };
}

function mndirect(HMIN, HMAX) {
  const per = new Map();
  const tot = { nSys: 0, nR2: 0, nR2only: 0 };
  for (let h = HMIN; h <= HMAX; h++) {
    const H2 = h * h, Bh = BigInt(h), H2b = BigInt(H2);
    for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
      const m = h * sig;
      const den0 = 2 * H2 - m;
      const rad = Math.sqrt(m * ((m - H2) * (m - H2) + H2 * H2));
      const tp = (m * h + rad) / den0, tm = (m * h - rad) / den0;
      const tlo = Math.max(h + 1, Math.floor(m * h / den0) + 1, Math.floor(tm) + 1);
      const thi = Math.ceil(tp) - 1;
      const Mb = BigInt(m), den0b = BigInt(den0), mhb = BigInt(m * h);
      let c = 0;
      for (let t = tlo; t <= thi; t++) {
        const den = den0b * BigInt(t) - mhb;
        if (den <= 0n) continue;
        const num = Mb * (Bh * BigInt(t + h) - Mb);
        if (num <= 0n) continue;
        if (num % den !== 0n) continue;
        const b = num / den;
        if (b <= BigInt(t)) continue;
        if ((b - BigInt(t)) % 2n !== 0n) continue;
        tot.nSys++;
        const tb = BigInt(t) * b;
        const r1 = (tb + H2b - Mb) % (2n * Bh) === 0n;
        const r2 = (Mb - Bh * (BigInt(t) + b)) % (2n * Bh) === 0n;
        if (r2) { c++; tot.nR2++; if (!r1) tot.nR2only++; }
      }
      per.set(h + ':' + sig, c);
    }
  }
  return { per, tot };
}

function divisorCount(HMIN, HMAX) {
  const per = new Map();
  const tot = { n: 0 };
  for (let h = HMIN; h <= HMAX; h++) {
    for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
      const g = 2 * h - sig;
      const C = h * sig * ((sig - h) * (sig - h) + h * h);
      const res = ((g - (sig * h % g)) % g);
      const xlo = Math.max(1, 2 * h * (h - sig) + 1);
      let c = 0;
      let X = res + g * Math.ceil(Math.max(0, xlo - res) / g);
      if (X < xlo) X += g;
      for (; X * X < C; X += g) {
        if (C % X !== 0) continue;
        const Y = C / X;
        if (Y % g !== res) continue;
        if ((X - Y) % (2 * g) !== 0) continue;
        c++;
      }
      per.set(h + ':' + sig, c);
      tot.n += c;
    }
  }
  return { per, tot };
}

const HMIN = +process.argv[2] || 2;
const HMAX = +process.argv[3] || 50;
const SIGSCAN_MAX = process.argv[4] !== undefined ? +process.argv[4] : Math.min(HMAX, 50);
const doSigscan = HMIN <= SIGSCAN_MAX;
const b = mndirect(HMIN, HMAX);
const d = divisorCount(HMIN, HMAX);
let mism = 0;
const mismRows = [];
let mH2sliceDiv = 0, mH2sliceMN = 0;
for (let h = HMIN; h <= HMAX; h++) {
  for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
    const k = h + ':' + sig;
    const v2 = b.per.get(k) || 0, v3 = d.per.get(k) || 0;
    if (v2 !== v3) { mism++; if (mismRows.length < 10) mismRows.push({ h, sig, mndirect: v2, divisor: v3 }); }
    if (sig === h) { mH2sliceDiv += v3; mH2sliceMN += v2; }
  }
}
const out = {
  hmin: HMIN, hmax: HMAX,
  mode: 'R2-COUNT crosscheck (mndirect vs divisor formula; sigscan when hmax<=sigscan-max)',
  mndirect_tot: b.tot,
  divisor_tot: d.tot,
  perKeyMismatches: mism,
  mismRows,
  mH2slice: { divisor: mH2sliceDiv, mndirect: mH2sliceMN },
};
if (doSigscan) {
  const a = sigscanT(HMIN, Math.min(HMAX, SIGSCAN_MAX));
  let mism3 = 0;
  const mismRows3 = [];
  for (let h = HMIN; h <= Math.min(HMAX, SIGSCAN_MAX); h++) {
    for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
      const k = h + ':' + sig;
      const v1 = a.per.get(k) || 0, v2 = b.per.get(k) || 0, v3 = d.per.get(k) || 0;
      if (!(v1 === v2 && v2 === v3)) { mism3++; if (mismRows3.length < 10) mismRows3.push({ h, sig, sigscanT: v1, mndirect: v2, divisor: v3 }); }
    }
  }
  out.sigscanT_tot = a.tot;
  out.threeWay = {
    hmaxSigscan: Math.min(HMAX, SIGSCAN_MAX),
    perKeyMismatches: mism3,
    mismRows: mismRows3,
  };
}
console.log(JSON.stringify(out, null, 1));
