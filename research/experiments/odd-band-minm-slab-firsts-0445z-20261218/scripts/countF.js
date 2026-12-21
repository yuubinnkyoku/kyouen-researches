#!/usr/bin/env node
// countF.js — independent recount of the FIRSTHIT family F (part3 verification).
// Counts, by a from-scratch DFS over the corn prime cache:
//   (a) odd F members (products of primes 1 mod 4, with multiplicity) <= hi
//       [exactly scan4q.js's visitedF semantics: rec() visits every such
//        m <= mhi including m=1; the x2 variant is applied inside processM]
//   (b) odd F members in (lo, hi]
//   (c) processed members for a slab scan [mlo, mhi] with minprod filter:
//       prod = prod(e_i+1) >= 5 AND (m >= mlo or (2m >= mlo and 2m <= mhi))
//       [scan's inRange + minprod test; no rep sets, no classes — count only]
// Usage: node countF.js --corn data/corn-4e8.bin --hi 1000000000 [--lo 400000000] [--mlo 400000001] [--minprod 5]
'use strict';
const fs = require('fs');
const a = process.argv;
const get = (k, d) => { const i = a.indexOf(k); return i < 0 ? d : parseInt(a[i + 1], 10); };
const getstr = (k) => { const i = a.indexOf(k); return i < 0 ? null : a[i + 1]; };
const corn = getstr('--corn'), hi = get('--hi', null), lo = get('--lo', 0);
const mlo = get('--mlo', null), minprod = get('--minprod', 5);
if (!corn || !hi) { console.error('need --corn --hi'); process.exit(1); }
const buf = fs.readFileSync(corn);
const npr = Math.floor(buf.byteLength / 12);
let countLe = 0, countRange = 0, countProc = 0;
const primes = new Uint32Array(npr);
for (let i = 0; i < npr; i++) primes[i] = buf.readUInt32LE(i * 12);
function rec(pi, m, prod) {
  countLe++;
  if (m > lo) countRange++;
  if (mlo !== null && prod >= minprod && ((m >= mlo) || (2 * m >= mlo && 2 * m <= hi))) countProc++;
  for (let ni = pi; ni < npr; ni++) {
    const p = primes[ni];
    if (m * p > hi) break;
    let pe = p, e = 1;
    while (m * pe <= hi) { rec(ni + 1, m * pe, prod * (e + 1)); pe *= p; e++; }
  }
}
rec(0, 1, 1);
console.log(JSON.stringify({ hi, lo, mlo, minprod, nPrimes: npr, oddF_le_hi: countLe, oddF_in_lo_hi: countRange, slabProcessed: mlo === null ? null : countProc }));
