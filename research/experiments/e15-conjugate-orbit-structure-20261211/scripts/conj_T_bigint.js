#!/usr/bin/env node
// conj_T_bigint.js — exact BigInt mod-P monodromy relation T_B vs T_A (fixes the double-precision
// bug in conj_orbit_events.js v2's mmulN: products up to ~1e18 exceed 2^53).
'use strict';
const fs = require('fs');
const path = require('path');
const HERE = path.dirname(__dirname);
const rec = JSON.parse(fs.readFileSync(path.join(HERE, 'output', 's1-conj-records.json'), 'utf8'));
const cycles = rec.cycles;
function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function tau(D, s, P, Q) { const a = Q > 0n ? floorDiv(P + s, Q) : -floorDiv(P + s, -Q) - 1n; const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; return [Pn, Qn]; }
function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }
function branchD(m) { const P = m.p * m.q, C = m.sign === 'pos' ? m.p - m.q : m.p + m.q, eps = m.sign === 'pos' ? 1n : -1n; const aL = 9n * P + eps * 2n * C * C; return aL * P; }
function parseBranch(br) { const m = br.match(/^(pos|neg)\((\d+),(\d+)\)$/); return { sign: m[1], p: BigInt(m[2]), q: BigInt(m[3]) }; }
const bmodel = {};
for (const c of cycles) if (!bmodel[c.br]) { const D = branchD(parseBranch(c.br)); bmodel[c.br] = { D, s: isqrt(D) }; }
const P = 1000000007n;
function mmul(x, y) { return [(x[0]*y[0]+x[1]*y[2])%P, (x[0]*y[1]+x[1]*y[3])%P, (x[2]*y[0]+x[3]*y[2])%P, (x[2]*y[1]+x[3]*y[3])%P]; }
function walkT(br, P0, Q0) {
  const { D, s } = bmodel[br];
  let hp = P0, hq = Q0; const eP = P0, eQ = Q0;
  let T = [1n, 0n, 0n, 1n]; let pos = 0;
  for (;;) {
    const a = hq > 0n ? floorDiv(hp + s, hq) : -floorDiv(hp + s, -hq) - 1n;
    const am = ((a % P) + P) % P;
    T = mmul([am, 1n, 1n, 0n], T);
    const st = tau(D, s, hp, hq); hp = st[0]; hq = st[1]; pos++;
    if (hp === eP && hq === eQ) break;
  }
  return { lam: pos, T };
}
const eventful = cycles.filter(c => c.nev > 0);
const zeroSample = cycles.filter(c => c.nev === 0 && c.lam >= 1000).slice(0, 40);
const tRel = { 'T_B=T_A^T': 0, 'T_B=T_A': 0, 'T_B=T_A^-1': 0, 'NONE': 0 };
let n = 0;
for (const c of [...eventful, ...zeroSample]) {
  const { D } = bmodel[c.br];
  const A = walkT(c.br, BigInt(c.entryP), BigInt(c.entryQ));
  if (A.lam !== c.lam) throw new Error('lam mismatch ' + c.br + '#' + c.idx);
  const sig = sigma(D, BigInt(c.entryP), BigInt(c.entryQ));
  const B = walkT(c.br, sig[0], sig[1]);
  const tt = [A.T[0], A.T[2], A.T[1], A.T[3]];
  const rel = (B.T[0]===tt[0]&&B.T[1]===tt[1]&&B.T[2]===tt[2]&&B.T[3]===tt[3]) ? 'T_B=T_A^T'
    : (B.T[0]===A.T[0]&&B.T[1]===A.T[1]&&B.T[2]===A.T[2]&&B.T[3]===A.T[3]) ? 'T_B=T_A' : 'NONE';
  tRel[rel] = (tRel[rel] || 0) + 1;
  n++;
  if (n % 20 === 0) console.log('  ' + n + ' done');
}
console.log('exact BigInt mod-P T relation over ' + n + ' cycles (57 eventful + 40 zero-sample): ' + JSON.stringify(tRel));
