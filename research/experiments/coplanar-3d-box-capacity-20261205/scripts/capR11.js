// capR11.js -- exact slice-based search for safe T=3a-1 configs in an a x a x c box
// (a = b; c arbitrary). Generalizes capCubeR.js from T=3a to T=3a-1.
//
// Structure forced by the slice bound (each axis-parallel slice is a plane, so <=3
// stones; T=3a-1 over a x-slices => exactly one x-slice holds 2 stones, the rest 3).
// By x-reflection the deficient x-slice position is normalized to d in {a-2, a-1}
// (two size patterns). Likewise exactly one y-row (y-slice) holds 2 stones: ty is
// enumerated over all b values (y-flip is spent on slice-0 D2 normalization, so no
// further reduction is claimed). z-slices are only bounded (<=3), no exactness.
//
// Slice 0 is always a full 3-subset and is restricted to D2 orbit reps
// (y-flip, z-flip; sound for existence AND exclusion: for any solution, apply
// x-reflection if needed, then the D2 element mapping slice 0 to its rep; the
// resulting (pattern, ty, rep) is enumerated).
//
// Cross-slice case analysis (slices may now hold 2 or 3 stones):
//  (4) in-slice: excluded by 3-subset non-collinearity (2-subsets trivial);
//  (3,1) impossible (3 non-collinear points fix the slice plane);
//  (2,2) <=> the two pair-lines are parallel => dir-disjointness (a 2-subset
//      contributes its single pair direction);
//  (2,1,1) via badMask/fpList generalized to variable slice sizes;
//  (1,1,1,1) (a=4) direct test on the last slice;
//  collinear triples: in-slice excluded; x-columns <= 2 (colCnt); triples over
//      3 distinct slices are caught via their chosen-chosen pair (linMask part of
//      badMask). 2-same-slice pairs lie in the slice plane, so a third collinear
//      point would be in the same slice -- impossible.
//
// Usage: node capR11.js a c        (box a x a x c, T = 3a-1)
//        node capR11.js a c test  (calibration summary only)
'use strict';
const a = parseInt(process.argv[2]);
const c = parseInt(process.argv[3]);
const b = a;
const T = 3 * a - 1;
const SL = b * c, N = a * SL;
const t0 = Date.now();
const sub3 = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const cross = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const gcd2 = (x, y) => y ? gcd2(y, x % y) : x;
const cid = (x, y, z) => x * SL + c * y + z;
const pt = id => [Math.floor(id / SL), Math.floor((id % SL) / c), id % c]; // (x,y,z)
const gy = p => Math.floor(p / c), gz = p => p % c;

// ---- slice subsets ----
const dirKey = (p, q) => {
  let dy = gy(q)-gy(p), dz = gz(q)-gz(p);
  const g = gcd2(Math.abs(dy), Math.abs(dz)); dy /= g; dz /= g;
  if (dy < 0 || (dy === 0 && dz < 0)) { dy = -dy; dz = -dz; }
  return (dy + b) * (2*c) + (dz + c);
};
function mkMeta(cells) { // cells: array of grid cells (y,z packed as c*y+z)
  const mask = cells.reduce((m, p) => m | (1 << p), 0);
  const rows = new Array(b).fill(0), cols = new Array(c).fill(0);
  for (const p of cells) { rows[gy(p)]++; cols[gz(p)]++; }
  let dmLo = 0, dmHi = 0, yp = 0;
  for (let i = 0; i < cells.length; i++) for (let j = i+1; j < cells.length; j++) {
    const k = dirKey(cells[i], cells[j]);
    if (k < 32) dmLo |= 1 << k; else dmHi |= 1 << (k - 32);
  }
  for (let y = 0; y < b; y++) yp += rows[y] * Math.pow(4, y);
  return { mask, cells, rows, cols, dmLo, dmHi, yp };
}
const subs3 = [], subs2 = [];
for (let p1 = 0; p1 < SL; p1++) for (let p2 = p1+1; p2 < SL; p2++) {
  subs2.push(mkMeta([p1, p2]));
  for (let p3 = p2+1; p3 < SL; p3++) {
    if ((gy(p2)-gy(p1))*(gz(p3)-gz(p1)) === (gz(p2)-gz(p1))*(gy(p3)-gy(p1))) continue;
    subs3.push(mkMeta([p1, p2, p3]));
  }
}
const margin3 = new Map(), margin2 = new Map();
for (const s of subs3) { if (!margin3.has(s.yp)) margin3.set(s.yp, []); margin3.get(s.yp).push(s); }
for (const s of subs2) { if (!margin2.has(s.yp)) margin2.set(s.yp, []); margin2.get(s.yp).push(s); }

