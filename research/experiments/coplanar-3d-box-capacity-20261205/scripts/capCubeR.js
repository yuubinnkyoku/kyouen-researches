// capCubeR.js -- exact slice-based search for safe T=3a configs in an a x a x c box
// (a = b; c arbitrary). Slices = x-slices, each exactly 3 stones (T=3a forces it);
// y-slices also exactly 3 (3b = T); z-slices <= 3 (c of them).
// Same cross-slice case analysis as capCube.js:
//  (2,2) <=> parallel pair dirs => dir-disjointness; (2,1,1) via badMask/fpList;
//  (1,1,1,1) (a=4) direct; collinear triples via badMask linMask part + columns.
// Slice0 restricted to D2 orbit reps (y-flip, z-flip; sound for existence+exclusion).
// Usage: node capCubeR.js a c          (box a x a x c, T = 3a)
//        node capCubeR.js a c test    (property test mode)
'use strict';
const a = parseInt(process.argv[2]);
const c = parseInt(process.argv[3]);
const b = a;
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
  const y1 = gy(p1), z1 = gz(p1), y2 = gy(p2), z2 = gz(p2), y3 = gy(p3), z3 = gz(p3);
  if ((y2-y1)*(z3-z1) === (z2-z1)*(y3-y1)) continue;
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
const marginMap = new Map(); // yPack -> subs with those exact y-counts
for (const s of subs) {
  if (!marginMap.has(s.yp)) marginMap.set(s.yp, []);
  marginMap.get(s.yp).push(s);
}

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

// ---- search ----
const stats = { pairs: 0, s2: 0, m3raw: 0, m3dir: 0, m3bad: 0, m3fp: 0, m3col: 0, s3cand: 0, full: 0 };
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
  let cands = subs;
  if (last) {
    let ypCap = 0;
    for (let y = 0; y < b; y++) ypCap += (3 - rowSum[y]) * Math.pow(4, y);
    const all = marginMap.get(ypCap) || [];
    cands = [];
    for (const s of all) {
      let ok = true;
      for (let z = 0; z < c; z++) if (s.cols[z] > 3 - colSum[z]) { ok = false; break; }
      if (ok) cands.push(s);
    }
  }
  for (const s of cands) {
    if (s.dmLo & dmLo || s.dmHi & dmHi) continue;
    let ok = true;
    for (let y = 0; y < b; y++) { const cap = 3 - rowSum[y]; if (last ? s.rows[y] !== cap : s.rows[y] > cap) { ok = false; break; } }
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
      stats.s3cand++;
      if (a >= 4) { stats.full++; if (!check1111(chosen, s)) continue; }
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
if (process.argv[4] !== 'test') {
  let found = false;
  for (const r of reps) {
    if (search(1, [subByMask.get(r)])) { found = true; break; }
  }
  const out = { a, b, c, T, subs: subs.length, reps: reps.length, found, stats, wall_ms: Date.now() - t0 };
  if (found) { out.witness = witness; out.verify = verifyAll(witness); }
  console.log(JSON.stringify(out));
}

