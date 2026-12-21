#!/usr/bin/env node
// sigma_w6g_intra.js — σ-image witness tests on w6g cycle sets (Amendment 1)
// Sets available in this kit: #7..#10 (base publication data) + #32..#35
// (extracted 2026-12-11 from ckpt backup diffs before rotation loss).
// Census duplicate pairs (audit authority): (6,14),(8,9),(10,31),(11,33),
// (12,32),(15,29),(16,34),(17,35) — among available sets only (8,9) has both
// members; #32..#35 partners (#12,#11,#16,#17) are unavailable (rotated).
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

const avail = [7, 8, 9, 10, 32, 33, 34, 35];
const sets = {};
for (const k of avail) sets[k] = new Set(fs.readFileSync(`${DATA}w6g-S${k}.txt`, 'utf8').split('\n').filter(Boolean));

const img = new Map();
for (const k of avail) for (const st of sets[k]) {
  const [P, Q] = parseState(st);
  const im = sigma(D, P, Q);
  img.set(st, im ? key(im) : null);
}
console.log('Intra-set witnesses (self-conjugate signature):');
for (const k of avail) {
  let n = 0;
  for (const st of sets[k]) if (img.get(st) && sets[k].has(img.get(st))) n++;
  console.log(`  w6g #${k}: ${n}`);
}
console.log('\nCross-set witnesses (nonzero = conjugate pair evidence):');
let any = false;
for (const a of avail) for (const b of avail) {
  if (a === b) continue;
  let n = 0;
  for (const st of sets[a]) if (img.get(st) && sets[b].has(img.get(st))) n++;
  if (n > 0) { console.log(`  #${a} -> #${b}: ${n}`); any = true; }
}
if (!any) console.log('  (none)');
