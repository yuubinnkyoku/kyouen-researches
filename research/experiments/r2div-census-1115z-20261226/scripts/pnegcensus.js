// pnegcensus.js — PNEG-CENSUS verifier (K3444)
//
// Theorem (PNEG-CENSUS): fix h >= 2 and even sigma with h < sigma <= 2h-2.
// Let g := 2h - sigma (> 0, even), C := h*sigma*((sigma-h)^2 + h^2).
// The reduced-system MN solutions with m = h*sigma (root-2 integral,
// sigma even), b > t >= 1, t = b (mod 2), t < sigma - h  (the "den < 0"
// region: d1 = g*t - sigma*h < 0) are in bijection with divisor pairs
// (X', Y') of C satisfying
//   (1) X'*Y' = C
//   (2) X' = sigma*h (mod g)  and  Y' = sigma*h (mod g)   [t, b integral]
//   (3) X' = Y' (mod 2g)                                 [t = b mod 2]
//   (4) sigma*h - g*(sigma-h) < X' <= sigma*h - g         [1 <= t < sigma-h]
//   (5) X' > Y'  (i.e. X'^2 > C)                         [b > t]
// via t = (sigma*h - X')/g, b = (sigma*h - Y')/g.
// (b >= 1 is automatic: Y' < X' <= sigma*h - g.)
//
// This mirrors K3440 R2-COUNT (the X > 0 half) to the X < 0 half; together
// they partition the full solution set of the reduced system (see
// COMPLETE-CENSUS in the README).
//
// Modes:
//   node pnegcensus.js <hmin> <hmax>        -> census + independent t-scan,
//                                              set-equality check, window stats
//   node pnegcensus.js <hmin> <hmax> dump   -> same, plus all rows
//
// Deterministic; BigInt verification of every row.

'use strict';

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// divisor-window census (theorem route)
function censusDiv(hMin, hMax) {
  const rows = [];
  let windowNonempty = 0;   // (h,sigma) with a nonempty candidate window
  let windowChecked = 0;    // total X' candidates examined
  for (let h = hMin; h <= hMax; h++) {
    for (let sig = h + 1; sig <= 2 * h - 2; sig++) {
      if (sig % 2 !== 0) continue; // sigma even (root-2 integrality)
      const g = 2 * h - sig;
      const C = h * sig * ((sig - h) * (sig - h) + h * h);
      const sh = sig * h;
      // window: max(floor(sqrt(C))+1, sh - g*(sig-h) + 1) .. sh - g
      // X'^2 > C strictly; X' > sh - g*(sig-h) strictly; X' <= sh - g.
      let lo = Math.floor(Math.sqrt(C)) + 1;
      if (lo * lo <= C) lo++; // guard for perfect squares / fp error
      const lo2 = sh - g * (sig - h) + 1;
      if (lo2 > lo) lo = lo2;
      const hi = sh - g;
      if (lo > hi) continue;
      windowNonempty++;
      for (let X = lo; X <= hi; X++) {
        windowChecked++;
        if (C % X !== 0) continue;
        const Y = C / X;
        if (Y >= X) continue;            // (5): X' > Y' (auto if X'^2 > C, kept for safety)
        if (X % g !== sh % g) continue;   // (2)
        if (Y % g !== sh % g) continue;   // (2)
        if ((X - Y) % (2 * g) !== 0) continue; // (3)
        const t = (sh - X) / g;
        const b = (sh - Y) / g;
        if (t < 1 || t >= sig - h) throw new Error('window bound bug');
        if (b <= t) throw new Error('order bug');
        // BigInt MN verification
        const B = (x) => BigInt(x);
        const m = h * sig;
        const tb = B(t) * B(b);
        const n = (2n * B(h) * tb) / B(sig);
        if (B(m) + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch');
        if (B(m) * n !== 2n * B(h * h) * tb) throw new Error('mn mismatch');
        if ((B(m) - B(h) * (B(t) + B(b))) % B(2 * h) !== 0n) throw new Error('r2 mismatch');
        rows.push({ h, sig, t, b, m });
      }
    }
  }
  return { rows, windowNonempty, windowChecked };
}

// independent t-scan (same population, direct enumeration of the b-formula)
function censusScan(hMin, hMax) {
  const rows = [];
  for (let h = hMin; h <= hMax; h++) {
    for (let sig = h + 1; sig <= 2 * h - 2; sig++) {
      if (sig % 2 !== 0) continue;
      const g = 2 * h - sig;
      for (let t = 1; t <= sig - h - 1; t++) {
        const den = sig * h - g * t;       // = -d1 > 0 here
        const num = h * sig * (sig - h - t); // = -(orig num) > 0
        if (den <= 0 || num <= 0) continue;
        if (num % den !== 0) continue;
        const b = num / den;
        if (b <= t) continue;
        if ((b - t) % 2 !== 0) continue;
        rows.push({ h, sig, t, b, m: h * sig });
      }
    }
  }
  return rows;
}

const HMIN = +(process.argv[2] || 2), HMAX = +(process.argv[3] || 500);
const dump = process.argv[4] === 'dump';

const div = censusDiv(HMIN, HMAX);
const scan = censusScan(HMIN, HMAX);
const key = (r) => r.h + '/' + r.sig + '/' + r.t + '/' + r.b;
const divSet = new Set(div.rows.map(key));
const scanSet = new Set(scan.map(key));
let miss = 0, extra = 0;
for (const k of scanSet) if (!divSet.has(k)) miss++;
for (const k of divSet) if (!scanSet.has(k)) extra++;

// per-(h,sigma) solution counts and structure stats
const perHS = {};
for (const r of div.rows) {
  const k = r.h + '/' + r.sig;
  perHS[k] = (perHS[k] || 0) + 1;
}
const hsPairs = Object.keys(perHS).length;
const gStats = {};
let tbEven = 0, r1Also = 0;
for (const r of div.rows) {
  const g = 2 * r.h - r.sig;
  gStats[g] = (gStats[g] || 0) + 1;
  if ((r.t + r.b) % 2 === 0) tbEven++;
  // root-1 integrality: 2h | tb + h^2 - m
  if (((r.t * r.b + r.h * r.h - r.m) % (2 * r.h)) === 0) r1Also++;
}

const out = {
  HMIN, HMAX,
  census: { n: div.rows.length, windowNonempty: div.windowNonempty, windowChecked: div.windowChecked },
  scan: { n: scan.length },
  setEqual: miss === 0 && extra === 0,
  miss, extra,
  perHSpairs: hsPairs,
  tbEven,
  r1AlsoIntegral: r1Also,
  gDist: gStats,
};
if (dump) out.rows = div.rows;
console.log(JSON.stringify(out, null, 1));
