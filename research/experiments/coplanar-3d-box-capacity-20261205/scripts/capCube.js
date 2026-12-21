// capCube.js -- exact slice-based search for safe T=3A configs in an A x A x A box.
// Game: forbidden = 4 coplanar (det=0; includes 4-collinear and any quad containing
// a collinear triple). For T>=4: safe <=> no 3 collinear AND no 4 coplanar.
// T=3A forces every axis-parallel slice to hold exactly 3 stones.
// Cross-slice case analysis (slices s_0..s_{A-1}, each a no-3-collinear 3-subset):
//  (4)/(3,1) quads impossible; (2,2) <=> parallel pair dirs => dir-disjointness;
//  (2,1,1) pair in slice i, singles j,k  -> badMask(i,mi,j,mj)[k];
//  (2,1,1) pair in candidate k, singles i,j -> fpList(i,mi,j,mj,k);
//  (1,1,1,1) (only A=4) -> direct test on last slice;
//  collinear triple: in-slice excluded; 3 distinct slices -> badMask linMask part.
// Slice0 restricted to D4 orbit reps (sound for existence AND exclusion).
// Usage: node capCube.js A
'use strict';
const A = parseInt(process.argv[2]);
const T = 3 * A;
const SL = A * A, N = A * SL;
const t0 = Date.now();
const Px = c => c % A, Py = c => Math.floor(c / A) % A, Pz = c => Math.floor(c / SL);
const sub3 = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const cross = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const gcd2 = (a, b) => b ? gcd2(b, a % b) : a;
const pt = c => [Px(c), Py(c), Pz(c)];
const cid = (x, y, z) => z * SL + A * y + x;

// ---- slice 3-subsets (no 3 collinear in the A x A grid) ----
const subs = [];
for (let p1 = 0; p1 < SL; p1++) for (let p2 = p1+1; p2 < SL; p2++) for (let p3 = p2+1; p3 < SL; p3++) {
  const X = p => [p % A, Math.floor(p / A)];
  const a = X(p1), b = X(p2), c = X(p3);
  if ((b[0]-a[0])*(c[1]-a[1]) === (b[1]-a[1])*(c[0]-a[0])) continue;
  const cells = [p1, p2, p3];
  const rows = new Array(A).fill(0), cols = new Array(A).fill(0);
  for (const p of cells) { rows[p % A]++; cols[Math.floor(p / A)]++; }
  const dirKey = (p, q) => {
    let dx = X(q)[0]-X(p)[0], dy = X(q)[1]-X(p)[1];
    const g = gcd2(Math.abs(dx), Math.abs(dy)); dx /= g; dy /= g;
    if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
    return (dx + 3) * 7 + (dy + 3);
  };
  const keys = [dirKey(p1, p2), dirKey(p1, p3), dirKey(p2, p3)];
  let dmLo = 0, dmHi = 0;
  for (const k of keys) { if (k < 32) dmLo |= 1 << k; else dmHi |= 1 << (k - 32); }
  let rp = 0, cp = 0;
  for (let x = 0; x < A; x++) { rp += rows[x] * Math.pow(4, x); cp += cols[x] * Math.pow(4, x); }
  subs.push({ mask: (1<<p1)|(1<<p2)|(1<<p3), cells, rows, cols, dmLo, dmHi, rp, cp });
}
const subByMask = new Map(subs.map(s => [s.mask, s]));
const PK = Math.pow(4, A);
const marginMap = new Map();
for (let idx = 0; idx < subs.length; idx++) {
  const s = subs[idx], key = s.rp * PK + s.cp;
  if (!marginMap.has(key)) marginMap.set(key, []);
  marginMap.get(key).push(s);
}

// ---- D4 orbit reps for slice 0 ----
const D4 = [
  (x, y) => [x, y], (x, y) => [A-1-y, x], (x, y) => [A-1-x, A-1-y], (x, y) => [y, A-1-x],
  (x, y) => [y, x], (x, y) => [x, A-1-y], (x, y) => [A-1-y, A-1-x], (x, y) => [A-1-x, y]];
