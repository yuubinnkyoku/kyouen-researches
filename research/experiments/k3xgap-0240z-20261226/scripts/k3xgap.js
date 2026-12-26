#!/usr/bin/env node
// k3xgap.js — XGAP lemma numerical check: in every odd-band k=3 class (q0=3),
// every pairwise x-distance g is a multiple of 3 (chord equation q0 | 2g, q0 odd => q0 | g).
// Also records the realized (D_x, D_y, z) shape distribution to see which bad-config
// shapes ever occur (D_x in {1,2,4} must never occur in a bad config).
'use strict';
const MMAX = parseInt(process.env.MMAX || '1000000', 10);
const LIM = Math.max(Math.floor(MMAX / 25), 1000);
const sieve = new Uint8Array(LIM + 1); sieve.fill(1); sieve[0] = sieve[1] = 0;
for (let i = 2; i * i <= LIM; i++) if (sieve[i]) for (let j = i * i; j <= LIM; j += i) sieve[j] = 0;
const isPrime = (n) => n <= LIM && sieve[n] === 1;
const qList = [], aList = [], bList = [];
{
  const amax = Math.ceil(Math.sqrt(LIM));
  for (let b = 1; b <= amax; b++) { const b2 = b * b;
    for (let a = b + 1; ; a++) { const s = a * a + b2; if (s > LIM) break;
      if (s % 12 === 1 && isPrime(s)) { qList.push(s); aList.push(a); bList.push(b); } } }
  const idx = qList.map((q, i) => i).sort((i, j) => qList[i] - qList[j]);
  qList.length = 0; aList.length = 0; bList.length = 0;
  for (const i of idx) { qList.push(0); } // placeholder to rebuild
  qList.length = 0; aList.length = 0; bList.length = 0;
  const qs = idx.map(i => ({ q: 0 })); // rebuild properly
  // simpler: collect then sort
}
// rebuild lists properly
{
  const tmp = [];
  const amax = Math.ceil(Math.sqrt(LIM));
  for (let b = 1; b <= amax; b++) { const b2 = b * b;
    for (let a = b + 1; ; a++) { const s = a * a + b2; if (s > LIM) break;
      if (s % 12 === 1 && isPrime(s)) tmp.push([s, a, b]); } }
  tmp.sort((x, y) => x[0] - y[0]);
  for (const [q, a, b] of tmp) { qList.push(q); aList.push(a); bList.push(b); }
}
function repOfP(p) { for (let b = 1; b * b * 2 < p; b++) { const r = p - b * b; const a = Math.round(Math.sqrt(r)); if (a * a === r && a > b) return [a, b]; } return null; }
function classPoints(comps, A0) {
  const pts = [];
  for (const [A, B] of comps) {
    let R0, S0; if (B % 3 === 0) { R0 = A; S0 = B; } else { R0 = B; S0 = A; }
    const target = (3 - A0) % 3;
    const R = ((R0 % 3) + 3) % 3 === target ? R0 : -R0;
    pts.push([R, S0]);
  }
  return pts;
}
let classes = 0, xgapFail = 0, shapeDist = new Map(), badCfg = 0;
const pmax = Math.floor(Math.sqrt(MMAX));
for (let p = 5; p <= pmax; p++) {
  if (p % 12 !== 5 || !isPrime(p)) continue;
  const [al, be] = repOfP(p);
  const qcap = Math.floor(MMAX / (p * p));
  const a2b2 = al * al - be * be, tw = 2 * al * be;
  for (let qi = 0; qi < qList.length; qi++) {
    const q = qList[qi]; if (q > qcap) break; if (q === p) continue;
    const a = aList[qi], b = bList[qi];
    const z1r = a2b2 * a - tw * b, z1i = -(tw * a + a2b2 * b);
    const z2r = p * a, z2i = -p * b;
    const z3r = a2b2 * a + tw * b, z3i = tw * a - a2b2 * b;
    const comps = [[Math.abs(z1r), Math.abs(z1i)], [z2r, Math.abs(z2i)], [Math.abs(z3r), Math.abs(z3i)]];
    const r = [], S = []; let ok = true;
    for (let j = 0; j < 3; j++) {
      const [c1, c2] = comps[j];
      if (c1 % 3 === 0 && c2 % 3 !== 0) { S.push(c1); r.push(c2); }
      else if (c2 % 3 === 0 && c1 % 3 !== 0) { S.push(c2); r.push(c1); }
      else { ok = false; break; }
    }
    if (!ok) continue;
    const M = p * p * q;
    for (const A0 of [1, 2]) {
      const pts = classPoints(comps, A0);
      const xy = pts.map(([R, S0]) => [(R + A0) / 3, S0 / 3]);
      const xs = xy.map(pt => pt[0]), ys = xy.map(pt => pt[1]);
      classes++;
      // XGAP check: all pairwise x-distances divisible by 3
      for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
        const g = Math.abs(xs[i] - xs[j]);
        if (g % 3 !== 0) { xgapFail++; console.error('XGAP FAIL', M, p, q, A0, xs); }
      }
      // shape (D_x, D_y, z) of the p/q assignment
      const X = Math.max(...xs) - Math.min(...xs);
      const ysort = ys.slice().sort((x, y) => y - x);
      const T = ysort[0] + ysort[1];
      const bb = xs.map((x, i) => x + ys[i]), aa = xs.map((x, i) => x - ys[i]);
      let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
      let qi2 = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi2]) qi2 = i;
      const Dx = X - (xs[pi] - xs[qi2]);
      const Dy = T - (ys[pi] + ys[qi2]);
      const z = aa[pi] - bb[qi2];
      const D = 2 * Math.max(Dy, Dx + z) - z;
      const key = JSON.stringify([z, Dx, Dy]);
      shapeDist.set(key, (shapeDist.get(key) || 0) + 1);
      if (D < 6) { badCfg++; console.error('BAD', M, p, q, A0, z, Dx, Dy, D); }
    }
  }
}
console.log(JSON.stringify({ MMAX, classes, xgapFail, badCfg }));
const entries = [...shapeDist.entries()].map(([k, v]) => ({ shape: k, count: v }));
entries.sort((x, y) => y.count - x.count);
console.log('top shapes:', JSON.stringify(entries.slice(0, 20)));
console.log('distinct shapes:', entries.length);
