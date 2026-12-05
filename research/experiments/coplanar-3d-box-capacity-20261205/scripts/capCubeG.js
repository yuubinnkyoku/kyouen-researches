// capCubeG.js -- exact slice-based search for safe T=3a configs in an a x b x c box
// where a = min(a,b,c) (x-slices along the min axis). Generalizes capCubeR.js to
// b, c > a: x-slices are exactly 3 stones each (T=3a forces it); y-slices and
// z-slices are only bounded (<= 3), so the last x-slice uses caps only
// (no exact fill). Cross-slice case analysis as in capCubeR:
//   (4) in-slice excluded; (3,1) impossible; (2,2) <=> parallel pair dirs
//   => dir-disjointness; (2,1,1) via badMask/fpList; collinear triples via
//   badMask linMask part + x-columns <= 2; (1,1,1,1) quads = one stone from each
//   of 4 distinct slices: checked when the 4th of those slices is completed
//   (C(k+1,4) combos after placing slice k, plus C(a,4) at the last slice).
// Slice 0 restricted to D2 orbit reps (y-flip, z-flip; sound for existence and
// exclusion since D2 preserves x-slices and the all-3 size pattern).
// Usage: node capCubeG.js a b c     (T = 3a)
'use strict';
const a = parseInt(process.argv[2]);
const b = parseInt(process.argv[3]);
const c = parseInt(process.argv[4]);
const T = 3 * a;
const SL = b * c, N = a * SL;
const t0 = Date.now();
const sub3 = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const cross = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const gcd2 = (x, y) => y ? gcd2(y, x % y) : x;
const cid = (x, y, z) => x * SL + c * y + z;
const pt = id => [Math.floor(id / SL), Math.floor((id % SL) / c), id % c]; // (x,y,z)
const gy = p => Math.floor(p / c), gz = p => p % c;

// ---- slice 3-subsets (no 3 collinear in the b x c grid) ----
const subs = [];
for (let p1 = 0; p1 < SL; p1++) for (let p2 = p1+1; p2 < SL; p2++) for (let p3 = p2+1; p3 < SL; p3++) {
  if ((gy(p2)-gy(p1))*(gz(p3)-gz(p1)) === (gz(p2)-gz(p1))*(gy(p3)-gy(p1))) continue;
  const cells = [p1, p2, p3];
  const rows = new Array(b).fill(0), cols = new Array(c).fill(0);
  for (const p of cells) { rows[gy(p)]++; cols[gz(p)]++; }
  const dirKey = (p, q) => {
    let dy = gy(q)-gy(p), dz = gz(q)-gz(p);
    const g = gcd2(Math.abs(dy), Math.abs(dz)); dy /= g; dz /= g;
    if (dy < 0 || (dy === 0 && dz < 0)) { dy = -dy; dz = -dz; }
    return (dy + b) * (2*c) + (dz + c);
  };
  const keys = [dirKey(p1, p2), dirKey(p1, p3), dirKey(p2, p3)];
  let dmLo = 0, dmHi = 0;
  for (const k of keys) { if (k < 32) dmLo |= 1 << k; else dmHi |= 1 << (k - 32); }
  let yp = 0;
  for (let y = 0; y < b; y++) yp += rows[y] * Math.pow(4, y);
  subs.push({ mask: (1<<p1)|(1<<p2)|(1<<p3), cells, rows, cols, dmLo, dmHi, yp });
}
const subByMask = new Map(subs.map(s => [s.mask, s]));

// ---- D2 orbit reps for slice 0 ----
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
for (const s of subs) repSet.add(repMask(s.mask));
const reps = [...repSet].sort((x, y) => x - y);

// ---- box-level precomputation ----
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

// ---- cached badMask / fpList ----
const badCache = new Map();
function badMask(i, si, j, sj) {
  const key = `${i},${si.mask},${j},${sj.mask}`;
  let r = badCache.get(key);
  if (r) return r;
  const res = new Int32Array(a);
  const bi = si.cells.map(p => cid(i, gy(p), gz(p)));
  const bj = sj.cells.map(p => cid(j, gy(p), gz(p)));
  for (let u = 0; u < 3; u++) for (let v = u+1; v < 3; v++) {
    const p1 = Math.min(bi[u], bi[v]), p2 = Math.max(bi[u], bi[v]);
    for (const s of bj) {
      const pm = planeMask.get((p1 * N + p2) * N + s);
      for (let t = 0; t < a; t++) if (t !== i && t !== j) res[t] |= pm[t];
    }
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

// ---- (1,1,1,1) quad check among chosen slices (1 stone from each of 4 slices) ----
function quads1111Among(chosen, candCells, candX) {
  // chosen: array of {cells} for slices 0..k-1; candCells: cells of a new slice at x=candX.
  // Returns false if any quad (1 stone from each of 4 distinct slices) is coplanar.
  const P = [];
  for (let i = 0; i < chosen.length; i++) P.push(chosen[i].cells.map(p => [i, gy(p), gz(p)]));
  P.push(candCells.map(p => [candX, gy(p), gz(p)]));
  const m = P.length; // number of slices involved
  const idx = [0, 1, 2, 3];
  // iterate over all 4-subsets of slices
  const combo = [];
  function rec(start, depth) {
    if (depth === 4) {
      const [s0, s1, s2, s3] = combo;
      for (const A of P[s0]) for (const B of P[s1]) for (const C of P[s2]) for (const D of P[s3]) {
        const n = cross(sub3(B, A), sub3(C, A));
        if (n[0] === 0 && n[1] === 0 && n[2] === 0) return false;
        if (dot(n, sub3(D, A)) === 0) return false;
      }
      return true;
    }
    for (let i = start; i < m; i++) { combo[depth] = i; if (!rec(i + 1, depth + 1)) return false; }
    return true;
  }
  return rec(0, 0);
}

// ---- search ----
const stats = { pairs: 0, s2: 0, s3: 0, lastcand: 0, q1111: 0 };
let witness = null;
function search(k, chosen) {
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
  for (const s of subs) {
    if (s.dmLo & dmLo || s.dmHi & dmHi) continue;
    let ok = true;
    for (let y = 0; y < b; y++) { const cap = 3 - rowSum[y]; if (s.rows[y] > cap) { ok = false; break; } }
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
    if (k === 3) stats.s3++;
    // (1,1,1,1) quads completed by this slice (slices 0..k, need k+1 >= 4)
    if (k >= 3) { stats.q1111++; if (!quads1111Among(chosen, s.cells, k)) continue; }
    if (last) {
      stats.lastcand++;
      witness = [];
      for (let i = 0; i < k; i++) for (const p of chosen[i].cells) witness.push([i, gy(p), gz(p)]);
      for (const p of s.cells) witness.push([k, gy(p), gz(p)]);
      return true;
    }
    if (search(k + 1, [...chosen, s])) return true;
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
for (const r of reps) {
  if (search(1, [subByMask.get(r)])) { found = true; break; }
}
const out = { a, b, c, T, subs: subs.length, reps: reps.length, found, stats, wall_ms: Date.now() - t0 };
if (found) { out.witness = witness; out.verify = verifyAll(witness); }
console.log(JSON.stringify(out));

