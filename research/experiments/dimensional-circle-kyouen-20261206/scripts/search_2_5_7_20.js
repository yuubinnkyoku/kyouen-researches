// search_2_5_7_20.js - decide whether K_circ(2,5,7) can reach 20.
// Budget theorem (K1755): any safe set S in B(2,5,7) with |S|=20 must have row sizes
// (rows = fixed (x,y), 10 rows) of type A (all rows size 2, budget 10/11) or
// type B (one row size 3 + eight rows size 2 + one row size 1, budget 11/11),
// and the 2b row pair-sum sets Sum2 must be pairwise disjoint in [1,11].
// This script: phase 1 = random sampling of sum-disjoint structures + full
// catalog safety check; phase 2 = exhaustive DFS over the same structure space
// with incremental quad-count safety pruning. Node/time capped.
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const [a, b, c] = cat.box;  // 2,5,7
const N = cat.n_points, quads = cat.quads;
const byPoint = Array.from({length: N}, () => []);
for (const q of quads) for (let i = 0; i < 4; i++) byPoint[q[i]].push(q);
const pid = (x, y, z) => x + a * (y + b * z);
const rows = [];  // {x, y}
for (let x = 0; x < 2; x++) for (let y = 0; y < b; y++) rows.push({x, y});
// all subsets of z in [0,c) by size
const subsets = {1: [], 2: [], 3: []};
for (let s = 1; s <= 3; s++) {
  const rec = (start, cur) => {
    if (cur.length === s) { subsets[s].push(cur.slice()); return; }
    for (let z = start; z < c; z++) { cur.push(z); rec(z + 1, cur); cur.pop(); }
  };
  rec(0, []);
}
const pairSums = (sub) => {
  const out = [];
  for (let i = 0; i < sub.length; i++) for (let j = i + 1; j < sub.length; j++) out.push(sub[i] + sub[j]);
  return out;
};
// full safety check of a complete assignment (rows -> z subset)
function safeFull(assign) {
  const pts = [];
  rows.forEach((r, i) => { for (const z of assign[i]) pts.push(pid(r.x, r.y, z)); });
  const inS = new Uint8Array(N);
  for (const p of pts) inS[p] = 1;
  for (const q of quads) { let n = 0; for (const p of q) n += inS[p]; if (n >= 4) return null; }
  return pts;
}
function sumsOk(assign) {
  const used = new Set();
  for (const sub of assign) for (const s of pairSums(sub)) {
    if (used.has(s)) return false;
    used.add(s);
  }
  return true;
}
// phase 1: random sampling
let rng = 12345;
const rnd = () => { rng = (rng * 1103515245 + 12345) & 0x7fffffff; return rng / 0x80000000; };
function randomAssign(sizes) {
  const used = new Set();
  const assign = [];
  for (const s of sizes) {
    let ok = false;
    for (let t = 0; t < 60 && !ok; t++) {
      const sub = subsets[s][Math.floor(rnd() * subsets[s].length)];
      const ps = pairSums(sub);
      if (ps.every(v => !used.has(v))) { for (const v of ps) used.add(v); assign.push(sub); ok = true; }
    }
    if (!ok) return null;
  }
  return assign;
}
const t0 = Date.now();
const TIME_CAP = parseInt(process.env.TIME_CAP || '600', 10);
const found = [];
let samples = 0;
const sizePatterns = [];
// type A
sizePatterns.push({ sizes: Array(10).fill(2), tag: 'A' });
// type B: one 3, one 1, rest 2
for (let i3 = 0; i3 < 10; i3++) for (let i1 = 0; i1 < 10; i1++) {
  if (i1 === i3) continue;
  const sizes = Array(10).fill(2); sizes[i3] = 3; sizes[i1] = 1;
  sizePatterns.push({ sizes, tag: 'B' + i3 + '_' + i1 });
}
outer:
for (const pat of sizePatterns) {
  for (let it = 0; it < 200000; it++) {
    if (Date.now() - t0 > TIME_CAP * 1000) break outer;
    const assign = randomAssign(pat.sizes);
    if (!assign) continue;
    samples++;
    if (!sumsOk(assign)) continue;
    const pts = safeFull(assign);
    if (pts) { found.push({ tag: pat.tag, pts }); console.log(JSON.stringify({ found: pat.tag, size: pts.length, witness: pts.sort((x,y)=>x-y) })); }
  }
}
// phase 2: exhaustive DFS per pattern (only run if phase 1 found nothing and time remains)
let dfsNodes = 0, dfsCap = parseInt(process.env.DFS_CAP || '2000000000', 10);
function dfs(pat) {
  const sizes = pat.sizes;
  const used = new Set();
  const quadCount = new Uint8Array(quads.length);
  const qidx = new Map();
  quads.forEach((q, i) => { for (const p of q) { if (!qidx.has(p)) qidx.set(p, []); qidx.get(p).push(i); } });
  const assign = [];
  function placeRow(i) {
    if (Date.now() - t0 > TIME_CAP * 1000 || dfsNodes > dfsCap) return false;
    if (i === 10) return true;
    for (const sub of subsets[sizes[i]]) {
      dfsNodes++;
      const ps = pairSums(sub);
      if (ps.some(v => used.has(v))) continue;
      // place points incrementally
      const r = rows[i];
      const placedPts = [];
      let bad = false;
      for (const z of sub) {
        const p = pid(r.x, r.y, z);
        for (const qi of qidx.get(p)) {
          if (quadCount[qi] === 3) { bad = true; break; }
        }
        if (bad) break;
        for (const qi of qidx.get(p)) quadCount[qi]++;
        placedPts.push(p);
      }
      if (!bad) {
        for (const v of ps) used.add(v);
        assign.push(sub);
        if (placeRow(i + 1)) return true;
        assign.pop();
        for (const v of ps) used.delete(v);
      }
      for (const p of placedPts) for (const qi of qidx.get(p)) quadCount[qi]--;
    }
    return false;
  }
  if (placeRow(0)) { const pts = safeFull(assign); if (pts) return pts; }
  return null;
}
let dfsResult = null, dfsPattern = null;
if (found.length === 0) {
  for (const pat of sizePatterns) {
    if (Date.now() - t0 > TIME_CAP * 1000 || dfsNodes > dfsCap) break;
    const r = dfs(pat);
    if (r) { dfsResult = r; dfsPattern = pat.tag; break; }
  }
}
console.log(JSON.stringify({
  box: cat.box, phase1_samples: samples, found_random: found.length,
  dfs_nodes: dfsNodes, dfs_result: dfsResult ? dfsResult.length : null, dfs_pattern: dfsPattern,
  time_capped: (Date.now() - t0) > TIME_CAP * 1000, wall_ms: Date.now() - t0
}));
