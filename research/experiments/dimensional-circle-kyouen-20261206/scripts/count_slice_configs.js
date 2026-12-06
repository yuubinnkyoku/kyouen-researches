// count_slice_configs.js — enumerate P-safe slice configurations of B(2,5,7)
// slice = 5(y) x 7(z) grid; rows = fixed y; each row gets a z-subset of given size.
// Constraints: pair-sums (z_i+z_j over the row subset) globally distinct (11-bit mask),
// no planar forbidden quad (P-type) inside the slice.
// Usage: node count_slice_configs.js <catalog.json> <sizePattern e.g. 22222 or 31222>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const pattern = process.argv[3].split('').map(Number);
const [a, b, c] = cat.box;
const N = cat.n_points;
const loc = (p) => { const x = p % a, y = ((p - x) / a) % b, z = Math.floor(p / (a * b)); return y + b * z; };
// P-quads within slice 0 (x=0) — slice 1 is isomorphic
const P0 = [];
for (const q of cat.quads) {
  const xs = q.map(p => p % a);
  if (xs.every(v => v === 0)) P0.push(q.map(loc).sort((x, y) => x - y));
}
const NP = 35;
const byPoint = Array.from({ length: NP }, () => []);
P0.forEach((q, i) => q.forEach(p => byPoint[p].push(i)));
// z-subsets by size
const subsets = { 1: [], 2: [], 3: [] };
for (const s of [1, 2, 3]) {
  const rec = (start, cur) => {
    if (cur.length === s) { subsets[s].push(cur.slice()); return; }
    for (let z = start; z < c; z++) { cur.push(z); rec(z + 1, cur); cur.pop(); }
  };
  rec(0, []);
}
const pairSums = (sub) => { const o = []; for (let i = 0; i < sub.length; i++) for (let j = i + 1; j < sub.length; j++) o.push(sub[i] + sub[j]); return o; };
let count = 0, nodes = 0;
const quadCount = new Uint8Array(P0.length);
const samples = [];
function dfs(y, sumMask, pts) {
  nodes++;
  if (y === b) { count++; if (samples.length < 3) samples.push({ sums: sumMask, pts: pts.slice() }); return; }
  for (const sub of subsets[pattern[y]]) {
    const ps = pairSums(sub);
    let m = sumMask, ok = true;
    for (const s of ps) { if (m & (1 << s)) { ok = false; break; } m |= (1 << s); }
    if (!ok) continue;
    // place points, check P-safety incrementally
    const locals = sub.map(z => y + b * z);
    let bad = false; const touched = [];
    for (const p of locals) {
      for (const qi of byPoint[p]) {
        quadCount[qi]++;
        touched.push(qi);
        if (quadCount[qi] === 4) bad = true;
      }
    }
    if (!bad) { for (const p of locals) pts.push(p); dfs(y + 1, m, pts); for (const p of locals) pts.pop(); }
    for (const qi of touched) quadCount[qi]--;
  }
}
const t0 = Date.now();
dfs(0, 0, []);
console.log(JSON.stringify({ pattern: process.argv[3], p_quads_slice: P0.length, configs: count, nodes, wall_ms: Date.now() - t0, samples }));
