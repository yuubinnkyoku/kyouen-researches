#!/usr/bin/env node
'use strict';
// diag.js — theta0 coincidence-family diagnostic (involution-theta0 kit).
// Lists every crossing pair of signed atom trig curves inside the window
// region (pi/(4k-3), pi/(4k-5)) for k=10,11, with s* = 4k - pi/theta*.
// Expected: all s* = 4.000000 (crossings only at theta0 = pi/(4k-4)),
// families P (a+b=2k-2: f_a=-f_b, g_a=g_b), Q (a+b=4k-4: f/g supplementary),
// R (f{X-2}=g{X-2}='1'), E (f_X=g_2), A (f_2=-g_X), Z (k odd: f_{k-1}=0).
const PI = Math.PI;
function atomTrig(K, idx, theta) { if (idx === 2 * K) return Math.SQRT1_2; const r = (idx >> 1) + 1; const a = 2 * r; return (idx & 1) === 0 ? Math.sin(a * theta - PI / 4) : Math.sin(a * theta + PI / 4); }
function atomName(K, idx) { return idx === 2 * K ? '1' : ((idx & 1) === 0 ? 'f' : 'g') + (2 * ((idx >> 1) + 1)); }
for (const K of [10, 11]) {
  const lo = PI / (4 * K - 3), hi = PI / (4 * K - 5), th0 = PI / (4 * K - 4);
  const curves = [];
  for (let idx = 0; idx <= 2 * K; idx++) for (const sg of [1, -1]) curves.push({ idx, sg });
  const val = (c, th) => c.sg * atomTrig(K, c.idx, th);
  console.log(`K=${K} theta0=${th0}`);
  for (let i = 0; i < curves.length; i++) for (let j = i + 1; j < curves.length; j++) {
    const c1 = curves[i], c2 = curves[j];
    if (c1.idx === c2.idx) continue;
    const d = th => val(c1, th) - val(c2, th);
    let prev = d(lo), prevTh = lo; const step = (hi - lo) / 8001;
    for (let g = 1; g <= 8001; g++) {
      const th = lo + g * step; const cur = d(th);
      if (prev * cur < 0) {
        let a = prevTh, b = th, fa = prev;
        for (let it = 0; it < 70; it++) { const m = (a + b) / 2; const fm = d(m); if (fa * fm <= 0) b = m; else { a = m; fa = fm; } }
        const xs = (a + b) / 2;
        console.log(`  ${(c1.sg > 0 ? '+' : '-')}${atomName(K, c1.idx)} x ${(c2.sg > 0 ? '+' : '-')}${atomName(K, c2.idx)} at s=${(4 * K - PI / xs).toFixed(6)}`);
      }
      prev = cur; prevTh = th;
    }
  }
}
