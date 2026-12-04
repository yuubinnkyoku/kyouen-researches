// run_m.js — 3 x m standard integer grid, q=4 (4 concyclic or 4 collinear forbidden).
// Complete enumeration of MAXIMAL SAFE configurations with a deficient row
// (size <= 8, some row has < 3 stones), by row-profile targeted search.
// Third independent system: October q34 Z/G-graph C++ and December K1654 column DFS
// are the two published systems; this one enumerates stone placements per profile
// with circle-lifted-determinant masks.
//
// Usage: node run_m.js <m> <outJson> [mode]
//   mode omitted/"opt": profile-targeted engine
//   mode "generic": brute per-config engine (cross-validation of the optimized engine)
const fs = require('fs');

const m = parseInt(process.argv[2], 10);
const OUT = process.argv[3];
const MODE = process.argv[4] || 'opt';
const N = 3 * m;
const FULL = (1 << m) - 1;
const MAXS = 8;

const X = p => p % m;
const Y = p => (p / m) | 0;

// ---------- exact 4x4 lifted determinant ----------
function det3m(r0, r1, r2) {
  return r0[0] * (r1[1] * r2[2] - r1[2] * r2[1]) - r0[1] * (r1[0] * r2[2] - r1[2] * r2[0]) + r0[2] * (r1[0] * r2[1] - r1[1] * r2[0]);
}
function det4(p0, p1, p2, p3) {
  const r = [
    [X(p0), Y(p0), X(p0) * X(p0) + Y(p0) * Y(p0)],
    [X(p1), Y(p1), X(p1) * X(p1) + Y(p1) * Y(p1)],
    [X(p2), Y(p2), X(p2) * X(p2) + Y(p2) * Y(p2)],
    [X(p3), Y(p3), X(p3) * X(p3) + Y(p3) * Y(p3)],
  ];
  return -det3m(r[1], r[2], r[3]) + det3m(r[0], r[2], r[3]) - det3m(r[0], r[1], r[3]) + det3m(r[0], r[1], r[2]);
}

// ---------- triple circle masks ----------
const idx3 = new Int32Array(N * N * N).fill(-1);
let numT = 0;
for (let a = 0; a < N; a++)
  for (let b = a + 1; b < N; b++)
    for (let c = b + 1; c < N; c++) idx3[(a * N + b) * N + c] = numT++;
const circMask = new Uint32Array(numT * 3);
{
  for (let a = 0; a < N; a++)
    for (let b = a + 1; b < N; b++)
      for (let c = b + 1; c < N; c++) {
        const xa = X(a), ya = Y(a), xb = X(b), yb = Y(b), xc = X(c), yc = Y(c);
        if ((xb - xa) * (yc - ya) === (xc - xa) * (yb - ya)) continue; // collinear -> masks 0
        const tid = idx3[(a * N + b) * N + c];
        let m0 = 0, m1 = 0, m2 = 0;
        for (let z = 0; z < N; z++) {
          if (z === a || z === b || z === c) continue;
          if (det4(a, b, c, z) === 0) {
            const y = Y(z), x = X(z);
            if (y === 0) m0 |= 1 << x; else if (y === 1) m1 |= 1 << x; else m2 |= 1 << x;
          }
        }
        circMask[tid * 3] = m0; circMask[tid * 3 + 1] = m1; circMask[tid * 3 + 2] = m2;
      }
}
function tidOf(p, q, s) {
  let a = p, b = q, c = s, t;
  if (a > b) { t = a; a = b; b = t; }
  if (b > c) { t = b; b = c; c = t; }
  if (a > b) { t = a; a = b; b = t; }
  return idx3[(a * N + b) * N + c];
}

// ---------- catalog (circles with >= 4 board points) ----------
let catalogCount = 0;
{
  const seen = new Set();
  for (let a = 0; a < N; a++)
    for (let b = a + 1; b < N; b++)
      for (let c = b + 1; c < N; c++) {
        const tid = idx3[(a * N + b) * N + c];
        const t0 = circMask[tid * 3], t1 = circMask[tid * 3 + 1], t2 = circMask[tid * 3 + 2];
        if ((t0 | t1 | t2) === 0) continue;
        const fa = t0 | (Y(a) === 0 ? 1 << X(a) : 0) | (Y(b) === 0 ? 1 << X(b) : 0) | (Y(c) === 0 ? 1 << X(c) : 0);
        const fb = t1 | (Y(a) === 1 ? 1 << X(a) : 0) | (Y(b) === 1 ? 1 << X(b) : 0) | (Y(c) === 1 ? 1 << X(c) : 0);
        const fc = t2 | (Y(a) === 2 ? 1 << X(a) : 0) | (Y(b) === 2 ? 1 << X(b) : 0) | (Y(c) === 2 ? 1 << X(c) : 0);
        const k = `${fa}|${fb}|${fc}`;
        if (!seen.has(k)) { seen.add(k); catalogCount++; }
      }
}

