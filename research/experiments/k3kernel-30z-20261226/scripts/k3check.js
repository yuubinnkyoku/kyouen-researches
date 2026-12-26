#!/usr/bin/env node
// k3check.js — (1) fixed 4-pattern (3,0) detection (P-a..P-d) over the full
// gap-9 family enumeration; (2) exact cross-check against the E-KER 104-list.
'use strict';
const MMAX = parseInt(process.env.MMAX || '2000000', 10);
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
  // sort by q ascending (the enumeration breaks on q > qcap, so the list MUST be sorted)
  const idx = qList.map((q, i) => i).sort((i, j) => qList[i] - qList[j]);
  const ql2 = idx.map(i => qList[i]), al2 = idx.map(i => aList[i]), bl2 = idx.map(i => bList[i]);
  qList.length = 0; aList.length = 0; bList.length = 0;
  qList.push(...ql2); aList.push(...al2); bList.push(...bl2);
}
function repOfP(p) { for (let b = 1; b * b * 2 < p; b++) { const r = p - b * b; const a = Math.round(Math.sqrt(r)); if (a * a === r && a > b) return [a, b]; } return null; }
function classPoints(pairs, A0) {
  const pts = [];
  for (const [A, B] of pairs) {
    let R0, S0; if (B % 3 === 0) { R0 = A; S0 = B; } else { R0 = B; S0 = A; }
    const target = (3 - A0) % 3;
    const R = ((R0 % 3) + 3) % 3 === target ? R0 : -R0;
    pts.push([R, S0]);
  }
  return pts;
}
let gap9 = 0, shape30 = 0, badCfg = 0;
const gapList = []; // {M, p, q, A0, z, Dx, Dy, D}
const shapeRecs = [];
const pmax = Math.floor(Math.sqrt(MMAX));
for (let p = 5; p <= pmax; p++) {
  if (p % 12 !== 5 || !isPrime(p)) continue;
  const [al, be] = repOfP(p);
  if (al % 3 === 0 || be % 3 === 0) continue;      // cannot happen for p≡2 mod 3, defensive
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
    const g12 = Math.abs(r[0] - r[1]) === 9 || r[0] + r[1] === 9;
    const g23 = Math.abs(r[1] - r[2]) === 9 || r[1] + r[2] === 9;
    if (!g12 && !g23) continue;
    const M = p * p * q;
    for (const A0 of [1, 2]) {
      const pts = classPoints(comps, A0);
      const Rv = pts.map(pt => pt[0]);
      const realGap = [0,1,2].some(i => [0,1,2].some(j => i<j && Math.abs(Rv[i]-Rv[j]) === 9));
      if (!realGap) continue;
      gap9++;
      // geometry
      const xy = pts.map(([R, S0]) => [(R + A0) / 3, S0 / 3]);
      const xs = xy.map(pt => pt[0]), ys = xy.map(pt => pt[1]);
      const X = Math.max(...xs) - Math.min(...xs);
      const ysort = ys.slice().sort((x, y) => y - x);
      const T = ysort[0] + ysort[1];
      const bb = xs.map((x, i) => x + ys[i]), aa = xs.map((x, i) => x - ys[i]);
      let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
      let qi2 = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi2]) qi2 = i;
      const Dx = X - (xs[pi] - xs[qi2]);
      const Dy = T - (ys[pi] + ys[qi2]);
      const z = aa[pi] - bb[qi2];
      const D = 2 * Math.max(X, T) - (Math.max(...bb) - Math.min(...aa));
      gapList.push({ M, p, q, A0, z, Dx, Dy, D });
      if (D < 6) { badCfg++; console.error('BAD', M, p, q, A0, z, Dx, Dy, D); }
      // 4-pattern (3,0) detection
      const order = [0, 1, 2].sort((i, j) => Rv[i] - Rv[j]); // ascending x
      const [i0, i1, i2] = order; // x-min, mid, x-max
      const gapTop = Math.abs(Rv[i2] - Rv[i1]) === 9;
      const gapBot = Math.abs(Rv[i1] - Rv[i0]) === 9;
      let pat = null;
      if (gapTop && Dy === 0) {
        if (pi === i1 && qi2 === i0) pat = 'P-a';
        else if (pi === i2 && qi2 === i1 && gapBot) pat = 'P-b';
      }
      if (gapBot && Dy === 0) {
        if (pi === i2 && qi2 === i1) pat = (pat || 'P-c');
        else if (pi === i1 && qi2 === i0 && gapTop) pat = (pat || 'P-d');
      }
      if (pat) {
        shape30++;
        shapeRecs.push({ M, p, q, A0, al, be, a, b, z, Dx, Dy, D, pat, pts: xy });
      }
    }
  }
}
console.log(JSON.stringify({ MMAX, gap9instances: gap9, distinctM: new Set(gapList.map(g=>g.M)).size, shape30, badCfg, minZ: Math.min(...shapeRecs.map(s=>s.z)), maxD30: Math.max(...shapeRecs.map(s=>s.D)) }));
require('fs').writeFileSync(__dirname + '/outputs/gaplist.json', JSON.stringify(gapList));
require('fs').writeFileSync(__dirname + '/outputs/shape30-4pat.json', JSON.stringify(shapeRecs, null, 1));
// cross-check vs E-KER
try {
  const ek = JSON.parse(require('fs').readFileSync(__dirname + '/outputs/ek-list-2m.json', 'utf8'));
  const ekInst = new Set(); const ekM = new Set();
  for (const row of (Array.isArray(ek) ? ek : ek.instances || ek.list || [])) {
    ekInst.add(JSON.stringify([row.M ?? row.m, row.A0 ?? row.a0 ?? row.class ?? row.c]));
    ekM.add(row.M ?? row.m);
  }
  const mine = new Set(gapList.map(g => JSON.stringify([g.M, g.A0])));
  const mineM = new Set(gapList.map(g => g.M));
  let onlyEK = [], onlyMine = [];
  for (const k of ekInst) if (!mine.has(k)) onlyEK.push(k);
  for (const k of mine) if (!ekInst.has(k)) onlyMine.push(k);
  console.log('EK instances:', ekInst.size, 'EK distinct M:', ekM.size, '| mine:', mine.size, 'distinct M:', mineM.size);
  console.log('only-in-EK:', onlyEK.slice(0, 20));
  console.log('only-in-mine:', onlyMine.slice(0, 20));
} catch (e) { console.log('EK cross-check skipped:', e.message); }
