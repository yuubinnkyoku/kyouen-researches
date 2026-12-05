// count_full_3xm_v2.js â fast, memory-compact variant of count_full_3xm.js
// (K1658 system: per-row count-vector method) for the 3 x m board, q-point rule.
//
// Mathematics identical to count_full_3xm.js (see that file for the formulation
// and the v1 bug history): a row-full safe config corresponds to empty sets
// E_r, |E_r| = m-(q-1), one per row; it is safe iff every catalog circle C
// keeps >= t_C = n_C-(q-1) empties among its grid points; equivalently the
// per-circle empty-count vectors satisfy u_0+u_1+u_2 >= t componentwise.
// Grouped by per-row vector classes: F = sum over class pairs
// (v0,v1) of cnt0[v0]*cnt1[v1]*N2(t-v0-v1), where N2(need) counts row-2
// classes with v2 >= need componentwise.
//
// Changes vs count_full_3xm.js (which OOM'd and was too slow here beyond
// m~14; both problems come from the N2 memo keyed by the full need vector):
//  - no memo at all. Instead, per class pair, precompute the list of
//    "critical" circles (those with need >= 1; typically 1-20 of nC) in one
//    O(nC) pass, then evaluate N2 by checking only the critical circles for
//    each row-2 class. need = 0 is vacuous, so this is exact.
//  - row vectors stored as Uint8Array for cache-friendly scans.
//  - per-m progress lines on stderr (v1 printed only at the end, which lost
//    all partial results when the host OOMed).
//
// Calibration: q=4 m=5..15 must reproduce K1658's published values
//   0, 0, 64, 976, 7672, 40464, 176142, 616932, 1893812, 5008216, 12101634.
//
// Usage: node count_full_3xm_v2.js <catalogs.json> <q> <m1,m2,...>
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const q = parseInt(process.argv[3]);
const ms = process.argv[4].split(',').map(Number);

function subsetsOfSize(m, k) {
  const res = [];
  const rec = (start, left, cur) => {
    if (left === 0) { res.push(cur.slice()); return; }
    for (let x = start; x <= m - left; x++) { cur.push(x); rec(x + 1, left - 1, cur); cur.pop(); }
  };
  rec(0, k, []);
  return res;
}

function rowClasses(circles, m, k, row) {
  const subs = subsetsOfSize(m, k);
  const d = new Map();
  for (const E of subs) {
    const inE = new Array(m).fill(false);
    for (const x of E) inE[x] = true;
    const vec = new Uint8Array(circles.length);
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
  return [...d.values()];
}

function count(circles, m, k) {
  const nC = circles.length;
  const t = circles.map(C => C.flat().length - (q - 1));
  const row2len = circles.map(C => C[2].length);
  if (nC === 0) {
    let c = 1n;
    for (let i = 0; i < k; i++) c = c * BigInt(m - i) / BigInt(i + 1);
    return { F: c * c * c, classes: [0, 0, 0], pairs: 0 };
  }
  const C0 = rowClasses(circles, m, k, 0);
  const C1 = rowClasses(circles, m, k, 1);
  const C2 = rowClasses(circles, m, k, 2);
  const critIdx = new Int32Array(nC);
  const critNeed = new Uint8Array(nC);
  let F = 0n;
  let pairs = 0;
  for (let i0 = 0; i0 < C0.length; i0++) {
    const v0 = C0[i0].vec, c0 = C0[i0].count;
    for (let i1 = 0; i1 < C1.length; i1++) {
      const v1 = C1[i1].vec;
      // one pass over circles: feasibility + critical list
      let nCrit = 0;
      let feas = true;
      for (let ci = 0; ci < nC; ci++) {
        const nd = t[ci] - v0[ci] - v1[ci];
        if (nd > row2len[ci]) { feas = false; break; }
        if (nd > 0) { critIdx[nCrit] = ci; critNeed[nCrit] = nd; nCrit++; }
      }
      if (!feas) continue;
      pairs++;
      // N2: count row-2 classes satisfying all critical constraints
      let n2 = 0;
      for (let i2 = 0; i2 < C2.length; i2++) {
        const v2 = C2[i2].vec;
        let ok = true;
        for (let j = 0; j < nCrit; j++) {
          if (v2[critIdx[j]] < critNeed[j]) { ok = false; break; }
        }
        if (ok) n2 += C2[i2].count;
      }
      if (n2 > 0) F += BigInt(c0) * BigInt(C1[i1].count) * BigInt(n2);
    }
  }
  return { F, classes: [C0.length, C1.length, C2.length], pairs };
}

const key = q === 4 ? 'three_row_q4' : q === 5 ? 'three_row_q5' : 'three_row_q6';
const catObj = CAT[key];
const out = {};
for (const m of ms) {
  const t0 = Date.now();
  const circles = catObj[String(m)].circles;
  const k = m - (q - 1);
  const r = { catalog: circles.length, k };
  if (k < 0) { out[m] = r; continue; }
  const res = count(circles, m, k);
  r.count = res.F.toString();
  r.classes = res.classes;
  r.pairs = res.pairs;
  r.ms = Date.now() - t0;
  out[m] = r;
  console.error(JSON.stringify(r));
}
console.log(JSON.stringify(out));
