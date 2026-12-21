// count_ie_3xm_q6.js — exact count of row-full (5 stones/row) maximal safe configs
// on 3 x m, q = 6, via inclusion-exclusion over catalog circle subsets with
// bounded per-row unions (cluster expansion).
//
// Row-full safe <=> the 5-stone-per-row complement S contains no full catalog circle
// (all catalog circles have exactly 6 grid points, 2 per row; rows hold 5 < 6 stones).
// IE:  F = sum_{T subset of catalog} (-1)^|T| prod_r C(m - u_r(T), 5 - u_r(T)),
//      U_r(T) = union of row-r cells of circles in T; term vanishes unless u_r <= 5.
// DFS over subsets T in increasing circle-index order. Candidate pool at a node:
//   budget_r = 5 - u_r; pick a row r* of minimum budget.
//   min budget >= 2 (depth <= 1): all later circles.
//   min budget == 1: every valid next circle has >= 1 row-r* cell inside U_r*,
//                    so pool = union of circlesThrough[r*][x], x in U_r*  (complete).
//   min budget == 0: every valid next circle has both row-r* cells inside U_r*,
//                    so pool = { l : row-r* pair of l inside U_r* }          (complete).
//   Filter: per row, new cells = 2 - |l_r ∩ U_r| must be <= budget_r, and idx > last.
//   U membership by linear scan (|U_r| <= 5); pool dedup by per-node stamp counter.
//
// Catalog: w=3 chord types from the census (3 iteration orders agree; complete for
// max chord <= B). Circle (s, tau): row-r cells ((s -+ c_r)/2). Catalog verified
// set-equal to from-scratch geometric enumeration for m <= 16.
//
// Usage: node count_ie_3xm_q6.js <census_w3.json> <m1,m2,...>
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
      circles.push({ s, ti, cells: [0, 1, 2].map(r => [(s - t[r]) / 2, (s + t[r]) / 2]) });
  }
  circles.sort((a, b) => a.s - b.s || a.ti - b.ti);
  const N = circles.length;
  const through = [0, 1, 2].map(() => Array.from({ length: m }, () => []));
  for (let ci = 0; ci < N; ci++)
    for (let r = 0; r < 3; r++)
      for (const x of circles[ci].cells[r]) through[r][x].push(ci);
  const cellsOf = circles.map(c => c.cells);
  const prod = Array.from({ length: 6 }, () => Array.from({ length: 6 }, () => new Array(6).fill(0n)));
  for (let a = 0; a <= 5; a++) for (let b = 0; b <= 5; b++) for (let c = 0; c <= 5; c++)
    prod[a][b][c] = binom(m - a, 5 - a) * binom(m - b, 5 - b) * binom(m - c, 5 - c);
  const levelCount = [];
  const stampC = new Int32Array(N);
  let nodeStamp = 0;
  let F = 0n;
  const U = [0, 1, 2].map(() => new Int32Array(5));
  const uSize = [0, 0, 0];
  const inU = (r, x) => { const n = uSize[r]; for (let i = 0; i < n; i++) if (U[r][i] === x) return true; return false; };

  function dfs(last, depth, sign) {
    const p = prod[uSize[0]][uSize[1]][uSize[2]];
    F += sign > 0 ? p : -p;
    levelCount[depth] = (levelCount[depth] || 0) + 1;
    let rStar = 0, minB = 6;
    for (let r = 0; r < 3; r++) { const b = 5 - uSize[r]; if (b < minB) { minB = b; rStar = r; } }
    nodeStamp++;
    const sc = nodeStamp;
    const pool = [];
    const pushC = (ci) => { if (ci > last && stampC[ci] !== sc) { stampC[ci] = sc; pool.push(ci); } };
    if (minB >= 2) {
      for (let ci = last + 1; ci < N; ci++) pool.push(ci);
    } else if (minB === 1) {
      const ur = U[rStar], n = uSize[rStar];
      for (let i = 0; i < n; i++) for (const ci of through[rStar][ur[i]]) pushC(ci);
    } else {
      const ur = U[rStar], n = uSize[rStar];
      for (let i = 0; i < n; i++) {
        const p0 = ur[i];
        for (const ci of through[rStar][p0]) {
          if (ci <= last || stampC[ci] === sc) continue;
          const cc = cellsOf[ci][rStar];
          const other = cc[0] === p0 ? cc[1] : cc[0];
          if (inU(rStar, other)) { stampC[ci] = sc; pool.push(ci); }
        }
      }
    }
    for (const ci of pool) {
      const cc = cellsOf[ci];
      let ok = true;
      const add = [[], [], []];
      for (let r = 0; r < 3 && ok; r++) {
        const budget = 5 - uSize[r];
        let inUc = 0;
        for (const x of cc[r]) { if (inU(r, x)) inUc++; else add[r].push(x); }
        if (2 - inUc > budget) ok = false;
      }
      if (!ok) continue;
      for (let r = 0; r < 3; r++) for (const x of add[r]) U[r][uSize[r]++] = x;
      dfs(ci, depth + 1, -sign);
      for (let r = 0; r < 3; r++) for (const x of add[r]) uSize[r]--;
    }
  }
  dfs(-1, 0, 1);
  return { m, N, types: types.length, F: F.toString(), levels: levelCount };
}

const out = [];
for (const m of ms) {
  const t0 = Date.now();
  const r = compute(m);
  r.ms = Date.now() - t0;
  out.push(r);
}
console.log(JSON.stringify(out));
