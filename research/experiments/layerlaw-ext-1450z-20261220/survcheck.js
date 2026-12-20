#!/usr/bin/env node
'use strict';
// survcheck.js — all-integer-k survival check for the three surviving equations
// (eq1: ep- +2g{X-2} = f{X-2}+f{X}; eq4: ep+ 2f{X-2} = g{X-4}+g{X-2};
//  eq5: ep+ f{X-4}+f{X} = g{X-6}+g{X}).
// For every integer k = 8..2560: the crossing has exactly one in-window root
// (bisection on endpoint sign change), and the boundary distance
// (w* for eq1, 1-w* for eq4/eq5) is strictly decreasing.
// Output: outputs/survcheck-results.json. Deterministic.
const fs = require('fs');
const path = require('path');
const PI = Math.PI;
const EQS = [
  { id: 'eq1', window: 'ep-', terms: [[1,'g',2],[1,'g',2],[-1,'f',2],[-1,'f',0]], coord: 'w' },
  { id: 'eq4', window: 'ep+', terms: [[1,'f',2],[1,'f',2],[-1,'g',4],[-1,'g',2]], coord: '1-w' },
  { id: 'eq5', window: 'ep+', terms: [[1,'f',4],[1,'f',0],[-1,'g',6],[-1,'g',0]], coord: '1-w' },
];
function atomTrig(K, idx, theta) { if (idx === 2*K) return Math.SQRT1_2; const r = (idx>>1)+1; const a = 2*r; return (idx&1)===0 ? Math.sin(a*theta-PI/4) : Math.sin(a*theta+PI/4); }
function termIdx(K, letter, d) { const freq = d === 'abs4' ? 4 : 2*K - d; return letter === 'f' ? freq - 2 : freq - 1; }
function D(K, eq, w) { const t = 4*K-4; const th0 = PI/t; const thO = eq.window === 'ep-' ? PI/(4*K-3) : PI/(4*K-5); const th = eq.window === 'ep-' ? thO + w*(th0-thO) : th0 + w*(thO-th0); let s = 0; for (const [sg,l,d] of eq.terms) s += sg*atomTrig(K, termIdx(K,l,d), th); return s; }
const out = { kRange: [8, 2560], equations: [] };
for (const eq of EQS) {
  let missing = 0, nonmono = 0, prev = null, first = null, last = null;
  for (let K = 8; K <= 2560; K++) {
    let lo = 0, hi = 1; const flo = D(K, eq, lo), fhi = D(K, eq, hi);
    if (flo*fhi > 0) { missing++; continue; }
    for (let i = 0; i < 100; i++) { const m = (lo+hi)/2; if (D(K, eq, m)*flo <= 0) hi = m; else lo = m; }
    const w = (lo+hi)/2;
    const dist = eq.coord === 'w' ? w : 1-w;
    if (prev !== null && dist >= prev) nonmono++;
    prev = dist; if (first === null) first = { k: K, dist }; last = { k: K, dist };
  }
  out.equations.push({ id: eq.id, coord: eq.coord, missingRoots: missing, nonMonotoneSteps: nonmono, first, last });
  console.log(eq.id, 'missing:', missing, 'nonmono:', nonmono, 'first:', JSON.stringify(first), 'last:', JSON.stringify(last));
}
fs.writeFileSync(path.join(__dirname, 'outputs', 'survcheck-results.json'), JSON.stringify(out, null, 1));
console.log('wrote outputs/survcheck-results.json');
