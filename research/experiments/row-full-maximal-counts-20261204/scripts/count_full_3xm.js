// count_full_3xm.js — count row-full (capacity, 3(q-1)-stone) maximal safe configurations
// on the 3 x m board, q-point rule (q in {4,5,6}).
//
// Facts used (catalog independently re-derived in catalog_exact.py; K1654's published
// circle counts agree exactly for q=4 m=2..16, q=5 m<=11, q=6 m<=9):
//  - lines with >= q points are horizontal rows only (non-horizontal meet 3 rows in <= 3 pts; q>=4)
//  - a safe config has <= q-1 stones per row; a 3(q-1)-stone safe config has exactly q-1 per row,
//    i.e. E_r = row-r empties with |E_r| = m-(q-1); it is automatically maximal.
//  - safe <=> every catalog circle C (n_C grid points) keeps <= q-1 stones on it,
//    i.e. |C ∩ E| >= t_C := n_C - (q-1) empties among its grid points.
//    (v1 of this script wrongly required only >=1 empty per circle; correct only when all
//     catalog circles have exactly q points — e.g. q=6 on 3xm or q=8 on 4xm. The published
//     controls caught this: q=5 m=5,6,7 initially gave 35/2165/35143 vs the correct 0/127/8288.)
//
// Method (exact): per-row count vectors. u_r(E) = (|E ∩ C_r|)_C for row-r subset E of size k.
//   F = sum over triples of row subsets with u_0+u_1+u_2 >= t componentwise.
//   Grouped: F = sum_{u0,u1} cnt0[u0]*cnt1[u1] * N2(need), need = t-u0-u1 (infeasible if
//   need > row-2 cell count of some circle), N2(need) = sum_{u2 >= need} cnt2[u2], memoized.
//
// Brute system: direct triple enumeration with per-circle empty-count checks (no grouping).
//
// Usage: node count_full_3xm.js <catalogs.json> <q> <m1,m2,...> [brute]
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const q = parseInt(process.argv[3]);
const ms = process.argv[4].split(',').map(Number);
const doBrute = process.argv[5] === 'brute';

function subsetsOfSize(m, k) {
  const res = [];
  const rec = (start, left, cur) => {
    if (left === 0) { res.push(cur.slice()); return; }
    for (let x = start; x <= m - left; x++) { cur.push(x); rec(x + 1, left - 1, cur); cur.pop(); }
  };
  rec(0, k, []);
  return res;
}

function rowVectors(circles, m, k, row) {
  const subs = subsetsOfSize(m, k);
  const d = new Map();
  for (const E of subs) {
    const inE = new Array(m).fill(false);
    for (const x of E) inE[x] = true;
    const vec = new Array(circles.length);
    for (let ci = 0; ci < circles.length; ci++) {
      let c = 0;
      for (const x of circles[ci][row]) if (inE[x]) c++;
      vec[ci] = c;
    }
    const key = vec.join(',');
    const e = d.get(key);
    if (e) e.count++;
    else d.set(key, { vec, count: 1 });
  }
  return d;
}

function count(circles, m, k) {
  const nC = circles.length;
  const t = circles.map(C => C.flat().length - (q - 1));
  if (nC === 0) {
    let c = 1n;
    for (let i = 0; i < k; i++) c = c * BigInt(m - i) / BigInt(i + 1);
    return c * c * c;
  }
  const R = [0, 1, 2].map(r => rowVectors(circles, m, k, r));
  const u2list = [...R[2].values()];
  const memo = new Map();
  const N2 = (need) => {
    const key = need.join(',');
    if (memo.has(key)) return memo.get(key);
    let s = 0n;
    for (const { vec, count } of u2list) {
      let ok = true;
      for (let ci = 0; ci < nC; ci++) if (vec[ci] < need[ci]) { ok = false; break; }
      if (ok) s += BigInt(count);
    }
    memo.set(key, s);
    return s;
  };
  let F = 0n;
  const e0 = [...R[0].values()], e1 = [...R[1].values()];
  for (const { vec: v0, count: c0 } of e0) {
    for (const { vec: v1, count: c1 } of e1) {
      const need = new Array(nC);
      let feas = true;
      for (let ci = 0; ci < nC; ci++) {
        const nd = t[ci] - v0[ci] - v1[ci];
        if (nd > circles[ci][2].length) { feas = false; break; }
        need[ci] = nd > 0 ? nd : 0;
      }
      if (!feas) continue;
      const n2 = N2(need);
      if (n2 !== 0n) F += BigInt(c0) * BigInt(c1) * n2;
    }
  }
  return F;
}

function brute(circles, m, k) {
  const t = circles.map(C => C.flat().length - (q - 1));
  const subs = subsetsOfSize(m, k);
  let cnt = 0n;
  for (const E0 of subs) for (const E1 of subs) for (const E2 of subs) {
    let ok = true;
    for (let ci = 0; ci < circles.length && ok; ci++) {
      let c = 0;
      for (const x of circles[ci][0]) if (E0.includes(x)) c++;
      for (const x of circles[ci][1]) if (E1.includes(x)) c++;
      for (const x of circles[ci][2]) if (E2.includes(x)) c++;
      if (c < t[ci]) ok = false;
    }
    if (ok) cnt++;
  }
  return cnt;
}

const key = q === 4 ? 'three_row_q4' : q === 5 ? 'three_row_q5' : 'three_row_q6';
const catObj = CAT[key];
const out = {};
for (const m of ms) {
  const circles = catObj[String(m)].circles;
  const k = m - (q - 1);
  const r = { catalog: circles.length, k };
  if (k < 0) { out[m] = r; continue; }
  r.count = count(circles, m, k).toString();
  if (doBrute) r.brute = brute(circles, m, k).toString();
  out[m] = r;
}
console.log(JSON.stringify(out));