// ---- D2 orbit reps for slice 0 (3-subsets) ----
const D2 = [
  (y, z) => [y, z], (y, z) => [b-1-y, z], (y, z) => [y, c-1-z], (y, z) => [b-1-y, c-1-z]];
function repMask(mask) {
  let best = Infinity;
  for (const f of D2) {
    let m = 0;
    for (let p = 0; p < SL; p++) if ((mask >>> p) & 1) {
      const [ny, nz] = f(gy(p), gz(p));
      m |= 1 << (c * ny + nz);
    }
    if (m < best) best = m;
  }
  return best;
}
const repSet = new Set();
for (const s of subs3) repSet.add(repMask(s.mask));
const subByMask = new Map(subs3.map(s => [s.mask, s]));
const reps = [...repSet].sort((x, y) => x - y);

// ---- box-level precomputation (same as capCubeR) ----
const linMask = new Map();
for (let p = 0; p < N; p++) for (let q = p+1; q < N; q++) {
  const pa = pt(p), pb = pt(q);
  if (pa[0] === pb[0]) continue;
  let dx = pb[0]-pa[0], dy = pb[1]-pa[1], dz = pb[2]-pa[2];
  const g = gcd2(gcd2(Math.abs(dx), Math.abs(dy)), Math.abs(dz));
  dx /= g; dy /= g; dz /= g;
  const res = new Int32Array(a);
  for (let t2 = -2*a; t2 <= 2*a; t2++) {
    const x = pa[0] + t2*dx, y = pa[1] + t2*dy, z = pa[2] + t2*dz;
    if (x < 0 || x >= a || y < 0 || y >= b || z < 0 || z >= c) continue;
    if (x === pa[0] || x === pb[0]) continue;
    res[x] |= 1 << (c * y + z);
  }
  if (res.some(v => v)) linMask.set(p * N + q, res);
}
const planeMask = new Map();
for (let x = 0; x < a; x++) for (let p = 0; p < SL; p++) for (let q = p+1; q < SL; q++) {
  const A = cid(x, gy(p), gz(p)), A2 = cid(x, gy(q), gz(q));
  for (let sgl = 0; sgl < N; sgl++) {
    if (Math.floor(sgl / SL) === x) continue;
    const n = cross(sub3(pt(A2), pt(A)), sub3(pt(sgl), pt(A)));
    const res = new Int32Array(a);
    for (let cc = 0; cc < N; cc++) if (dot(n, sub3(pt(cc), pt(A))) === 0) res[Math.floor(cc / SL)] |= 1 << (c * pt(cc)[1] + pt(cc)[2]);
    planeMask.set((A * N + A2) * N + sgl, res);
  }
}
const fpPairs = new Map();
for (let p = 0; p < N; p++) for (let q = p+1; q < N; q++) {
  if (pt(p)[0] === pt(q)[0]) continue;
  const perSlice = new Array(a).fill(null);
  for (let t = 0; t < a; t++) {
    if (t === pt(p)[0] || t === pt(q)[0]) continue;
    const list = [];
    for (let d = 0; d < SL; d++) {
      const D = cid(t, gy(d), gz(d));
      const n = cross(sub3(pt(q), pt(p)), sub3(pt(D), pt(p)));
      if (n[0] === 0 && n[1] === 0 && n[2] === 0) continue;
      let dmask = 0;
      for (let e = 0; e < SL; e++) {
        const E = cid(t, gy(e), gz(e));
        if (dot(n, sub3(pt(E), pt(p))) === 0) dmask |= 1 << e;
      }
      dmask &= ~(1 << d);
      if (dmask) list.push([d, dmask]);
    }
    if (list.length) perSlice[t] = list;
  }
  fpPairs.set(p * N + q, perSlice);
}

