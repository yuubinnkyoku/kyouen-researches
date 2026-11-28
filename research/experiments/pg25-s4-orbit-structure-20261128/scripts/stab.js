/* stab-orbit analysis for size-13 rep and 15-4 rep */
'use strict';
const fs = require('fs');
const Q = 5;
const pts = [];
for (let a = 0; a < Q; a++) for (let b = 0; b < Q; b++) for (let c = 0; c < Q; c++) {
  if (!a && !b && !c) continue;
  if (!(a === 1 || (!a && b === 1) || (!a && !b && c === 1))) continue;
  pts.push([a, b, c]);
}
const N = pts.length;
const idx = new Map(); pts.forEach((p, i) => idx.set(p.join(','), i));
const lineMasks = [], linePts = [];
for (let a = 0; a < Q; a++) for (let b = 0; b < Q; b++) for (let c = 0; c < Q; c++) {
  if (!a && !b && !c) continue;
  if (!(a === 1 || (!a && b === 1) || (!a && !b && c === 1))) continue;
  let m = 0, list = [];
  for (let p = 0; p < N; p++) {
    const [x, y, z] = pts[p];
    if ((a * x + b * y + c * z) % Q === 0) { m |= (1 << p); list.push(p); }
  }
  lineMasks.push(m); linePts.push(list);
}
const linesThrough = Array.from({length: N}, () => []);
for (let L = 0; L < 31; L++) for (const p of linePts[L]) linesThrough[p].push(L);
function lineThrough(p, q) { for (const L of linesThrough[p]) if (lineMasks[L] & (1 << q)) return L; throw new Error('no line'); }
function popcount(m) { let c = 0; while (m) { m &= m - 1; c++; } return c; }
function maskPts(m) { const r = []; for (let p = 0; p < N; p++) if (m & (1 << p)) r.push(p); return r; }
function matApplyPerm(M) {
  const perm = new Int8Array(N);
  for (let p = 0; p < N; p++) {
    const [x, y, z] = pts[p];
    const v = [0, 1, 2].map(r => (M[r][0] * x + M[r][1] * y + M[r][2] * z) % Q);
    let lead = v[0] ? v[0] : (v[1] ? v[1] : v[2]);
    let inv = 1; for (let f = 1; f < Q; f++) if ((lead * f) % Q === 1) { inv = f; break; }
    const w = v.map(t => (t * inv) % Q);
    perm[p] = idx.get(w.join(','));
  }
  return perm;
}
const GENS1 = [
  [[1, 1, 0], [0, 1, 0], [0, 0, 1]],
  [[1, 0, 0], [0, 1, 1], [0, 0, 1]],
  [[0, 1, 0], [0, 0, 1], [1, 0, 0]],
  [[2, 0, 0], [0, 1, 0], [0, 0, 1]],
];
function permApplyMask(perm, mask) { let r = 0; for (let p = 0; p < N; p++) if (mask & (1 << p)) r |= (1 << perm[p]); return r; }
function buildGroup(genMats) {
  const gens = genMats.map(matApplyPerm);
  const seen = new Map();
  const idPerm = new Int8Array(N); for (let i = 0; i < N; i++) idPerm[i] = i;
  const key = (p) => Buffer.from(p).toString('base64');
  seen.set(key(idPerm), idPerm);
  const queue = [idPerm];
  while (queue.length) {
    const g = queue.shift();
    for (const gen of gens) {
      const comp = new Int8Array(N);
      for (let p = 0; p < N; p++) comp[p] = gen[g[p]];
      const k = key(comp);
      if (!seen.has(k)) { seen.set(k, comp); queue.push(comp); }
    }
  }
  return [...seen.values()];
}
const GRP = buildGroup(GENS1);
console.error('group order', GRP.length);

function stabOf(mask) { return GRP.filter(g => permApplyMask(g, mask) === mask); }
function stabPointOrbits(stab) {
  const seen = new Set(); const orbits = [];
  for (let p = 0; p < N; p++) {
    if (seen.has(p)) continue;
    const o = new Set([p]); const stack = [p];
    while (stack.length) { const q = stack.pop(); for (const g of stab) { const t = g[q]; if (!o.has(t)) { o.add(t); stack.push(t); } } }
    for (const q of o) seen.add(q);
    orbits.push({ pts: [...o].sort((a, b) => a - b) });
  }
  return orbits;
}
function isArc(m) {
  const P = maskPts(m);
  for (let i = 0; i < P.length; i++) for (let j = i+1; j < P.length; j++) for (let k = j+1; k < P.length; k++)
    if (lineMasks[lineThrough(P[i], P[j])] & (1 << P[k])) return false;
  return true;
}
function safe(m, s) { for (const L of lineMasks) if (popcount(L & m) > s) return false; return true; }
function maximal(m, s) { if (!safe(m, s)) return false; for (let p = 0; p < N; p++) { if (m & (1 << p)) continue; if (safe(m | (1 << p), s)) return false; } return true; }

function analyze(name, S) {
  console.log('===', name, 'S =', JSON.stringify(maskPts(S)), '===');
  const stab = stabOf(S);
  console.log('stab order', stab.length);
  const po = stabPointOrbits(stab);
  console.log('stab point-orbit sizes:', po.map(o => o.pts.length).sort((a, b) => a - b).join('+'));
  for (const o of po) {
    const inter = o.pts.filter(p => S & (1 << p)).length;
    console.log('  orbit', JSON.stringify(o.pts), 'size', o.pts.length, 'in S:', inter, o.pts.length >= 3 ? 'arc:' + isArc(o.pts.reduce((m,p)=>m|(1<<p),0)) : '');
  }
  return { stab, po };
}
const r13 = analyze('size-13 rep', 0x000739e7);
const r154 = analyze('orbit15-4 rep', 0x006b5f27);
