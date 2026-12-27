#!/usr/bin/env node
// seed-tail.js — seed slice-j31-46.json member records with factorizations
// from pellfactor-state.json (p side) and fresh budgeted rho (k side), so
// the slice census skips factoring and goes straight to enumeration.
// Members whose p is NOT yet factored are marked skipped (explicit record).
'use strict';
const fs = require('fs');
const { millerRabin } = require('./lib-extra.js');

const SLICE = '/home/user/work/pellband/outputs/slice-j31-46.json';
const PFACT = '/home/user/work/pellband/outputs/pellfactor-state.json';

// budgeted rho (same as pellband-daware.js)
class FactorTimeout extends Error {}
let factorDeadline = Infinity;
function gcdBig(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function pollardBrentBudgeted(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  let seed = 1n;
  while (true) {
    let y = 2n, x, c = seed, m = 128n, g = 1n, r = 1n, q = 1n, ys;
    while (g === 1n) {
      x = y;
      for (let i = 0n; i < r; i++) y = (y * y + c) % n;
      for (let i = 0n, j = 0n; j < r && g === 1n;) {
        ys = y;
        const lim = m < r - j ? m : r - j;
        for (i = 0n; i < lim; i++) { y = (y * y + c) % n; q = q * (x - y < 0n ? y - x : x - y) % n; }
        g = gcdBig(q, n);
        j += m;
      }
      r <<= 1n;
      if (Date.now() > factorDeadline) throw new FactorTimeout('rho deadline');
    }
    if (g === n) { g = 1n; y = ys; while (g === 1n) { y = (y * y + c) % n; g = gcdBig((x - y < 0n ? y - x : x - y), n); } }
    if (g !== n) return g;
    seed++;
  }
}
function factorBigBudgeted(n) {
  const n0 = n;
  const f = new Map();
  const push = (p, e) => f.set(p, (f.get(p) || 0) + e);
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n]) { while (n % p === 0n) { push(p, 1); n /= p; } }
  const stack = n > 1n ? [n] : [];
  while (stack.length) {
    const v = stack.pop();
    if (v === 1n) continue;
    if (millerRabin(v)) { push(v, 1); continue; }
    const g = pollardBrentBudgeted(v);
    stack.push(g, v / g);
  }
  let prod = 1n; for (const [p, e] of f) prod *= p ** BigInt(e);
  if (prod !== n0) throw new Error('factorBig mismatch ' + n0);
  return f;
}
function sievePrimes(lim) {
  const s = new Uint8Array(lim + 1);
  const ps = [];
  for (let i = 2; i <= lim; i++) { if (!s[i]) { ps.push(i); for (let k = i * i; k <= lim; k += i) s[k] = 1; } }
  return ps;
}
const SIEVE6 = sievePrimes(1000000);

// members
let xx = 7n, yy = 5n;
const mem = {};
for (let j = 1; j <= 46; j++) { mem[j] = { h: (xx - 1n) / 2n, p: yy }; const nx = 17n * xx + 24n * yy, ny = 12n * xx + 17n * yy; xx = nx; yy = ny; }

const pf = JSON.parse(fs.readFileSync(PFACT, 'utf8'));
let st = JSON.parse(fs.readFileSync(SLICE, 'utf8'));
if (!st.members) st.members = {};

const facStr = (fac) => [...fac.entries()].map(([pr, e]) => pr.toString() + (e === 1 ? '' : '^' + e)).join('*');

for (let j = 31; j <= 46; j++) {
  if (st.members[j] && st.members[j].done) { console.error(`j=${j} already done, skip`); continue; }
  const { h, p } = mem[j];
  const rec = pf[String(j)];
  if (!rec || !rec.done) {
    st.members[j] = { j, h: h.toString(), p: p.toString(), skipped: 'factor-timeout', note: `p = P_${4 * j - 1} (or its primitive part) rho-hard in this session; see pellfactor-state.json`, done: true };
    console.error(`j=${j} MARKED SKIPPED (p unfactored)`);
    continue;
  }
  // verify pFac product == p
  const pFac = rec.pFac;
  let prod = 1n;
  for (const part of pFac.split('*')) { const [b, e] = part.split('^'); prod *= BigInt(b) ** BigInt(e || '1'); }
  if (prod !== p) throw new Error(`j=${j} pFac product mismatch`);
  // factor k fresh (fast)
  const k = h + 1n;
  factorDeadline = Date.now() + 120000;
  const facK = factorBigBudgeted(k);
  factorDeadline = Infinity;
  // pPrime + RQ
  const facP = new Map();
  for (const part of pFac.split('*')) { const [b, e] = part.split('^'); facP.set(BigInt(b), parseInt(e || '1')); }
  const pPrime = facP.size === 1 && [...facP.values()][0] === 1;
  let RQ = 1n; for (const e of facP.values()) RQ *= 2n * BigInt(e) + 1n;
  // h small split
  const small = []; let cof = h;
  for (const pr of SIEVE6) { if (cof === 1n) break; const P2 = BigInt(pr); if (cof % P2 === 0n) { small.push(pr); while (cof % P2 === 0n) cof /= P2; } }
  st.members[j] = {
    j, h: h.toString(), p: p.toString(), pPrime,
    pFac, kFac: facStr(facK), RQ: RQ.toString(),
    hSmall: small.join(','), hCof: cof.toString(),
    cNext: '1', agg: {}, done: false,
    seeded: 'pellfactor-tail (1850Z)',
  };
  console.error(`j=${j} SEEDED pPrime=${pPrime} RQ=${RQ} kFac=${facStr(facK).slice(0, 80)}`);
}
fs.writeFileSync(SLICE, JSON.stringify(st, null, 1) + '\n');
console.error('seeded state written');
