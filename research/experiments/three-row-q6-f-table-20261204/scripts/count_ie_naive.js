// count_ie_naive.js — independent IE for 3 x m, q=6, row-full counts.
// Same formula as count_ie_3xm_q6.js but NO candidate pools: at every node it
// tries ALL later circles and keeps those satisfying the per-row union bound.
// Obviously complete; used to cross-check the pool-based DFS at moderate m.
// Usage: node count_ie_naive.js <census_w3.json> <m1,m2,...>
'use strict';
const fs = require('fs');
const census = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const ms = process.argv[3].split(',').map(Number);
const ALL_TYPES = census.A.types;
function binom(n, k) {
  if (k < 0 || k > n || n < 0) return 0n;
  let r = 1n;
  for (let i = 0n; i < BigInt(k); i++) r = (r * BigInt(n - Number(i))) / (i + 1n);
  return r;
}
function compute(m) {
  const types = ALL_TYPES.filter(t => Math.max(...t) <= m - 1);
  const circles = [];
  for (let ti = 0; ti < types.length; ti++) {
    const t = types[ti], C = Math.max(...t);
    for (let s = C; s <= 2 * (m - 1) - C; s += 2)
      circles.push([0, 1, 2].map(r => [(s - t[r]) / 2, (s + t[r]) / 2]));
  }
  circles.sort((a, b) => (a[0][0] + a[0][1]) - (b[0][0] + b[0][1]));
  const N = circles.length;
  const prod = Array.from({ length: 6 }, () => Array.from({ length: 6 }, () => new Array(6).fill(0n)));
  for (let a = 0; a <= 5; a++) for (let b = 0; b <= 5; b++) for (let c = 0; c <= 5; c++)
    prod[a][b][c] = binom(m - a, 5 - a) * binom(m - b, 5 - b) * binom(m - c, 5 - c);
  const U = [new Set(), new Set(), new Set()];
  const levelCount = [];
  let F = 0n;
  function dfs(last, depth, sign) {
    F += sign > 0 ? prod[U[0].size][U[1].size][U[2].size] : -prod[U[0].size][U[1].size][U[2].size];
    levelCount[depth] = (levelCount[depth] || 0) + 1;
    for (let ci = last + 1; ci < N; ci++) {
      const cc = circles[ci];
      const add = [[], [], []];
      let ok = true;
      for (let r = 0; r < 3 && ok; r++) {
        for (const x of cc[r]) if (!U[r].has(x)) add[r].push(x);
        if (U[r].size + add[r].length > 5) ok = false;
      }
      if (!ok) continue;
      for (let r = 0; r < 3; r++) for (const x of add[r]) U[r].add(x);
      dfs(ci, depth + 1, -sign);
      for (let r = 0; r < 3; r++) for (const x of add[r]) U[r].delete(x);
    }
  }
  dfs(-1, 0, 1);
  return { m, N, F: F.toString(), levels: levelCount };
}
const out = [];
for (const m of ms) {
  const t0 = Date.now();
  const r = compute(m);
  r.ms = Date.now() - t0;
  out.push(r);
}
console.log(JSON.stringify(out));
