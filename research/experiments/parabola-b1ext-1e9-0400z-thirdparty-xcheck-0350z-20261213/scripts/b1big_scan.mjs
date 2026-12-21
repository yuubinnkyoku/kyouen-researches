// b1big_scan.mjs — all-BigInt JS mirror of the published b1sweep.py
// (research/experiments/parabola-b1-bigint-1e8-0410z-20261213, sha256
// 060402d9...): budget-1 moment sweep by direct quadratic-congruence
// solve, with JavaScript BigInt arithmetic end-to-end (structurally
// different arithmetic path from Python native ints; cross-lineage check).
// Kill rule = published pin rule: exists integer S with |S| <= Smax,
// D | N + 2A*S^2, and sum(t^2) = (N + 2A S^2)/D with parity Q = S (mod 2).
// Smax uses the tight 3n-3 bound (published pin convention).
//
// Modes:
//   node b1big_scan.mjs range KLO KHI OUTJSONL   per-k JSONL dump
//     (k % 4 == 1 rows are emitted with verdict "skip"; survivor list is
//      sorted by S so output is order-independent)
//   node b1big_scan.mjs scan K                   single-board verdict
'use strict';
import { writeFileSync } from 'fs';

function isqrtBig(v) {            // floor(sqrt(v)), v >= 0, exact
  if (v < 2n) return v;
  let hi = 1n;
  while (hi * hi <= v) hi *= 2n;   // hi^2 > v
  let lo = hi / 2n;                // lo^2 <= v
  while (hi - lo > 1n) {
    const mid = (lo + hi) / 2n;
    if (mid * mid <= v) lo = mid; else hi = mid;
  }
  return lo;
}
function gcdBig(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function invBig(a, m) {            // inverse of a mod m, gcd(a,m)=1, m>1
  let t = 0n, nt = 1n, r = m, nr = a % m;
  while (nr !== 0n) { const q = r / nr; [t, nt] = [nt, t - q * nt]; [r, nr] = [nr, r - q * nr]; }
  if (t < 0n) t += m;
  return t;
}

function scan(k) {
  // n = (C(k,3)+k-2)/2, d = k^2-5k+8, A = (k(k-3)/2)^2-(k-2),
  // N = 2n(n+1)(2n+1)/3   — all exact BigInt
  const K = BigInt(k);
  const n = (K * (K - 1n) * (K - 2n) / 6n + K - 2n) / 2n;
  const d = K * K - 5n * K + 8n;
  const A = (K * (K - 3n) / 2n) ** 2n - (K - 2n);
  const N = 2n * n * (n + 1n) * (2n * n + 1n) / 3n;
  const twoA = 2n * A;
  const g = gcdBig(twoA, d);
  if (N % g !== 0n) return { verdict: 'kill', why: 'g-div' };
  const Dp = d / g;
  const Smax = 2n * (3n * n - 3n) / (K * (K - 3n));   // floor, both positive
  let survivors = [];
  if (Dp === 1n) {
    for (let S = 0n; S <= Smax; S++) {
      const num = N + twoA * S * S;
      if (num % d === 0n) {
        const Q = num / d;
        if ((Q % 2n) === (S % 2n)) {
          survivors.push({ S, Q });
          if (S > 0n) survivors.push({ S: -S, Q });
        }
      }
    }
  } else {
    const c = ((-(N / g) * invBig(twoA / g, Dp)) % Dp + Dp) % Dp;
    const Smax2 = Smax * Smax;
    for (let j = 0n; c + j * Dp <= Smax2; j++) {
      const v = c + j * Dp;
      const s = isqrtBig(v);
      if (s * s === v && s <= Smax) {
        const Sset = s === 0n ? [0n] : [s, -s];
        for (const S of Sset) {
          const num = N + twoA * S * S;
          if (num % d === 0n) {
            const Q = num / d;
            const sp = ((S % 2n) + 2n) % 2n;
            if ((Q % 2n) === sp) survivors.push({ S, Q });
          }
        }
      }
    }
  }
  if (survivors.length) {
    survivors.sort((a, b) => (a.S < b.S ? -1 : a.S > b.S ? 1 : 0));
    return { verdict: 'survive', survivors };
  }
  return { verdict: 'kill', why: 'cong' };
}

const mode = process.argv[2];
const jsonReplacer = (key, val) => (typeof val === 'bigint' ? val.toString() : val);
if (mode === 'scan') {
  const k = parseInt(process.argv[3], 10);
  console.log(JSON.stringify({ k, ...scan(k) }, jsonReplacer));
} else if (mode === 'range') {
  const klo = parseInt(process.argv[3], 10);
  const khi = parseInt(process.argv[4], 10);
  const outPath = process.argv[5];
  const lines = [];
  for (let k = klo; k <= khi; k++) {
    if (k % 4 === 1) { lines.push(JSON.stringify({ k, verdict: 'skip' })); continue; }
    lines.push(JSON.stringify({ k, ...scan(k) }, jsonReplacer));
  }
  writeFileSync(outPath, lines.join('\n') + '\n');
  console.log(`wrote ${lines.length} rows for k=${klo}..${khi}`);
} else {
  console.error('usage: b1big_scan.mjs range KLO KHI OUT | scan K');
  process.exit(1);
}
