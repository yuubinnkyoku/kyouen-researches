#!/usr/bin/env node
// conj_domain_scan.js — scan orbits of the T-relation failures for domain/reduced violations
// Domain (K2145): 0 <= s-P < Qbar where Qbar=(D-P^2)/Q. Reduced: sqrtD-P < Q < sqrtD+P.
// 11x11 remains UNKNOWN.
'use strict';
const fs = require('fs');
const path = require('path');
const HERE = path.dirname(__dirname);
const rec = JSON.parse(fs.readFileSync(path.join(HERE, 'output', 's1-conj-records.json'), 'utf8'));
const cycles = rec.cycles;
function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function tau(D, s, P, Q) { const a = Q > 0n ? floorDiv(P + s, Q) : -floorDiv(P + s, -Q) - 1n; const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; return [Pn, Qn]; }
function branchD(m) { const P = m.p * m.q, C = m.sign === 'pos' ? m.p - m.q : m.p + m.q, eps = m.sign === 'pos' ? 1n : -1n; const aL = 9n * P + eps * 2n * C * C; return aL * P; }
function parseBranch(br) { const m = br.match(/^(pos|neg)\((\d+),(\d+)\)$/); return { sign: m[1], p: BigInt(m[2]), q: BigInt(m[3]) }; }
const bmodel = {};
for (const c of cycles) if (!bmodel[c.br]) { const D = branchD(parseBranch(c.br)); bmodel[c.br] = { D, s: isqrt(D) }; }

function scan(c) {
  const { D, s } = bmodel[c.br];
  let P = BigInt(c.entryP), Q = BigInt(c.entryQ); const eP = P, eQ = Q;
  let domViol = 0, redViol = 0, pos = 0; const domExamples = [];
  for (;;) {
    const Qb = (D - P * P) / Q;
    const sP = s - P;
    if (!(0n <= sP && sP < Qb)) { domViol++; if (domExamples.length < 3) domExamples.push({ pos, P: P.toString(), Q: Q.toString(), Qb: Qb.toString() }); }
    // reduced: sqrtD - P < Q < sqrtD + P  (use s < sqrtD < s+1)
    const rD = s; // lower bound sqrtD > s
    if (!(Q > rD - P && Q < rD + 1n + P)) redViol++;
    const st = tau(D, s, P, Q); P = st[0]; Q = st[1]; pos++;
    if (P === eP && Q === eQ) break;
  }
  return { lam: pos, domViol, redViol, domExamples };
}
const targets = [
  ['pos(4373,3293)', 1], ['pos(12385,109)', 3], ['pos(4181,3137)', 4], ['pos(8149,949)', 0], ['pos(9685,73)', 6], ['pos(2197,1945)', 1],
  // controls that passed T^T:
  ['neg(949,493)', 1], ['neg(377,197)', 0], ['pos(89,17)', 0], ['neg(260,181)', 9],
];
for (const [br, idx] of targets) {
  const c = cycles.find(x => x.br === br && x.idx === idx);
  if (!c) { console.log(br + '#' + idx + ' not found'); continue; }
  const r = scan(c);
  console.log(br + '#' + idx + ' lam=' + r.lam + ' domViol=' + r.domViol + ' redViol=' + r.redViol + (r.domExamples.length ? ' ex=' + JSON.stringify(r.domExamples) : ''));
}