function repMask(mask) {
  let best = Infinity;
  for (const f of D4) {
    let m = 0;
    for (let p = 0; p < SL; p++) if ((mask >>> p) & 1) {
      const [nx, ny] = f(p % A, Math.floor(p / A));
      m |= 1 << (A * ny + nx);
    }
    if (m < best) best = m;
  }
  return best;
}
const repSet = new Set();
for (const s of subs) repSet.add(repMask(s.mask));
const reps = [...repSet].sort((a, b) => a - b);

// ---- box-level precomputation ----
const linMask = new Map();
for (let a = 0; a < N; a++) for (let b = a+1; b < N; b++) {
  if (Pz(a) === Pz(b)) continue;
  const pa = pt(a), pb = pt(b);
  let dx = pb[0]-pa[0], dy = pb[1]-pa[1], dz = pb[2]-pa[2];
  const g = gcd2(gcd2(Math.abs(dx), Math.abs(dy)), Math.abs(dz));
  dx /= g; dy /= g; dz /= g;
  const res = new Int32Array(A);
  for (let t2 = -2*A; t2 <= 2*A; t2++) {
    const x = pa[0] + t2*dx, y = pa[1] + t2*dy, z = pa[2] + t2*dz;
    if (x < 0 || x >= A || y < 0 || y >= A || z < 0 || z >= A) continue;
    if (z === Pz(a) || z === Pz(b)) continue;
    res[z] |= 1 << (A * y + x);
  }
  if (res.some(v => v)) linMask.set(a * N + b, res);
}
const planeMask = new Map();
for (let z = 0; z < A; z++) for (let p = 0; p < SL; p++) for (let q = p+1; q < SL; q++) {
  const a = cid(p % A, Math.floor(p / A), z), a2 = cid(q % A, Math.floor(q / A), z);
  for (let b = 0; b < N; b++) {
    if (Pz(b) === z) continue;
    const n = cross(sub3(pt(a2), pt(a)), sub3(pt(b), pt(a)));
    const res = new Int32Array(A);
    for (let c = 0; c < N; c++) if (dot(n, sub3(pt(c), pt(a))) === 0) res[Pz(c)] |= 1 << (A * Py(c) + Px(c));
    planeMask.set((a * N + a2) * N + b, res);
  }
}
const fpPairs = new Map();
for (let a = 0; a < N; a++) for (let b = a+1; b < N; b++) {
  if (Pz(a) === Pz(b)) continue;
  const perSlice = new Array(A).fill(null);
  for (let t = 0; t < A; t++) {
    if (t === Pz(a) || t === Pz(b)) continue;
    const list = [];
    for (let p = 0; p < SL; p++) {
      const d = cid(p % A, Math.floor(p / A), t);
      const n = cross(sub3(pt(b), pt(a)), sub3(pt(d), pt(a)));
      if (n[0] === 0 && n[1] === 0 && n[2] === 0) continue; // anchor case covered by linMask
      let dmask = 0;
      for (let q = 0; q < SL; q++) {
        const d2 = cid(q % A, Math.floor(q / A), t);
        if (dot(n, sub3(pt(d2), pt(a))) === 0) dmask |= 1 << q;
      }
      dmask &= ~(1 << p);
      if (dmask) list.push([p, dmask]);
    }
    if (list.length) perSlice[t] = list;
  }
  fpPairs.set(a * N + b, perSlice);
}

// ---- cached badMask / fpList (keyed by slice indices + masks) ----
const badCache = new Map();
function badMask(i, si, j, sj) {
  const key = `${i},${si.mask},${j},${sj.mask}`;
  let r = badCache.get(key);
  if (r) return r;
  const res = new Int32Array(A);
  const bi = si.cells.map(p => cid(p % A, Math.floor(p / A), i));
  const bj = sj.cells.map(p => cid(p % A, Math.floor(p / A), j));
  for (let u = 0; u < 3; u++) for (let v = u+1; v < 3; v++) {
    const a = Math.min(bi[u], bi[v]), a2 = Math.max(bi[u], bi[v]);
    for (const b of bj) {
      const pm = planeMask.get((a * N + a2) * N + b);
      for (let t = 0; t < A; t++) if (t !== i && t !== j) res[t] |= pm[t];
    }
    const aJ = Math.min(bj[u], bj[v]), a2J = Math.max(bj[u], bj[v]);
    for (const b of bi) {
      const pm = planeMask.get((aJ * N + a2J) * N + b);
      for (let t = 0; t < A; t++) if (t !== i && t !== j) res[t] |= pm[t];
    }
  }
  for (const a of bi) for (const b of bj) {
    const lm = linMask.get(Math.min(a, b) * N + Math.max(a, b));
    if (lm) for (let t = 0; t < A; t++) if (t !== i && t !== j) res[t] |= lm[t];
  }
  badCache.set(key, res);
  return res;
}
const fpCache = new Map();
function fpList(i, si, j, sj, t) {
  const key = `${i},${si.mask},${j},${sj.mask},${t}`;
  let r = fpCache.get(key);
  if (r) return r;
  const bi = si.cells.map(p => cid(p % A, Math.floor(p / A), i));
  const bj = sj.cells.map(p => cid(p % A, Math.floor(p / A), j));
  const out = [];
  for (const a of bi) for (const b of bj) {
    const fp = fpPairs.get(Math.min(a, b) * N + Math.max(a, b));
    if (fp && fp[t]) for (const e of fp[t]) out.push(e);
  }
  fpCache.set(key, out);
  return out;
}

