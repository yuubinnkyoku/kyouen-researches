// decide_2bm.js - COMPLETE decision procedure for K_circ(2,b,m) >= T on B(2,b,m),
// for b=5 columns (works for general b with x in {0,1}).
//
// Depends on two PUBLISHED universal theorems of this lane:
//   [K1755 budget theorem] for any circle-4 safe set S in B(2,b,m):
//     (i)  every row (fixed (x,y), varying z) has |S cap row| <= 3
//          (4 points on a z-line are collinear);
//     (ii) the row pair-sum sets Sum2 (all z_i+z_j inside one row subset)
//          are pairwise disjoint across the 2b rows and contained in [1, 2m-3].
//   [split classification theorem] every forbidden 4-set of B(2,b,m) is
//     (P) inside one x-slice (a planar forbidden quad of the b x m grid), or
//     (C) a 2+2 split with slice-0 pair and slice-1 pair.
//     (3+1 splits do not exist; machine-verified both directions, classify_check.py.)
//
// Hence a safe set with |S| = T has row sizes s_r in {0..3}, sum T,
// sum C(s_r,2) <= 2m-3 (budget), and:
//   - each slice's point set is P-safe in the b x m planar grid,
//   - no C-quad has both its slice-0 pair inside S cap slice0 and its slice-1
//     pair inside S cap slice1.
// This script enumerates ALL row-size arrangements (admissible by the budget),
// ALL P-safe slice configurations for each slice pattern with the row pair-sum
// disjointness inside the slice, and combines the two slices with global sum
// disjointness + C-conflict checks.  It therefore decides "exists safe |S|=T?"
// EXHAUSTIVELY (conditional on the two theorems above, both proved+verified).
//
// x-swap soundness: the box symmetry x -> 1-x maps solutions to solutions and
// swaps the roles of the slices; we only process arrangements A with
// A <= xswap(A) lexicographically, which covers every orbit.
//
// Usage: node decide_2bm.js <catalog.json> <T> [maxRecord]
// Output: JSON report on stdout.
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const T = parseInt(process.argv[3], 10);
const maxRecord = parseInt(process.argv[4] || '200', 10);
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('x must be 2-valued');
const N = cat.n_points;
const U = 2 * m - 3;              // budget universe [1, U]
const R = 2 * b;                 // number of rows
// ---- unpack / local indexing -----------------------------------------------
// global id = x + 2*(y + b*z);  slice-local id (for slice s) = y + b*z
const unpack = (p) => [p % 2, ((p >> 1) % b), Math.floor(p / (2 * b))];
const locOf = (p) => ((p >> 1) % b) + b * Math.floor(p / (2 * b));
// ---- split catalog into P0, P1, C -----------------------------------------
const P = [[], []];   // P[s] : list of local 4-arrays
const Cq = [];        // {p0:[u,v], p1:[u,v]} local pairs
let bad = 0;
for (const q of cat.quads) {
  const xs = q.map(p => p % 2);
  const n0 = xs.filter(v => v === 0).length;
  if (n0 === 4) P[0].push(q.map(locOf).sort((x, y) => x - y));
  else if (n0 === 0) P[1].push(q.map(locOf).sort((x, y) => x - y));
  else if (n0 === 2) {
    const l0 = q.filter(p => p % 2 === 0).map(locOf).sort((x, y) => x - y);
    const l1 = q.filter(p => p % 2 === 1).map(locOf).sort((x, y) => x - y);
    Cq.push({ p0: l0, p1: l1 });
  } else { bad++; }
}
if (bad > 0) throw new Error('catalog has non-P non-C splits: ' + bad);
// x-swap symmetry check: P[0] and P[1] must coincide as local sets
const key4 = (q) => q.join(',');
const set0 = new Set(P[0].map(key4)), set1 = new Set(P[1].map(key4));
let pMismatch = 0;
for (const k of set0) if (!set1.has(k)) pMismatch++;
for (const k of set1) if (!set0.has(k)) pMismatch++;
// ---- C adjacency: slice-0 pair key -> list of slice-1 pair keys -------------
const pk = (u, v) => u + ',' + v;
const cAdj = new Map();
for (const q of Cq) {
  const k = pk(q.p0[0], q.p0[1]);
  if (!cAdj.has(k)) cAdj.set(k, []);
  cAdj.get(k).push(pk(q.p1[0], q.p1[1]));
}
// ---- z-subsets per size ----------------------------------------------------
const subsets = { 0: [[]], 1: [], 2: [], 3: [] };
for (let s = 1; s <= 3; s++) {
  const rec = (start, cur) => {
    if (cur.length === s) { subsets[s].push(cur.slice()); return; }
    for (let z = start; z < m; z++) { cur.push(z); rec(z + 1, cur); cur.pop(); }
  };
  rec(0, []);
}
const pairSumsOf = (sub) => {
  const o = [];
  for (let i = 0; i < sub.length; i++) for (let j = i + 1; j < sub.length; j++) o.push(sub[i] + sub[j]);
  return o;
};
// ---- slice config enumeration (cached) --------------------------------------
// pattern: array of b sizes (rows y=0..b-1 of one slice)
// returns list of {sumMask, pts (local ids, sorted)}
const configCache = new Map();
function sliceConfigs(pattern) {
  const ckey = pattern.join('');
  if (configCache.has(ckey)) return configCache.get(ckey);
  // P-quads of slice 0 (local indexing) — P[1] equals P[0] as verified; use P[0]
  const Pq = P[0];
  const NP = b * m;
  const byPoint = Array.from({ length: NP }, () => []);
  Pq.forEach((q, i) => q.forEach(p => byPoint[p].push(i)));
  const out = [];
  const quadCount = new Uint8Array(Pq.length);
  const pts = [];
  function dfs(y, sumMask) {
    if (y === b) {
      out.push({ sumMask, pts: pts.slice().sort((x, y) => x - y) });
      return;
    }
    for (const sub of subsets[pattern[y]]) {
      const ps = pairSumsOf(sub);
      let mm = sumMask, ok = true;
      for (const s of ps) { if (mm & (1 << s)) { ok = false; break; } mm |= (1 << s); }
      if (!ok) continue;
      const locals = [];
      for (const z of sub) locals.push(y + b * z);
      let badQ = false; const touched = [];
      for (const p of locals) for (const qi of byPoint[p]) {
        quadCount[qi]++; touched.push(qi);
        if (quadCount[qi] === 4) badQ = true;
      }
      if (!badQ) { for (const p of locals) pts.push(p); dfs(y + 1, mm); for (const p of locals) pts.pop(); }
      for (const qi of touched) quadCount[qi]--;
    }
  }
  dfs(0, 0);
  configCache.set(ckey, out);
  return out;
}
// ---- admissible size arrangements over R rows -------------------------------
// sizes s_r in {0,1,2,3}; sum = T; sum C(s,2) <= U
function* arrangements() {
  const sizes = new Array(R).fill(0);
  // choose t3, t2, t1 counts first, then all placements
  for (let t3 = 0; t3 <= R; t3++) {
    for (let t2 = 0; t2 + t3 <= R; t2++) {
      for (let t1 = 0; t3 + t2 + t1 <= R; t1++) {
        const t0 = R - t3 - t2 - t1;
        if (3 * t3 + 2 * t2 + t1 !== T) continue;
        if (3 * t3 + t2 > U) continue;
        // place: iterate over all subsets of rows for 3s, then 2s, then 1s
        const idx = [];
        for (let i = 0; i < R; i++) idx.push(i);
        const combos = (n, k) => {
          const res = [];
          const rec = (start, cur) => {
            if (cur.length === k) { res.push(cur.slice()); return; }
            for (let i = start; i < n; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); }
          };
          rec(0, []);
          return res;
        };
        for (const rows3 of combos(R, t3)) {
          const r3 = new Set(rows3);
          const rest = idx.filter(i => !r3.has(i));
          for (const rows2 of combos(rest.length, t2)) {
            const r2 = new Set(rows2.map(i => rest[i]));
            const rest2 = rest.filter(i => !r2.has(i));
            for (const rows1 of combos(rest2.length, t1)) {
              const r1 = new Set(rows1.map(i => rest2[i]));
              const arr = new Array(R).fill(0);
              for (const i of r3) arr[i] = 3;
              for (const i of r2) arr[i] = 2;
              for (const i of r1) arr[i] = 1;
              yield arr;
            }
          }
        }
      }
    }
  }
}
// ---- full-catalog safety check of a candidate global point set --------------
function safeFull(gpts) {
  const inS = new Uint8Array(N);
  for (const p of gpts) inS[p] = 1;
  for (const q of cat.quads) {
    let n = 0;
    for (const p of q) n += inS[p];
    if (n >= 4) return false;
  }
  return true;
}
// ---- main search ------------------------------------------------------------
const t0 = Date.now();
let arrangementsTotal = 0, arrangementsProcessed = 0;
let patternPairs = 0, pairChecks = 0, solutions = [], solutionCount = 0;
const typeCount = new Map();
for (const arr of arrangements()) {
  arrangementsTotal++;
  // x-swap quotient: process only if arr <= xswap(arr)
  const sw = arr.slice(b).concat(arr.slice(0, b));
  let cmp = 0;
  for (let i = 0; i < R && cmp === 0; i++) cmp = arr[i] - sw[i];
  if (cmp < 0) continue;
  // type signature (sorted desc) for reporting
  const sig = arr.slice().sort((x, y) => y - x).join('');
  const p0 = arr.slice(0, b), p1 = arr.slice(b);
  const c0list = sliceConfigs(p0), c1list = sliceConfigs(p1);
  if (arrangementsProcessed % 25 === 0) console.error('prog arr=' + arrangementsProcessed + '/' + arrangementsTotal + ' c0=' + c0list.length + ' c1=' + c1list.length + ' sols=' + solutionCount + ' heap=' + (process.memoryUsage().heapUsed >> 20) + 'MB t=' + ((Date.now() - t0) / 1000 | 0) + 's');
  patternPairs++;
  arrangementsProcessed++;
  if (!typeCount.has(sig)) typeCount.set(sig, 0);
  for (let i = 0; i < c0list.length; i++) {
    const c0 = c0list[i];
    // build forbidden slice-1 pair set F from c0's pairs
    const F = new Set();
    const pts0 = c0.pts;
    for (let u = 0; u < pts0.length; u++) for (let v = u + 1; v < pts0.length; v++) {
      const lst = cAdj.get(pk(pts0[u], pts0[v]));
      if (lst) for (const s1 of lst) F.add(s1);
    }
    for (let j = 0; j < c1list.length; j++) {
      const c1 = c1list[j];
      if (c0.sumMask & c1.sumMask) continue;
      pairChecks++;
      const pts1 = c1.pts;
      let conflict = false;
      for (let u = 0; u < pts1.length && !conflict; u++) for (let v = u + 1; v < pts1.length && !conflict; v++) {
        if (F.has(pk(pts1[u], pts1[v]))) conflict = true;
      }
      if (!conflict) {
        // candidate solution
        const gpts = [];
        for (const u of pts0) gpts.push(2 * u);
        for (const u of pts1) gpts.push(2 * u + 1);
        gpts.sort((x, y) => x - y);
        const ok = safeFull(gpts);
        typeCount.set(sig, typeCount.get(sig) + 1);
        if (ok) {
          solutionCount++;
          if (solutions.length < maxRecord) solutions.push({ type: sig, witness: gpts });
        } else {
          throw new Error('INTERNAL ERROR: candidate failed full catalog check: ' + JSON.stringify(gpts));
        }
      }
    }
  }
}
const report = {
  box: cat.box, target: T, budget_universe: U,
  catalog_quads: cat.quads.length, p_quads: [P[0].length, P[1].length],
  p_slice_mismatch: pMismatch, c_quads: Cq.length,
  arrangements_total: arrangementsTotal, arrangements_processed: arrangementsProcessed,
  pattern_pairs: patternPairs, pair_checks: pairChecks,
  solutions_found: solutionCount,
  solutions_by_type: Object.fromEntries(typeCount),
  witnesses: solutions.filter(s => s.witness).slice(0, 5).map(s => s.witness),
  complete: true, wall_ms: Date.now() - t0,
  depends_on: ['K1755 budget theorem (row cap 3 + Sum2 disjoint in [1,2m-3])',
    'split classification theorem (P/C only, no 3+1)'],
};
console.log(JSON.stringify(report, null, 1));