// ---- cached badMask / fpList (generalized to variable slice sizes) ----
const badCache = new Map();
function badMask(i, si, j, sj) {
  const key = `${i},${si.mask},${j},${sj.mask}`;
  let r = badCache.get(key);
  if (r) return r;
  const res = new Int32Array(a);
  const bi = si.cells.map(p => cid(i, gy(p), gz(p)));
  const bj = sj.cells.map(p => cid(j, gy(p), gz(p)));
  for (let u = 0; u < bi.length; u++) for (let v = u+1; v < bi.length; v++) {
    const p1 = Math.min(bi[u], bi[v]), p2 = Math.max(bi[u], bi[v]);
    for (const s of bj) {
      const pm = planeMask.get((p1 * N + p2) * N + s);
      for (let t = 0; t < a; t++) if (t !== i && t !== j) res[t] |= pm[t];
    }
  }
  for (let u = 0; u < bj.length; u++) for (let v = u+1; v < bj.length; v++) {
    const q1 = Math.min(bj[u], bj[v]), q2 = Math.max(bj[u], bj[v]);
    for (const s of bi) {
      const pm = planeMask.get((q1 * N + q2) * N + s);
      for (let t = 0; t < a; t++) if (t !== i && t !== j) res[t] |= pm[t];
    }
  }
  for (const s of bi) for (const s2 of bj) {
    const lm = linMask.get(Math.min(s, s2) * N + Math.max(s, s2));
    if (lm) for (let t = 0; t < a; t++) if (t !== i && t !== j) res[t] |= lm[t];
  }
  badCache.set(key, res);
  return res;
}
const fpCache = new Map();
function fpList(i, si, j, sj, t) {
  const key = `${i},${si.mask},${j},${sj.mask},${t}`;
  let r = fpCache.get(key);
  if (r) return r;
  const bi = si.cells.map(p => cid(i, gy(p), gz(p)));
  const bj = sj.cells.map(p => cid(j, gy(p), gz(p)));
  const out = [];
  for (const s of bi) for (const s2 of bj) {
    const fp = fpPairs.get(Math.min(s, s2) * N + Math.max(s, s2));
    if (fp && fp[t]) for (const e of fp[t]) out.push(e);
  }
  fpCache.set(key, out);
  return out;
}

