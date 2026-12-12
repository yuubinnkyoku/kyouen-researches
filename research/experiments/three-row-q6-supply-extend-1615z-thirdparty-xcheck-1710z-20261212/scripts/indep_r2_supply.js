// indep_r2_supply.js — independent r2-factorization verification of S(x) for the
// K2207 supply-extend kit, beyond the kit's own cross-check range (x <= 30000).
// Math (from the K2043 template definition, implemented from scratch):
//   S(x) = #ordered pairs (U,W), U,W >= 1, U^2+W^2 = 2V^2-8 for some V,
//          with max(U,W,V) <= x.
//   For each V in [1,x]: n = 2V^2-8.
//     V <= Vfull = floor(sqrt((x^2+8)/2))  =>  n <= x^2  =>  all representations
//       automatically have U,W <= x: count = (r2(n) - 4*[n square]) / 4, where
//       r2(n) = 4*prod_{p=1 mod 4}(e_p+1) if no p=3 mod 4 has odd exponent, else 0
//       (r2 counts all lattice points; each positive ordered pair (U,W) accounts
//       for the 4 points (+-U,+-W); zero-coordinate points (4 iff n square) are
//       subtracted).
//     Vfull < V <= x (boundary band): direct U scan, tightened to
//       U in [ceil(sqrt(n-x^2)), x]  (W <= x <=> U^2 >= n-x^2; U <= x).
// Independence: this file shares no code with the kit's q6_supply_xcheck.js
// (different factorization driver, tightened band, different loop structure).
'use strict';
const fs = require('fs');

function buildSPF(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i * i <= n; i++) if (!spf[i])
    for (let j = i * i; j <= n; j += i) if (!spf[j]) spf[j] = i;
  for (let i = 2; i <= n; i++) if (!spf[i]) spf[i] = i;
  return spf;
}

function r2FromFactors(V, spf) {
  if (V < 3) return 0;
  const f = new Map();
  for (const part of [V - 2, V + 2]) {
    let m = part;
    while (m > 1) { const p = spf[m]; let e = 0; while (m % p === 0) { m /= p; e++; } f.set(p, (f.get(p) || 0) + e); }
  }
  let prod = 1;
  for (const [p, e] of f) {
    if (p === 2) continue;
    if (p % 4 === 3) { if (e % 2 === 1) return 0; continue; }
    prod *= e + 1;
  }
  return 4 * prod;
}

function isSquare(n) { const r = Math.round(Math.sqrt(n)); return r * r === n; }

function S_r2(x) {
  const spf = buildSPF(x + 2);
  const Vfull = Math.floor(Math.sqrt((x * x + 8) / 2));
  let total = 0;
  for (let V = 3; V <= x; V++) {
    const n = 2 * V * V - 8;
    if (V <= Vfull) {
      total += (r2FromFactors(V, spf) - (isSquare(n) ? 4 : 0)) / 4;
    } else {
      // tightened band: U in [ceil(sqrt(n - x^2)), x]
      const lo2 = n - x * x;
      let U = lo2 > 0 ? Math.ceil(Math.sqrt(lo2)) : 1;
      if (U < 1) U = 1;
      for (; U <= x; U++) {
        const rem = n - U * U;
        if (rem < 1) break;
        const W = Math.round(Math.sqrt(rem));
        if (W * W === rem && W >= 1 && W <= x) total += 1;
      }
    }
  }
  return total;
}

const xs = process.argv.slice(2).map(Number);
const envRaw = process.env.EXPECTED || '{}';
const expected = envRaw.trim().startsWith('{') ? JSON.parse(envRaw)
  : JSON.parse((fs.readFileSync(envRaw, 'utf8').toString() || '{}'));
const rows = [];
let allOk = true;
for (const x of xs) {
  const t0 = Date.now();
  const S = S_r2(x);
  const exp = expected[String(x)] ?? expected[x] ?? null;
  const ok = exp === null ? null : S === exp;
  if (ok === false) allOk = false;
  rows.push({ x, S, expected: exp, ok, ms: Date.now() - t0 });
  console.error(`x=${x}: S=${S} expected=${exp} ${ok === null ? '(no expectation)' : ok ? 'OK' : 'MISMATCH'} (${rows[rows.length-1].ms}ms)`);
}
process.stdout.write(JSON.stringify({ verdict: allOk ? 'R2-INDEP-OK' : 'R2-INDEP-BAD', rows }, null, 1) + '\n');