// ---- search ----
const stats = { pairs: 0, s2: 0, m3raw: 0, m3dir: 0, m3bad: 0, m3fp: 0, m3col: 0, s3cand: 0, full: 0 };
let witness = null;
function check1111(chosen, s) { // one cell per slice, A=4
  const P = [];
  for (let i = 0; i < chosen.length; i++)
    P.push(chosen[i].cells.map(p => [p % A, Math.floor(p / A), i]));
  P.push(s.cells.map(p => [p % A, Math.floor(p / A), chosen.length]));
  for (const a of P[0]) for (const b of P[1]) for (const c of P[2]) for (const d of P[3]) {
    const n = cross(sub3(b, a), sub3(c, a));
    if (n[0] === 0 && n[1] === 0 && n[2] === 0) return false;
    if (dot(n, sub3(d, a)) === 0) return false;
  }
  return true;
}
function search(k, chosen) {
  const last = k === A - 1;
  let dmLo = 0, dmHi = 0;
  for (const c of chosen) { dmLo |= c.dmLo; dmHi |= c.dmHi; }
  const rowSum = new Array(A).fill(0), colSum = new Array(A).fill(0);
  for (const c of chosen) for (let x = 0; x < A; x++) { rowSum[x] += c.rows[x]; colSum[x] += c.cols[x]; }
  const colCnt = new Uint8Array(SL);
  for (const c of chosen) for (const p of c.cells) colCnt[p]++;
  let badFromChosen = 0;
  const fpLists = [];
  for (let i = 0; i < k; i++) for (let j = i+1; j < k; j++) {
    badFromChosen |= badMask(i, chosen[i], j, chosen[j])[k];
    fpLists.push(fpList(i, chosen[i], j, chosen[j], k));
  }
  // candidate list
  let cands = subs;
  if (last) {
    let rpCap = 0, cpCap = 0;
    for (let x = 0; x < A; x++) { rpCap += (3 - rowSum[x]) * Math.pow(4, x); cpCap += (3 - colSum[x]) * Math.pow(4, x); }
    cands = marginMap.get(rpCap * PK + cpCap) || [];
  }
  if (last) stats.m3raw += cands.length;
  for (const s of cands) {
    if (s.dmLo & dmLo || s.dmHi & dmHi) { if (last) stats.m3dir++; continue; }
    let ok = true;
    for (let x = 0; x < A; x++) {
      const cap = 3 - rowSum[x];
      if (last ? s.rows[x] !== cap : s.rows[x] > cap) { ok = false; break; }
    }
    if (!ok) continue;
    for (let y = 0; y < A; y++) {
      const cap = 3 - colSum[y];
      if (last ? s.cols[y] !== cap : s.cols[y] > cap) { ok = false; break; }
    }
    if (!ok) continue;
    if (s.mask & badFromChosen) { if (last) stats.m3bad++; continue; }
    let badp = false;
    for (const L of fpLists) for (const [d, dm] of L)
      if ((s.mask >>> d) & 1 && s.mask & dm) { badp = true; break; }
    if (badp) { if (last) stats.m3fp++; continue; }
    let bcol = false;
    for (const p of s.cells) if (colCnt[p] === 2) { bcol = true; break; }
    if (bcol) { if (last) stats.m3col++; continue; }
    if (k === 1) stats.pairs++;
    if (k === 2) stats.s2++;
    if (last) {
      stats.s3cand++;
      if (A >= 4) { stats.full++; if (!check1111(chosen, s)) continue; }
      witness = [];
      for (let i = 0; i < k; i++) for (const p of chosen[i].cells) witness.push([p % A, Math.floor(p / A), i]);
      for (const p of s.cells) witness.push([p % A, Math.floor(p / A), k]);
      return true;
    }
    if (search(k + 1, [...chosen, s])) return true;
  }
  return false;
}
// ---- independent verification ----
function verifyAll(W) {
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
    const u = sub3(W[j], W[i]), v = sub3(W[k], W[i]);
    if (u[0]*v[1] === u[1]*v[0] && u[0]*v[2] === u[2]*v[0] && u[1]*v[2] === u[2]*v[1]) return 'COLLINEAR-TRIPLE';
  }
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
    const u = sub3(W[j], W[i]), v = sub3(W[k], W[i]), w = sub3(W[l], W[i]);
    const cr = cross(u, v);
    if (cr[0] === 0 && cr[1] === 0 && cr[2] === 0) return 'COPLANAR(collinear)';
    if (dot(cr, w) === 0) return 'COPLANAR';
  }
  return 'OK';
}
// ---- main ----
if (process.argv[3] !== 'test') {
let found = false;
for (const r of reps) {
  const s0 = subByMask.get(r);
  if (search(1, [s0])) { found = true; break; }
  process.stderr.write(`rep ${r} done, pairs=${stats.pairs} s2=${stats.s2} s3cand=${stats.s3cand} t=${((Date.now()-t0)/1000).toFixed(1)}s\n`);
}
const out = { A, T, subs: subs.length, reps: reps.length, found, stats, wall_ms: Date.now() - t0 };
if (found) { out.witness = witness; out.verify = verifyAll(witness); }
console.log(JSON.stringify(out));
}