// ---------- authoritative config check ----------
function checkConfig(rows) {
  const pts = [];
  for (let r = 0; r < 3; r++) for (const x of rows[r]) pts.push(r * m + x);
  const s = pts.length;
  if (s === 0) return false;
  for (let i = 0; i < s; i++) {
    const zr = Y(pts[i]), zx = X(pts[i]);
    for (let j = 0; j < s; j++) {
      if (j === i) continue;
      for (let k2 = j + 1; k2 < s; k2++) {
        if (k2 === i) continue;
        for (let l = k2 + 1; l < s; l++) {
          if (l === i) continue;
          const tid = tidOf(pts[j], pts[k2], pts[l]);
          if (circMask[tid * 3 + zr] & (1 << zx)) return false;
        }
      }
    }
  }
  for (let r = 0; r < 3; r++) {
    if (rows[r].length === 3) continue;
    let empt = FULL;
    for (const x of rows[r]) empt &= ~(1 << x);
    if (empt === 0) continue;
    let cov = 0;
    for (let j = 0; j < s; j++)
      for (let k2 = j + 1; k2 < s; k2++)
        for (let l = k2 + 1; l < s; l++) {
          const tid = tidOf(pts[j], pts[k2], pts[l]);
          cov |= circMask[tid * 3 + r];
        }
    if (empt & ~cov) return false;
  }
  return true;
}

// ---------- subsets ----------
function subsets(k) {
  if (k === 0) return [[]];
  const out = [];
  const cur = [];
  (function rec(start, left) {
    if (left === 0) { out.push(cur.slice()); return; }
    for (let x = start; x <= m - left; x++) { cur.push(x); rec(x + 1, left - 1); cur.pop(); }
  })(0, k);
  return out;
}
const SUBS = [subsets(0), subsets(1), subsets(2), subsets(3)];

// ---------- results ----------
const counts = {};
for (let s = 1; s <= MAXS; s++) counts[s] = 0;
const witnesses = { 5: [], 6: [], 7: [], 8: [] };
const WCAP = 2000;
const profileCounts = {};
function record(rows, key) {
  const s = rows[0].length + rows[1].length + rows[2].length;
  counts[s]++;
  profileCounts[key] = (profileCounts[key] || 0) + 1;
  if (witnesses[s] && witnesses[s].length < WCAP) witnesses[s].push([rows[0].slice(), rows[1].slice(), rows[2].slice()]);
}
let nodes = 0;

// ---------- generic engine ----------
function genericProfile(k0, k1, k2) {
  const key = `${k0}${k1}${k2}`;
  for (const r0 of SUBS[k0])
    for (const r1 of SUBS[k1])
      for (const r2 of SUBS[k2]) {
        nodes++;
        if (checkConfig([r0, r1, r2])) record([r0, r1, r2], key);
      }
}

// ---------- lazy S(x) ----------
// S(x) = {x} U {d in row r : circle(outerPair, x) contains d for some pair of outer stones}
// computeS(x) with outer points O (none in row r): 15 pair lookups for |O|=6.
function makeS(outer, r) {
  const n = outer.length;
  const pairs = [];
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) pairs.push([outer[i], outer[j]]);
  return function S(x) {
    let sMask = 1 << x;
    const xp = r * m + x;
    for (let i = 0; i < pairs.length; i++) {
      const tid = tidOf(pairs[i][0], pairs[i][1], xp);
      sMask |= circMask[tid * 3 + r];
    }
    return sMask;
  };
}

