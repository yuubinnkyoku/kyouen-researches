#!/usr/bin/env node
// scan3.js — direct scan for root-2-only solutions via sigma-parametrization.
// Root-2 integrality <=> h | m and sigma := m/h satisfies sigma === t+b (mod 2).
// System with m = h*sigma:  h(sigma^2 + 2tb) = sigma(t+h)(b+h)
//   => b = h*sigma*(t + h - sigma) / (t*(2h - sigma) - sigma*h)
// Root-1 (given root-2) <=> 2h | (t-h)(b-h).  Root-2-only <=> 2h !| (t-h)(b-h).
// Goal: find ALL integer solutions (b > t > h, t === b mod 2, sigma in [1, 2h-1])
// and check: root-1 status, primitivity, m | tb. Theorem predicts: primitive
// root-2-only solutions do not exist (they would all be m !| tb).
'use strict';
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }

function scan(HMIN, HMAX, SIGMAX_MODE) {
  const rows = [];
  const stats = { nSol: 0, nR2only: 0, nR2onlyPrim: 0, nR2onlyPrimGood: 0 };
  for (let h = HMIN; h <= HMAX; h++) {
    const Bh = BigInt(h);
    const sigHi = SIGMAX_MODE === 'caseA' ? 2 * h - 1 : 4 * h; // sigma < 2h (Case A: m=h*sigma < 2h^2)
    let sol = 0, r2o = 0, r2op = 0;
    for (let sig = 1; sig <= sigHi; sig++) {
      const den0 = 2 * h - sig;
      if (den0 <= 0) continue;
      const pole = sig * h / den0; // denominator zero at t = pole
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
        if ((sig - t - b) % 2 !== 0) continue;
        sol++;
        const r1 = ((BigInt(t - h) * BigInt(b - h)) % (2n * Bh)) === 0n;
        const tb = BigInt(t) * BigInt(b);
        const m = BigInt(h * sig);
        const mdiv = tb % m === 0n;
        const A1 = tb + BigInt(h * h);
        const kx = Number(A1 % (2n * Bh));
        const prim = kx !== 0 && gcd(kx, 2 * h) === 1;
        if (!r1) {
          r2o++;
          const rec = { h, sig, m: h * sig, t, b, kx, prim, mdiv, r1 };
          rows.push(rec);
          if (prim) { r2op++; if (!mdiv) console.error('COUNTEREXAMPLE? ' + JSON.stringify(rec)); }
        }
        if (t - tStart > 5e6) break;
      }
    }
    stats.nSol += sol; stats.nR2only += r2o; stats.nR2onlyPrim += r2op;
    if (h % 10 === 0) console.error(`h=${h}: sol=${sol} r2only=${r2o} r2onlyPrim=${r2op} (cum r2o=${stats.nR2only} prim=${stats.nR2onlyPrim})`);
  }
  return { stats, rows };
}
const HMIN = +process.argv[2] || 2, HMAX = +process.argv[3] || 60;
const res = scan(HMIN, HMAX, 'caseA');
console.log(JSON.stringify(res));
