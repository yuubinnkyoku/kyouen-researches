#!/usr/bin/env node
// sieve8.js — ground-truth count of M in [1, N] expressible as a^2+b^2
// (a<=b), by direct windowed sieve (independent of both walk
// implementations). Windowed to bound memory (Uint8Array of WINDOW bytes
// per window, reused). N is taken from argv[2] (default 490149010).
// Output: out-sieve8.json (deterministic).
'use strict';
const fs = require('fs');
const N = +(process.argv[2] || 490149010);
const WINDOW = 400000;

function isqrt(n) {
  if (n < 0) throw new Error('neg');
  if (n < 2) return n;
  let x = Math.floor(Math.sqrt(n));
  while (x * x > n) x--;
  while ((x + 1) * (x + 1) <= n) x++;
  return x;
}

const mark = new Uint8Array(WINDOW);
let total = 0;
const parts = {
  '1_100000000': 0, '100000001_200000000': 0, '200000001_300000000': 0,
  '300000001_400000000': 0, '400000001_N': 0
};
function partOf(M) {
  if (M <= 100000000) return '1_100000000';
  if (M <= 200000000) return '100000001_200000000';
  if (M <= 300000000) return '200000001_300000000';
  if (M <= 400000000) return '300000001_400000000';
  return '400000001_N';
}
for (let Wlo = 1; Wlo <= N; Wlo += WINDOW) {
  const Whi = Math.min(Wlo + WINDOW - 1, N);
  mark.fill(0);
  const bmax = isqrt(Whi);
  for (let b = 0; b <= bmax; b++) {
    const b2 = b * b;
    if (b2 > Whi) break;
    let amin = 0;
    const rlo = Wlo - b2;
    if (rlo > 0) amin = isqrt(rlo - 1) + 1;
    const amax = Math.min(b, isqrt(Whi - b2));
    for (let a = amin; a <= amax; a++) {
      const M = a * a + b2;
      if (M < Wlo || M > Whi) continue;
      mark[M - Wlo] = 1;
    }
  }
  for (let i = 0; i <= Whi - Wlo; i++) {
    if (mark[i]) { total++; parts[partOf(Wlo + i)]++; }
  }
}
const out = { N: N, total: total, parts: parts,
  partsSum: Object.values(parts).reduce((a, b) => a + b, 0) };
fs.writeFileSync('out-sieve8.json', JSON.stringify(out, null, 1) + '\n');
console.log(JSON.stringify(out));