// candidate stone placements in row r (size k) covering all cells of U.
// k=0: [[]] iff U empty; k=1: singletons of intersection; k=2: hitting pairs.
function candRowR(U, k, S) {
  const xs = [];
  for (let x = 0; x < m; x++) if (U & (1 << x)) xs.push(x);
  if (k === 0) return xs.length === 0 ? [[]] : [];
  if (k === 1) {
    let inter = FULL;
    for (const x of xs) { inter &= S(x); if (inter === 0) return []; }
    const out = [];
    for (let c = 0; c < m; c++) if (inter & (1 << c)) out.push([c]);
    return out;
  }
  if (k === 2) {
    if (xs.length === 0) { // U empty: every pair is a candidate
      const out = [];
      for (let d1 = 0; d1 < m; d1++) for (let d2 = d1 + 1; d2 < m; d2++) out.push([d1, d2]);
      return out;
    }
    const Smap = new Map();
    const single = [];
    for (const x of xs) {
      const sMask = S(x);
      Smap.set(x, sMask);
      if (sMask === (1 << x)) { single.push(x); if (single.length > 2) return []; }
    }
    const out = [];
    const seen = new Set();
    function tryPair(d1, d2) {
      const key = d1 < d2 ? d1 * 100 + d2 : d2 * 100 + d1;
      if (seen.has(key)) return; seen.add(key);
      for (const x of xs) {
        const sMask = Smap.get(x);
        if (!((sMask & (1 << d1)) || (sMask & (1 << d2)))) return;
      }
      out.push(d1 < d2 ? [d1, d2] : [d2, d1]);
    }
    if (single.length === 2) { tryPair(single[0], single[1]); return out; }
    if (single.length === 1) {
      const d1 = single[0];
      let inter = FULL, ok = true;
      for (const x of xs) {
        const sMask = Smap.get(x);
        if (!(sMask & (1 << d1))) { inter &= sMask; if (inter === 0) { ok = false; break; } }
      }
      if (ok) for (let d2 = 0; d2 < m; d2++) if (inter & (1 << d2)) tryPair(d1, d2);
      return out;
    }
    for (let d1 = 0; d1 < m; d1++) {
      let inter = FULL, ok = true;
      for (const x of xs) {
        const sMask = Smap.get(x);
        if (!(sMask & (1 << d1))) { inter &= sMask; if (inter === 0) { ok = false; break; } }
      }
      if (!ok) continue;
      for (let d2 = d1 + 1; d2 < m; d2++) if (inter & (1 << d2)) tryPair(d1, d2);
    }
    return out;
  }
  return [];
}

// safety of outer stones (all in rows != r... may include several rows):
// only circles with 2+2 in two rows can be violated within outer stones when
// outer stones occupy exactly 2 rows. General check here: all 4-subsets via masks.
function outerUnsafe(outer) {
  const n = outer.length;
  for (let i = 0; i < n; i++) {
    const zr = Y(outer[i]), zx = X(outer[i]);
    for (let j = 0; j < n; j++) {
      if (j === i) continue;
      for (let k2 = j + 1; k2 < n; k2++) {
        if (k2 === i) continue;
        for (let l = k2 + 1; l < n; l++) {
          if (l === i) continue;
          const tid = tidOf(outer[j], outer[k2], outer[l]);
          if (circMask[tid * 3 + zr] & (1 << zx)) return true;
        }
      }
    }
  }
  return false;
}

// 33k family: full rows i,j; deficient row r with kD stones
function search33k(i, j, r, kD, pkey) {
  for (const A of SUBS[3]) {
    const aPts = A.map(x => i * m + x);
    for (const B of SUBS[3]) {
      nodes++;
      const bPts = B.map(x => j * m + x);
      const outer = aPts.concat(bPts);
      // safety within outer: (2,2,0) circles only (2 rows occupied)
      let unsafe = false;
      for (let ai = 0; ai < 3 && !unsafe; ai++)
        for (let aj = ai + 1; aj < 3 && !unsafe; aj++)
          for (let bi = 0; bi < 3 && !unsafe; bi++) {
            const tid = tidOf(aPts[ai], aPts[aj], bPts[bi]);
            const mk = circMask[tid * 3 + j];
            for (let bj = 0; bj < 3; bj++) if (bj !== bi && (mk & (1 << B[bj]))) { unsafe = true; break; }
          }
      if (unsafe) continue;
      let M = 0;
      for (let p = 0; p < 6; p++)
        for (let qq = p + 1; qq < 6; qq++)
          for (let s = qq + 1; s < 6; s++) {
            const tid = tidOf(outer[p], outer[qq], outer[s]);
            M |= circMask[tid * 3 + r];
          }
      const U = FULL & ~M;
      const S = makeS(outer, r);
      const cands = candRowR(U, kD, S);
      for (const D of cands) {
        const rows = [[], [], []];
        rows[i] = A; rows[j] = B; rows[r] = D;
        if (checkConfig(rows)) record(rows, pkey);
      }
    }
  }
}