// ---- search ----
const stats = { combos: 0, pairs: 0, s2: 0, lastcand: 0, full: 0 };
let witness = null;
function check1111(chosen, s) {
  const P = [];
  for (let i = 0; i < chosen.length; i++) P.push(chosen[i].cells.map(p => [i, gy(p), gz(p)]));
  P.push(s.cells.map(p => [chosen.length, gy(p), gz(p)]));
  for (const A of P[0]) for (const B of P[1]) for (const C of P[2]) for (const D of P[3]) {
    const n = cross(sub3(B, A), sub3(C, A));
    if (n[0] === 0 && n[1] === 0 && n[2] === 0) return false;
    if (dot(n, sub3(D, A)) === 0) return false;
  }
  return true;
}
function search(k, chosen, sizes, tgt) {
  const last = k === a - 1;
  let dmLo = 0, dmHi = 0;
  for (const cc of chosen) { dmLo |= cc.dmLo; dmHi |= cc.dmHi; }
  const rowSum = new Array(b).fill(0), colSum = new Array(c).fill(0);
  for (const cc of chosen) for (let y = 0; y < b; y++) rowSum[y] += cc.rows[y];
  for (const cc of chosen) for (let z = 0; z < c; z++) colSum[z] += cc.cols[z];
  const colCnt = new Uint8Array(SL);
  for (const cc of chosen) for (const p of cc.cells) colCnt[p]++;
  let badFromChosen = 0;
  const fpLists = [];
  for (let i = 0; i < k; i++) for (let j = i+1; j < k; j++) {
    badFromChosen |= badMask(i, chosen[i], j, chosen[j])[k];
    fpLists.push(fpList(i, chosen[i], j, chosen[j], k));
  }
  let cands, exactPack = -1;
  if (last) {
    let yp = 0;
    for (let y = 0; y < b; y++) yp += (tgt[y] - rowSum[y]) * Math.pow(4, y);
    const mm = sizes[k] === 3 ? margin3 : margin2;
    const all = mm.get(yp) || [];
    exactPack = yp;
    cands = [];
    for (const s of all) {
      let ok = true;
      for (let z = 0; z < c; z++) if (s.cols[z] > 3 - colSum[z]) { ok = false; break; }
      if (ok) cands.push(s);
    }
  } else {
    cands = sizes[k] === 3 ? subs3 : subs2;
  }
  for (const s of cands) {
    if (s.dmLo & dmLo || s.dmHi & dmHi) continue;
    let ok = true;
    for (let y = 0; y < b; y++) {
      const cap = tgt[y] - rowSum[y];
      if (last ? s.rows[y] !== cap : s.rows[y] > cap) { ok = false; break; }
    }
    if (!ok) continue;
    for (let z = 0; z < c; z++) { const cap = 3 - colSum[z]; if (s.cols[z] > cap) { ok = false; break; } }
    if (!ok) continue;
    if (s.mask & badFromChosen) continue;
    let badp = false;
    for (const L of fpLists) for (const [d, dm] of L) if ((s.mask >>> d) & 1 && s.mask & dm) { badp = true; break; }
    if (badp) continue;
    let bcol = false;
    for (const p of s.cells) if (colCnt[p] === 2) { bcol = true; break; }
    if (bcol) continue;
    if (k === 1) stats.pairs++;
    if (k === 2) stats.s2++;
    if (last) {
      stats.lastcand++;
      if (a >= 4) { stats.full++; if (!check1111(chosen, s)) continue; }
      witness = [];
      for (let i = 0; i < k; i++) for (const p of chosen[i].cells) witness.push([i, gy(p), gz(p)]);
      for (const p of s.cells) witness.push([k, gy(p), gz(p)]);
      return true;
    }
    if (search(k + 1, [...chosen, s], sizes, tgt)) return true;
  }
  return false;
}
function verifyAll(W) {
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
    const u = sub3(W[j], W[i]), v = sub3(W[k], W[i]);
    if (u[0]*v[1] === u[1]*v[0] && u[0]*v[2] === u[2]*v[0] && u[1]*v[2] === u[2]*v[1]) return 'COLLINEAR-TRIPLE';
  }
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
    const u = sub3(W[j], W[i]), v = sub3(W[k], W[i]), w = sub3(W[l], W[i]);
    const cr = cross(u, v);
    if ((cr[0] === 0 && cr[1] === 0 && cr[2] === 0) || dot(cr, w) === 0) return 'COPLANAR';
  }
  return 'OK';
}

let found = false;
const patterns = [];
for (const d of [a - 2, a - 1]) {
  const sizes = new Array(a).fill(3);
  sizes[d] = 2;
  patterns.push(sizes);
}
for (const sizes of patterns) {
  for (let ty = 0; ty < b; ty++) {
    const tgt = new Array(b).fill(3);
    tgt[ty] = 2;
    stats.combos++;
    for (const r of reps) {
      if (search(1, [subByMask.get(r)], sizes, tgt)) { found = true; break; }
    }
    if (found) break;
  }
  if (found) break;
}
const out = { a, b, c, T, subs3: subs3.length, subs2: subs2.length, reps: reps.length, found, stats, wall_ms: Date.now() - t0 };
if (found) { out.witness = witness; out.verify = verifyAll(witness); }
console.log(JSON.stringify(out));

