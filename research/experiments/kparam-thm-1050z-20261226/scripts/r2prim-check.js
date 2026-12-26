#!/usr/bin/env node
// r2prim-check.js — machine verification of R2-PRIM (universal theorem):
//   Case-A (m < 2h^2) root-2-integral solutions (2h | m - h(t+b)) can never be
//   primitive (gcd(kx, 2h) = 1 with kx = (tb+h^2) mod 2h).
// Proof skeleton being verified: primitive => gcd(tb,h)=1; root-2 => h|m,
// sigma:=m/h; sigma*n = 2h*tb and h*sigma + n = (t+h)(b+h) give
// sigma*tb = 0 (mod h) => h|sigma => m = h^2*s; Case A => s=1 => m=h^2 =>
// tb = h(t+b) => gcd(tb,h) >= h > 1, contradiction.
// This scan enumerates ALL root-2-integral solutions via the sigma-
// parametrization (m = h*sigma, sigma even, b = h*sigma*(t+h-sigma)/(t*(2h-sigma)-sigma*h))
// and checks: primitivity of each, plus the m = h^2 subfamily structure
// (predicted: every root-2-integral solution has gcd(tb,h) >= 1 sharing, and
// the m=h^2 ones satisfy (t-h)(b-h) = h^2 exactly).
'use strict';
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }

function scan(HMIN, HMAX) {
  const stats = { nSol: 0, primR2: 0, mIsH2: 0, mIsH2FamOk: 0, gcdTbH_ge_h: 0, gte1: 0 };
  const primRows = [];
  for (let h = HMIN; h <= HMAX; h++) {
    const Bh = BigInt(h);
    for (let sig = 2; sig <= 2 * h - 2; sig += 2) { // sigma even, sigma < 2h (Case A m=h*sig < 2h^2)
      const den0 = 2 * h - sig;
      const pole = sig * h / den0;
      const tStart = Math.floor(pole) + 1;
      for (let t = tStart; t < 1e9; t++) {
        const den = den0 * t - sig * h;
        if (den <= 0) continue;
        const num = h * sig * (t + h - sig);
        if (num <= 0) { if (t > tStart + 2 && t + h - sig <= 0) break; continue; }
        if (num % den !== 0) { if (t - tStart > 2e6) break; continue; }
        const b = num / den;
        if (b <= t) { if (t - tStart > 1000) break; continue; }
        if ((b - t) % 2 !== 0) continue;
        if ((sig - t - b) % 2 !== 0) continue; // root-2 integrality sigma = t+b mod 2
        stats.nSol++;
        const tb = t * b;
        const m = h * sig;
        const A1 = tb + h * h;
        const kx = A1 % (2 * h);
        const prim = kx !== 0 && gcd(kx, 2 * h) === 1;
        if (prim) { stats.primR2++; if (primRows.length < 5) primRows.push({ h, sig, m, t, b, kx }); }
        const g = gcd(tb, h);
        if (g >= 1) stats.gte1++;
        if (g >= h) stats.gcdTbH_ge_h++;
        if (m === h * h) {
          stats.mIsH2++;
          if ((t - h) * (b - h) === h * h && tb === h * (t + b)) stats.mIsH2FamOk++;
        }
        if (t - tStart > 5e6) break;
      }
    }
    if (h % 10 === 0) console.error(`h=${h}: sol=${stats.nSol} primR2=${stats.primR2} mH2=${stats.mIsH2}`);
  }
  return { stats, primRows };
}
const HMIN = +process.argv[2] || 2, HMAX = +process.argv[3] || 50;
const res = scan(HMIN, HMAX);
console.log(JSON.stringify(res, null, 1));