// 3jk family: full row i; deficient rows j (kJ stones, fixed) and k (kK stones, chosen)
function search3jk(i, j, k, kJ, kK, pkey) {
  for (const A of SUBS[3]) {
    const aPts = A.map(x => i * m + x);
    for (const B of SUBS[kJ]) {
      nodes++;
      const bPts = B.map(x => j * m + x);
      const outer = aPts.concat(bPts);
      if (outerUnsafe(outer)) continue; // covers (2,2,0) and any other 4-subset
      // row k coverage
      let M = 0;
      const n = outer.length;
      for (let p = 0; p < n; p++)
        for (let qq = p + 1; qq < n; qq++)
          for (let s = qq + 1; s < n; s++) {
            const tid = tidOf(outer[p], outer[qq], outer[s]);
            M |= circMask[tid * 3 + k];
          }
      const U = FULL & ~M;
      const S = makeS(outer, k);
      const candsK = candRowR(U, kK, S);
      for (const D of candsK) {
        // row j: all stones placed now; empty cells must be covered
        const all = outer.concat(D.map(x => k * m + x));
        let M2 = 0;
        const n2 = all.length;
        for (let p = 0; p < n2; p++)
          for (let qq = p + 1; qq < n2; qq++)
            for (let s = qq + 1; s < n2; s++) {
              const tid = tidOf(all[p], all[qq], all[s]);
              M2 |= circMask[tid * 3 + j];
            }
        let emptJ = FULL;
        for (const x of B) emptJ &= ~(1 << x);
        if (emptJ & ~M2) continue;
        const rows = [[], [], []];
        rows[i] = A; rows[j] = B; rows[k] = D;
        if (checkConfig(rows)) record(rows, pkey);
      }
    }
  }
}

// (2,2,2)
function search222(pkey) {
  for (const B0 of SUBS[2]) {
    for (const B1 of SUBS[2]) {
      nodes++;
      if (det4(0 * m + B0[0], 0 * m + B0[1], 1 * m + B1[0], 1 * m + B1[1]) === 0) continue;
      const outer = [0 * m + B0[0], 0 * m + B0[1], 1 * m + B1[0], 1 * m + B1[1]];
      let M = 0;
      for (let p = 0; p < 4; p++)
        for (let qq = p + 1; qq < 4; qq++)
          for (let s = qq + 1; s < 4; s++) {
            const tid = tidOf(outer[p], outer[qq], outer[s]);
            M |= circMask[tid * 3 + 2];
          }
      const U = FULL & ~M;
      const S = makeS(outer, 2);
      const cands = candRowR(U, 2, S);
      for (const D of cands) {
        const rows = [B0, B1, D];
        if (checkConfig(rows)) record(rows, pkey);
      }
    }
  }
}

// ---------- driver ----------
const t0 = Date.now();
let pkey = '';
for (let k0 = 0; k0 <= Math.min(3, m); k0++)
  for (let k1 = 0; k1 <= Math.min(3, m); k1++)
    for (let k2 = 0; k2 <= Math.min(3, m); k2++) {
      const s = k0 + k1 + k2;
      if (s === 0 || s > MAXS) continue;
      if (k0 === 3 && k1 === 3 && k2 === 3) continue;
      pkey = `${k0}${k1}${k2}`;
      if (MODE === 'generic') { genericProfile(k0, k1, k2); continue; }
      const ks = [k0, k1, k2];
      const nFull = ks.filter(v => v === 3).length;
      if (nFull === 2) {
        const r = ks.findIndex(v => v < 3);
        const others = [0, 1, 2].filter(x => x !== r);
        search33k(others[0], others[1], r, ks[r], pkey);
      } else if (nFull === 1) {
        const i = ks.indexOf(3);
        const others = [0, 1, 2].filter(x => x !== i);
        search3jk(i, others[0], others[1], ks[others[0]], ks[others[1]], pkey);
      } else if (k0 === 2 && k1 === 2 && k2 === 2) {
        search222(pkey);
      } else {
        genericProfile(k0, k1, k2);
      }
    }
const wallMs = Date.now() - t0;

const out = {
  m, mode: MODE, q: 4, catalogCircles: catalogCount,
  counts, totalDefect: Object.values(counts).reduce((a, b) => a + b, 0),
  witnesses, profileCounts, nodes, wallMs,
};
fs.writeFileSync(OUT, JSON.stringify(out));
console.log(`m=${m} mode=${MODE} catalog=${catalogCount} counts=${JSON.stringify(counts)} total=${out.totalDefect} nodes=${nodes} wall=${wallMs}ms`);