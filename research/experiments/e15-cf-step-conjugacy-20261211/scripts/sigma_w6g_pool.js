#!/usr/bin/env node
// sigma_w6g_pool.js — one-directional pool witness test for w6g duplicate
// pairs whose partner sets were lost to backup rotation (Amendment 1).
//
// Pool = data/w6g-pool-assigned.txt: the in-flight main walker's ckpt
// 'assigned' snapshot at cyclesDone=35 (2615 states = all states assigned in
// cycles #1..#35; snapshot pinned 2026-12-11 ~18:2xZ, in-flight, no steps).
// For x in a known cycle set S_k: sigma(x) in the pool means sigma(x) lies on
// a DISCOVERED cycle, namely sigma(orbit_k), whose length is lam_k by the
// conjugacy corollary. So a pool hit attributes sigma(x) to the census cycle(s)
// with lam = lam_k. Caveat: cycles #27/#28 have unrecorded lam (disclosed);
// attribution is to the only RECORDED lam_k cycle.
//
// Expected (from the census audit + base V2 + Amendment intra results):
//   #7  self-conjugate (intra=2): sigma(S7) ∩ pool must equal the intra count
//   #8  -> orbit9: 1 (base V2 witness)   #9 -> orbit8: 1
//   #10 -> orbit31, #32 -> orbit12, #33 -> orbit11, #34 -> orbit16,
//   #35 -> orbit17: partner sets lost; counts are NEW one-directional witnesses
'use strict';
const fs = require('fs');
const DATA = 'data/';
function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }
const key = (st) => `${st[0]}/${st[1]}`;
function parseState(s) { const i = s.indexOf('/'); return [BigInt(s.slice(0, i)), BigInt(s.slice(i + 1))]; }
function branchD(sign, p, q) {
  const P = p * q, C = sign === 'pos' ? p - q : p + q, eps = sign === 'pos' ? 1n : -1n;
  return (9n * P + eps * 2n * C * C) * P;
}
const D = branchD('neg', 1338397n, 1020548n); // w6g branch key neg(1338397,1020548)

const pool = new Set(fs.readFileSync(DATA + 'w6g-pool-assigned.txt', 'utf8').split('\n').filter(Boolean));
console.log('pool size:', pool.size);

const avail = [7, 8, 9, 10, 32, 33, 34, 35];
const sets = {};
for (const k of avail) sets[k] = new Set(fs.readFileSync(`${DATA}w6g-S${k}.txt`, 'utf8').split('\n').filter(Boolean));
for (const k of avail) { let bad = 0; for (const st of sets[k]) if (!pool.has(st)) bad++; if (bad) { console.log(`WARNING S${k} not in pool: ${bad}`); process.exit(1); } }

const expected = { 7: 2, 8: 1, 9: 1, 10: 0, 32: 2, 33: 2, 34: 0, 35: 0 };
let bad = 0;
console.log('\none-directional witnesses sigma(S_k) ∩ pool (intra in parentheses):');
for (const k of avail) {
  let inPool = 0, inSelf = 0, nonDiv = 0;
  for (const st of sets[k]) {
    const [P, Q] = parseState(st);
    const im = sigma(D, P, Q);
    if (!im) { nonDiv++; continue; }
    const ik = key(im);
    if (pool.has(ik)) { inPool++; if (sets[k].has(ik)) inSelf++; }
  }
  const ok = k === 7 ? inPool === expected[7] && inSelf === expected[7] : inPool === expected[k];
  console.log(`  #${k} (${sets[k].size} states): pool hits = ${inPool} (intra ${inSelf}), non-div ${nonDiv} — expected ${expected[k]} ${ok ? 'OK' : 'MISMATCH'}`);
  if (!ok) bad++;
}
console.log(`\nSIGMA_W6G_POOL_BAD=${bad}`);
process.exit(bad ? 1 : 0);
