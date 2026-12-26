#!/usr/bin/env node
// pellfactor-tail.js — factor p = P_{4j-1} for band members j = 31..46 via
// Pell primitive parts + budgeted Pollard-Brent rho, checkpointed.
//
// Pell strong divisibility (P_m | P_n iff m | n) gives the exact split
//   P_n = prod_{d | n, d > 1} psi_d,  psi_d = P_d / prod_{e | d, 1 < e < d} psi_e
// with every division checked exact and the total product checked == P_n.
// Each psi_d is then factored by trial division + rho with a per-part
// deadline; completed factorizations are verified by product + MR.
//
// Usage: node pellfactor-tail.js STATE.json PART_BUDGET_MS TOTAL_BUDGET_MS
'use strict';
const fs = require('fs');
const { millerRabin } = require('./lib-extra.js');

const STATE = process.argv[2] || '/home/user/work/pellband/outputs/pellfactor-state.json';
const PART_BUDGET_MS = parseInt(process.argv[3] || '20000');
const TOTAL_BUDGET_MS = parseInt(process.argv[4] || '250000');

const MAXN = 190;
const P = [0n, 1n];
for (let n = 2; n <= MAXN; n++) P[n] = 2n * P[n - 1] + P[n - 2];

function divisorsOf(n) { const d = []; for (let i = 1; i * i <= n; i++) if (n % i === 0) { d.push(i); if (i !== n / i) d.push(n / i); } return d.sort((a, b) => a - b); }
function primitiveParts(n) {
  const divs = divisorsOf(n).filter(d => d > 1);
  const psi = new Map();
  for (const d of divs) {
    let den = 1n;
    for (const e of divs) if (e < d && d % e === 0) den *= psi.get(e);
    if (P[d] % den !== 0n) throw new Error('non-integer psi_' + d);
    psi.set(d, P[d] / den);
  }
  let prod = 1n; for (const v of psi.values()) prod *= v;
  if (prod !== P[n]) throw new Error('psi product mismatch P_' + n);
  return psi;
}

function gcdBig(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function rhoFactor(n, deadline) {
  if (n === 1n) return [];
  if (millerRabin(n)) return [n];
  if (n % 2n === 0n) return [2n, ...rhoFactor(n / 2n, deadline)];
  let seed = 1n;
  while (Date.now() < deadline) {
    let y = 2n, c = seed, m = 128n, g = 1n, r = 1n, q = 1n, x, ys;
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
      if (Date.now() > deadline) return null;
    }
    if (g === n) { g = 1n; y = ys; while (g === 1n) { y = (y * y + c) % n; g = gcdBig((x - y < 0n ? y - x : x - y), n); } }
    if (g !== n) {
      const a = rhoFactor(g, deadline), b = rhoFactor(n / g, deadline);
      if (a === null || b === null) return null;
      return [...a, ...b];
    }
    seed++;
  }
  return null;
}
function fullFactor(v, deadline) {
  const out = [];
  let n = v;
  for (const pr of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n, 43n, 47n]) { while (n % pr === 0n) { out.push(pr); n /= pr; } }
  if (n === 1n) return out;
  const res = rhoFactor(n, deadline);
  if (res === null) return null;
  for (const f of res) if (!millerRabin(f)) return null;
  out.push(...res);
  return out;
}

let st = {};
try { st = JSON.parse(fs.readFileSync(STATE, 'utf8')); } catch (e) {}
const t0 = Date.now();
for (let j = 31; j <= 46; j++) {
  if (st[j] && st[j].done) continue;
  const n = 4 * j - 1;
  const psi = primitiveParts(n);
  if (!st[j]) {
    const parts = {};
    for (const [d, v] of psi) parts[d] = { v: v.toString(), fac: null };
    st[j] = { p: P[n].toString(), idx: n, parts, done: false };
    fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
  }
  let allDone = true;
  for (const d of Object.keys(st[j].parts).map(Number).sort((a, b) => a - b)) {
    const part = st[j].parts[d];
    if (part.fac) continue;
    if (Date.now() - t0 > TOTAL_BUDGET_MS) { allDone = false; break; }
    const v = BigInt(part.v);
    const dl = Date.now() + PART_BUDGET_MS;
    const fac = fullFactor(v, dl);
    if (fac === null) { allDone = false; console.error(`j=${j} psi_${d} (${v.toString().length}d) UNRESOLVED ${PART_BUDGET_MS}ms`); continue; }
    let prod = 1n; for (const f of fac) prod *= f;
    if (prod !== v) throw new Error(`j=${j} psi_${d} product mismatch`);
    part.fac = fac.map(f => f.toString());
    console.error(`j=${j} psi_${d} (${v.toString().length}d) = ${fac.map(f => f.toString()).join('*').slice(0, 150)}`);
    fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
  }
  if (allDone && Object.values(st[j].parts).every(pp => pp.fac)) {
    const cnt = new Map();
    for (const pp of Object.values(st[j].parts)) for (const f of pp.fac) cnt.set(f, (cnt.get(f) || 0) + 1);
    let prod = 1n; for (const [f, e] of cnt) prod *= BigInt(f) ** BigInt(e);
    if (prod !== BigInt(st[j].p)) throw new Error(`j=${j} p product mismatch`);
    st[j].done = true;
    st[j].pFac = [...cnt.entries()].map(([f, e]) => f + (e > 1 ? '^' + e : '')).join('*');
    console.error(`j=${j} p COMPLETE: ${st[j].pFac.slice(0, 200)}`);
    fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
  }
  if (Date.now() - t0 > TOTAL_BUDGET_MS) { console.error('total budget stop'); break; }
}
const remaining = Object.entries(st).filter(([j, s]) => !s.done).map(([j]) => j);
console.error('remaining:', remaining.join(',') || 'none');
fs.writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