// ---- property test mode: filter verdicts must equal direct geometric safety ----
if (process.argv[3] === 'test') {
  function mulberry32(seed) { return function() { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  const rnd = mulberry32(20261205);
  function geoSafe(W) {
    const n = W.length;
    for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
      const u = sub3(W[j], W[i]), v = sub3(W[k], W[i]);
      if (u[0]*v[1] === u[1]*v[0] && u[0]*v[2] === u[2]*v[0] && u[1]*v[2] === u[2]*v[1]) return false;
    }
    for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
      const u = sub3(W[j], W[i]), v = sub3(W[k], W[i]), w = sub3(W[l], W[i]);
      const cr = cross(u, v);
      if ((cr[0] === 0 && cr[1] === 0 && cr[2] === 0) || dot(cr, w) === 0) return false;
    }
    return true;
  }
  const ptsOf = (sl, s) => s.cells.map(p => [p % A, Math.floor(p / A), sl]);
  function colOK(list, s) {
    const cc = new Uint8Array(SL);
    for (const c of list) for (const p of c.cells) cc[p]++;
    for (const p of s.cells) if (cc[p] === 2) return false;
    return true;
  }
  let mism = 0, acc9 = 0, acc12 = 0, safe9 = 0, safe12 = 0;
  const TRI = 60000;
  for (let tr = 0; tr < TRI; tr++) {
    const s = [0, 0, 0, 0].map(() => subs[Math.floor(rnd() * subs.length)]);
    const v1 = !(s[1].dmLo & s[0].dmLo) && !(s[1].dmHi & s[0].dmHi);
    const v2 = !(s[2].dmLo & (s[0].dmLo | s[1].dmLo)) && !(s[2].dmHi & (s[0].dmHi | s[1].dmHi))
      && !(s[2].mask & badMask(0, s[0], 1, s[1])[2])
      && !fpList(0, s[0], 1, s[1], 2).some(([d, dm]) => ((s[2].mask >>> d) & 1) && (s[2].mask & dm))
      && colOK([s[0], s[1]], s[2]);
    const g9 = geoSafe([...ptsOf(0, s[0]), ...ptsOf(1, s[1]), ...ptsOf(2, s[2])]);
    if (v1 && v2) acc9++;
    if (g9) safe9++;
    if ((v1 && v2) !== g9) {
      mism++;
      if (mism <= 3) console.error('MISMATCH9', s.map(x => x.mask));
    }
    if (A >= 4) {
      const bad3 = badMask(0, s[0], 1, s[1])[3] | badMask(0, s[0], 2, s[2])[3] | badMask(1, s[1], 2, s[2])[3];
      const fp3 = [...fpList(0, s[0], 1, s[1], 3), ...fpList(0, s[0], 2, s[2], 3), ...fpList(1, s[1], 2, s[2], 3)];
      const v3 = !(s[3].dmLo & (s[0].dmLo | s[1].dmLo | s[2].dmLo)) && !(s[3].dmHi & (s[0].dmHi | s[1].dmHi | s[2].dmHi))
        && !(s[3].mask & bad3)
        && !fp3.some(([d, dm]) => ((s[3].mask >>> d) & 1) && (s[3].mask & dm))
        && colOK([s[0], s[1], s[2]], s[3])
        && check1111([s[0], s[1], s[2]], s[3]);
      const g12 = geoSafe([...ptsOf(0, s[0]), ...ptsOf(1, s[1]), ...ptsOf(2, s[2]), ...ptsOf(3, s[3])]);
      if (v1 && v2 && v3) acc12++;
      if (g12) safe12++;
      if ((v1 && v2 && v3) !== g12) {
        mism++;
        if (mism <= 6) console.error('MISMATCH12', s.map(x => x.mask));
      }
    }
  }
  // accepted-walk: prefixes on real search paths must be geometrically safe
  let walks = 0, walkComplete = 0;
  for (let wI = 0; wI < 300; wI++) {
    const s0 = subByMask.get(reps[Math.floor(rnd() * reps.length)]);
    let s1 = null;
    for (let t = 0; t < 300; t++) { const c = subs[Math.floor(rnd() * subs.length)]; if (!(c.dmLo & s0.dmLo) && !(c.dmHi & s0.dmHi)) { s1 = c; break; } }
    if (!s1) continue;
    if (!geoSafe([...ptsOf(0, s0), ...ptsOf(1, s1)])) { mism++; console.error('WALK UNSAFE 2'); break; }
    let s2 = null;
    for (let t = 0; t < 600; t++) {
      const c = subs[Math.floor(rnd() * subs.length)];
      if ((c.dmLo & (s0.dmLo | s1.dmLo)) || (c.dmHi & (s0.dmHi | s1.dmHi))) continue;
      if (c.mask & badMask(0, s0, 1, s1)[2]) continue;
      if (fpList(0, s0, 1, s1, 2).some(([d, dm]) => ((c.mask >>> d) & 1) && (c.mask & dm))) continue;
      if (!colOK([s0, s1], c)) continue;
      s2 = c; break;
    }
    if (!s2) continue;
    walks++;
    if (!geoSafe([...ptsOf(0, s0), ...ptsOf(1, s1), ...ptsOf(2, s2)])) { mism++; console.error('WALK UNSAFE 9'); break; }
    if (A >= 4) {
      let s3 = null;
      for (let t = 0; t < 2000; t++) {
        const c = subs[Math.floor(rnd() * subs.length)];
        if ((c.dmLo & (s0.dmLo | s1.dmLo | s2.dmLo)) || (c.dmHi & (s0.dmHi | s1.dmHi | s2.dmHi))) continue;
        const bad3 = badMask(0, s0, 1, s1)[3] | badMask(0, s0, 2, s2)[3] | badMask(1, s1, 2, s2)[3];
        if (c.mask & bad3) continue;
        const fp3 = [...fpList(0, s0, 1, s1, 3), ...fpList(0, s0, 2, s2, 3), ...fpList(1, s1, 2, s2, 3)];
        if (fp3.some(([d, dm]) => ((c.mask >>> d) & 1) && (c.mask & dm))) continue;
        if (!colOK([s0, s1, s2], c)) continue;
        if (!check1111([s0, s1, s2], c)) continue;
        s3 = c; break;
      }
      if (s3) {
        walkComplete++;
        if (!geoSafe([...ptsOf(0, s0), ...ptsOf(1, s1), ...ptsOf(2, s2), ...ptsOf(3, s3)])) { mism++; console.error('WALK UNSAFE 12'); }
      }
    }
  }
  // structured exhaustive check on real search paths
  let spairs = 0, s2acc = 0, s2rejGeo = 0, s3acc = 0, s3rejGeo = 0, sOver = 0, sUnder = 0;
  const v2of = (s0, s1, s2) => !(s2.dmLo & (s0.dmLo | s1.dmLo)) && !(s2.dmHi & (s0.dmHi | s1.dmHi))
    && !(s2.mask & badMask(0, s0, 1, s1)[2])
    && !fpList(0, s0, 1, s1, 2).some(([d, dm]) => ((s2.mask >>> d) & 1) && (s2.mask & dm))
    && colOK([s0, s1], s2);
  for (let repI = 0; repI < Math.min(reps.length, 8); repI++) {
    const s0 = subByMask.get(reps[repI]);
    const s1s = subs.filter(c => !(c.dmLo & s0.dmLo) && !(c.dmHi & s0.dmHi));
    const step = Math.max(1, Math.floor(s1s.length / 6));
    for (let i1 = 0; i1 < s1s.length; i1 += step) {
      const s1 = s1s[i1]; spairs++;
      const acc2 = [];
      for (const s2 of subs) {
        const v2 = v2of(s0, s1, s2);
        const pts9 = [...ptsOf(0, s0), ...ptsOf(1, s1), ...ptsOf(2, s2)];
        if (v2) { s2acc++; if (!geoSafe(pts9)) sUnder++; acc2.push(s2); }
        else if (rnd() < 0.03) { s2rejGeo++; if (geoSafe(pts9)) sOver++; }
      }
      if (A >= 4) {
        for (const s2 of acc2.slice(0, 3)) {
          const bad3 = badMask(0, s0, 1, s1)[3] | badMask(0, s0, 2, s2)[3] | badMask(1, s1, 2, s2)[3];
          const fp3 = [...fpList(0, s0, 1, s1, 3), ...fpList(0, s0, 2, s2, 3), ...fpList(1, s1, 2, s2, 3)];
          for (const s3 of subs) {
            const v3 = !(s3.dmLo & (s0.dmLo | s1.dmLo | s2.dmLo)) && !(s3.dmHi & (s0.dmHi | s1.dmHi | s2.dmHi))
              && !(s3.mask & bad3)
              && !fp3.some(([d, dm]) => ((s3.mask >>> d) & 1) && (s3.mask & dm))
              && colOK([s0, s1, s2], s3)
              && check1111([s0, s1, s2], s3);
            const pts12 = [...ptsOf(0, s0), ...ptsOf(1, s1), ...ptsOf(2, s2), ...ptsOf(3, s3)];
            if (v3) { s3acc++; if (!geoSafe(pts12)) sUnder++; }
            else if (rnd() < 0.02) { s3rejGeo++; if (geoSafe(pts12)) sOver++; }
          }
        }
      }
    }
  }
  // hardcoded positive control: (3,4,4) 9-witness relabeled (x,y,z)->(z,y,x),
  // z-slices exactly 3 each; must be filter-accepted AND geometrically safe.
  if (A === 4) {
    const wm = [67, 10256, 8328];
    const ws = wm.map(m => subByMask.get(m));
    if (ws.some(w => !ws)) console.error('POSCTRL: mask not in subs!');
    else {
      const pv = ws[0] && ws[1] && ws[2] && v2of(ws[0], ws[1], ws[2]);
      const pg = geoSafe([...ptsOf(0, ws[0]), ...ptsOf(1, ws[1]), ...ptsOf(2, ws[2])]);
      console.log(JSON.stringify({ posCtrl: { filterAccept: !!pv, geoSafe: pg } }));
      if (!!pv !== pg || !pv) mism++;
    }
  }
  mism += sOver + sUnder;
  console.log(JSON.stringify({ structured: { spairs, s2acc, s2rejGeo, s3acc, s3rejGeo, overPrune: sOver, underPrune: sUnder } }));
  console.log(JSON.stringify({ trials: TRI, mismatches: mism, filterAccept9: acc9, geoSafe9: safe9, filterAccept12: acc12, geoSafe12: safe12, walks, walkComplete }));
  process.exit(mism ? 1 : 0);
}

