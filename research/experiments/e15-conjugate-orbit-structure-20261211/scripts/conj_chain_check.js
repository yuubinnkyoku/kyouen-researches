#!/usr/bin/env node
// conj_chain_check.js — verify the state-level chain sigma(x_i) == y_{lam-i} for T-failure cycles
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

function walkStates(c) {
  const { D, s } = bmodel[c.br];
  let P = BigInt(c.entryP), Q = BigInt(c.entryQ); const eP = P, eQ = Q;
  const st = [[P, Q]];
  for (;;) { const t = tau(D, s, P, Q); P = t[0]; Q = t[1]; if (P === eP && Q === eQ) break; st.push([P, Q]); }
  return st;
}
const targets = [['pos(9685,73)', 6], ['pos(4181,3137)', 4], ['neg(949,493)', 1]];
for (const [br, idx] of targets) {
  const c = cycles.find(x => x.br === br && x.idx === idx);
  const { D } = bmodel[c.br];
  const A = walkStates(c);
  const sig = sigma(D, BigInt(c.entryP), BigInt(c.entryQ));
  const Bc = { br: c.br, entryP: sig[0].toString(), entryQ: sig[1].toString() };
  const B = walkStates(Bc);
  const lam = A.length;
  let chainOK = 0, chainBad = 0; const badIdx = [];
  for (let i = 0; i < lam; i++) {
    const si = sigma(D, A[i][0], A[i][1]);
    const j = (lam - i) % lam;
    if (si && si[0] === B[j][0] && si[1] === B[j][1]) chainOK++; else { chainBad++; if (badIdx.length < 5) badIdx.push({ i, j, A_i: A[i].map(String), sigma_img: si ? si.map(String) : null, B_j: B[j].map(String) }); }
  }
  console.log(br + '#' + idx + ' lam=' + lam + ' (B len=' + B.length + ') chainOK=' + chainOK + ' chainBad=' + chainBad);
  for (const b of badIdx) console.log('   break at i=' + b.i + ' (j=' + b.j + '): x_i=' + b.A_i + ' sigma=' + b.sigma_img + ' y_j=' + b.B_j);
}
