#!/usr/bin/env node
// Full-board enumeration of ALL caps of AG(2,q) (q with q*q <= 31 so masks fit
// in JS Number; used for q=5, 25 points), with exact Grundy DP.
// Verifies the cone+frame double counting on the whole board for q=5.
// Usage: node full_dp_ag2q5.js <q> <out.json>
"use strict";
const fs = require("fs");

function gfNew(q) {
  if (q === 5 || q === 7)
    return { add: (a, b) => (a + b) % q, mul: (a, b) => (a * b) % q, neg: (a) => (q - a) % q };
  throw new Error("unsupported q " + q);
}

function main() {
  const q = parseInt(process.argv[2], 10);
  const outpath = process.argv[3];
  const { add, mul, neg } = gfNew(q);
  const n = q * q;
  const pts = [];
  for (let x = 0; x < q; x++) for (let y = 0; y < q; y++) pts.push([x, y]);
  // pairline as Number bitmask (n <= 31)
  const pl = Array.from({ length: n }, () => new Array(n).fill(0));
  for (let i = 0; i < n; i++) {
    const [x1, y1] = pts[i];
    for (let j = i + 1; j < n; j++) {
      const [x2, y2] = pts[j];
      const dx = add(x2, neg(x1)), dy = add(y2, neg(y1));
      let m = 0;
      for (let t = 0; t < q; t++) {
        const X = add(mul(t, dx), x1), Y = add(mul(t, dy), y1);
        m |= 1 << (X * q + Y);
      }
      m &= ~((1 << i) | (1 << j));
      pl[i][j] = pl[j][i] = m;
    }
  }
  const FULL = (1 << n) - 1;

  // enumerate ALL caps (canonical DFS from empty)
  const masks = [];
  function dfs(mask, last, pts_l) {
    masks.push(mask);
    let cand = FULL & ~mask;
    for (let a = 0; a < pts_l.length; a++)
      for (let b = a + 1; b < pts_l.length; b++)
        cand &= ~pl[pts_l[a]][pts_l[b]];
    for (let p = last + 1; p < n; p++)
      if ((cand >> p) & 1) dfs(mask | (1 << p), p, pts_l.concat(p));
  }
  dfs(0, -1, []);

  // sort by popcount descending
  const pc = (m) => { let c = 0; while (m) { m &= m - 1; c++; } return c; };
  const idx = masks.map((m, i) => i);
  idx.sort((a, b) => pc(masks[b]) - pc(masks[a]));
  const G = new Map(), MM = new Map(), MAXI = new Map();
  for (const i of idx) {
    const mask = masks[i];
    const pts_l = [];
    for (let p = 0; p < n; p++) if ((mask >> p) & 1) pts_l.push(p);
    let cand = FULL & ~mask;
    for (let a = 0; a < pts_l.length; a++)
      for (let b = a + 1; b < pts_l.length; b++)
        cand &= ~pl[pts_l[a]][pts_l[b]];
    if (cand === 0) {
      G.set(mask, 0); MM.set(mask, 1 << pts_l.length); MAXI.set(mask, true);
    } else {
      const gs = new Set();
      let mm = 0;
      let c = cand;
      while (c) {
        const lb = c & -c;
        c ^= lb;
        const ch = mask | lb;
        gs.add(G.get(ch));
        mm |= MM.get(ch);
      }
      let g = 0;
      while (gs.has(g)) g++;
      G.set(mask, g); MM.set(mask, mm); MAXI.set(mask, false);
    }
  }

  const byKg = new Map(), maxCount = new Map();
  let maxg = 0, viol = 0;
  for (const mask of masks) {
    const k = pc(mask), g = G.get(mask);
    if (!byKg.has(k)) byKg.set(k, new Map());
    byKg.get(k).set(g, (byKg.get(k).get(g) || 0) + 1);
    if (MAXI.get(mask)) maxCount.set(k, (maxCount.get(k) || 0) + 1);
    if (g > maxg) maxg = g;
    const mm = MM.get(mask);
    if (mm && (mm & (mm - 1)) === 0) {
      const t = Math.log2(mm);
      if (g !== ((t - k) % 2 + 2) % 2) viol++;
    }
  }
  const out = {
    impl: "full-js",
    q,
    total_caps: masks.length,
    max_g: maxg,
    positions_by_k_g: Object.fromEntries([...byKg].sort((a, b) => a[0] - b[0]).map(([k, m]) => [String(k), Object.fromEntries([...m].sort())])),
    full_maximal_counts: Object.fromEntries([...maxCount].sort((a, b) => a[0] - b[0]).map(([k, v]) => [String(k), v])),
    uniform_parity_violations: viol,
  };
  fs.writeFileSync(outpath, JSON.stringify(out));
  console.log(`q=${q} caps=${masks.length} maxg=${maxg} viol=${viol}`);
}

main();
