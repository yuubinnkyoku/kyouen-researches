// greedy_2bm_T.js — randomized greedy witness finder for B(2,b,m) circle-4
// safe sets of target size T. Independent of the decide procedure: it only
// SEARCHES for a witness (lower bound); any witness found is re-verified
// against the FULL catalog before being reported, and the published
// witness_check.py (catalog-free Fraction) check is done offline.
//
// Conflict tracking: conflict[x] = #{triplets {a,b,c} subset of chosen with
// {x,a,b,c} forbidden}. Adding x is safe iff conflict[x] == 0. When p is
// added, for every forbidden quad {p, w, s1, s2} (all 3 placements of p):
//   w,s1,s2 all chosen -> violation; exactly one of (w,s1,s2) outside ->
//   conflict[outside]++; else nothing.
//
// Usage: node greedy_2bm_T.js <catalog.json> <T> [restarts] [seed]
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const T = parseInt(process.argv[3], 10);
const restarts = parseInt(process.argv[4] || '200000', 10);
const SEED = parseInt(process.argv[5] || '12345', 10);
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('x must be 2-valued');
const N = cat.n_points;

// point index: for each point p, list of [w, s1, s2] meaning quad {p,w,s1,s2}
const pointIdx = Array.from({ length: N }, () => []);
for (const q of cat.quads) {
  const [q0, q1, q2, q3] = q;
  const parts = [[[q0, q1], [q2, q3]], [[q0, q2], [q1, q3]], [[q0, q3], [q1, q2]]];
  for (const [[u, v], [s1, s2]] of parts) {
    pointIdx[u].push([v, s1, s2]);
    pointIdx[v].push([u, s1, s2]);
  }
}

function mulberry32(s) {
  return function () {
    s |= 0; s = (s + 0x6D2B79F5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rnd = mulberry32(SEED);

function safeFull(set) {
  const inSet = new Uint8Array(N);
  for (const p of set) inSet[p] = 1;
  for (const q of cat.quads) {
    let c = 0;
    for (const p of q) c += inSet[p];
    if (c === 4) return false;
  }
  return true;
}

const t0 = Date.now();
let best = 0, bestSet = null;
let done = false;
for (let r = 0; r < restarts && !done; r++) {
  const order = Array.from({ length: N }, (_, i) => i);
  for (let i = N - 1; i > 0; i--) { const j = (rnd() * (i + 1)) | 0; const t = order[i]; order[i] = order[j]; order[j] = t; }
  const chosen = [];
  const inChosen = new Uint8Array(N);
  const conflict = new Uint32Array(N);
  for (const p of order) {
    if (conflict[p] !== 0) continue;
    // tentative add: check for violation and collect conflict increments
    let viol = false;
    const incs = [];
    for (const [w, s1, s2] of pointIdx[p]) {
      const cw = inChosen[w], c1 = inChosen[s1], c2 = inChosen[s2];
      const cnt = cw + c1 + c2;
      if (cnt === 3) { viol = true; break; }
      if (cnt === 2) {
        // exactly one of w,s1,s2 outside -> conflict[outside]++
        if (!cw) incs.push(w);
        else if (!c1) incs.push(s1);
        else incs.push(s2);
      }
    }
    if (viol) { conflict[p] = 1; continue; } // mark blocked this restart
    chosen.push(p); inChosen[p] = 1;
    for (const x of incs) conflict[x]++;
    if (chosen.length > best) { best = chosen.length; bestSet = chosen.slice(); }
    if (best >= T) { done = true; break; }
  }
  if (r % 20000 === 0 && r > 0) console.error('r=' + r + ' best=' + best + ' t=' + ((Date.now() - t0) / 1000 | 0) + 's');
}
const report = {
  box: cat.box, target: T, restarts_run: restarts, seed: SEED,
  best_size: best,
  witness: bestSet,
  witness_reverified_full_catalog: bestSet ? safeFull(bestSet) : null,
  wall_ms: Date.now() - t0,
};
console.log(JSON.stringify(report, null, 1));
