// Impl B (Node): coplanar-4 game, cross-product coplanarity, x-major order.
// Modes: full | count | cap T. Bitmask fix: POW Float64Array (2^j arithmetic).
'use strict';
const fs = require('fs');

function build(a, b, c, zorder) {
  const pts = [];
  if (zorder) { for (let z = 0; z < c; z++) for (let y = 0; y < b; y++) for (let x = 0; x < a; x++) pts.push([x, y, z]); }
  else { for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) for (let z = 0; z < c; z++) pts.push([x, y, z]); }
  const n = pts.length;
  const forb = [];
  const sub = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
  const cross = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
  const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) {
    const u = sub(pts[j], pts[i]);
    for (let k = j+1; k < n; k++) {
      const v = sub(pts[k], pts[i]);
      const w = cross(u, v);
      if (w[0]===0 && w[1]===0 && w[2]===0) {
        // i,j,k collinear: any 4th point is coplanar with them (plane through line + point).
        for (let l = k+1; l < n; l++) forb.push([i, j, k, l]);
        continue;
      }
      for (let l = k+1; l < n; l++) {
        if (dot(w, sub(pts[l], pts[i])) === 0) forb.push([i, j, k, l]);
      }
    }
  }
  const fsc = Array.from({length: n}, () => []);
  forb.forEach((f, fid) => f.forEach(p => fsc[p].push(fid)));
  return {pts, n, forb, fsc};
}

function solveFull(a, b, c) {
  const {pts, n, forb, fsc} = build(a, b, c, false);
  const POW = new Float64Array(n + 1);
  for (let i = 0; i <= n; i++) POW[i] = Math.pow(2, i);
  const cnt = new Int32Array(forb.length);
  const blocked = new Int32Array(n);
  const S = new Uint8Array(n);
  const memo = new Map();
  const counts = {}, maximal = {};
  function addStone(i) {
    S[i] = 1;
    for (const fid of fsc[i]) {
      const c2 = ++cnt[fid];
      if (c2 === 3) { for (const p of forb[fid]) if (!S[p]) { blocked[p]++; break; } }
    }
  }
  function removeStone(i) {
    for (const fid of fsc[i]) {
      if (cnt[fid] === 3) { for (const p of forb[fid]) if (!S[p]) { blocked[p]--; break; } }
      cnt[fid]--;
    }
    S[i] = 0;
  }
  function mex(v) { const s = new Set(v); let i = 0; while (s.has(i)) i++; return i; }
  function gh(mask, size) {
    let m = memo.get(mask); if (m !== undefined) return m;
    const ext = [];
    for (let j = 0; j < n; j++) if (!S[j] && !blocked[j]) ext.push(j);
    counts[size] = (counts[size] || 0) + 1;
    if (ext.length === 0) { maximal[size] = (maximal[size] || 0) + 1; const r = 1; memo.set(mask, r); return r; }
    const gs = [], hs = [];
    for (const j of ext) {
      addStone(j);
      const r = gh(mask + POW[j], size + 1);
      removeStone(j);
      gs.push(r & 15); hs.push(r >> 4);
    }
    const res = mex(gs) | (mex(hs) << 4);
    memo.set(mask, res);
    return res;
  }
  const r0 = gh(0, 0);
  const g0 = r0 & 15, h0 = r0 >> 4;
  const first = {};
  for (let j = 0; j < n; j++) {
    addStone(j);
    const r = gh(POW[j], 1);
    removeStone(j);
    const key = pts[j].join(',');
    first[key] = [r & 15, r >> 4];
  }
  return {a, b, c, n, forb: forb.length, counts, maximal, g_empty: g0, h_empty: h0, first};
}

function solveCount(a, b, c) {
  const {pts, n, forb, fsc} = build(a, b, c, false);
  const cnt = new Int32Array(forb.length);
  const blocked = new Int32Array(n);
  const S = new Uint8Array(n);
  const counts = {}, maximal = {};
  function addStone(i) {
    S[i] = 1;
    for (const fid of fsc[i]) { const c2 = ++cnt[fid]; if (c2 === 3) { for (const p of forb[fid]) if (!S[p]) { blocked[p]++; break; } } }
  }
  function removeStone(i) {
    for (const fid of fsc[i]) { if (cnt[fid] === 3) { for (const p of forb[fid]) if (!S[p]) { blocked[p]--; break; } } cnt[fid]--; }
    S[i] = 0;
  }
  function dfs(last, size) {
    counts[size] = (counts[size] || 0) + 1;
    let anySafe = false;
    for (let j = 0; j < n; j++) if (!S[j] && !blocked[j]) { anySafe = true; break; }
    if (!anySafe) maximal[size] = (maximal[size] || 0) + 1;
    for (let j = last + 1; j < n; j++) {
      if (!S[j] && !blocked[j]) { addStone(j); dfs(j, size + 1); removeStone(j); }
    }
  }
  dfs(-1, 0);
  return {a, b, c, n, forb: forb.length, counts, maximal};
}

function capSearch(a, b, c, T) {
  // Does a safe config of exactly T stones exist? Slice capacity <= 3 per axis,
  // no 3 collinear, no 4 coplanar. Witness re-verified geometrically.
  const {pts, n, forb, fsc} = build(a, b, c, false);
  const xs = new Int32Array(a), ys = new Int32Array(b), zs = new Int32Array(c);
  // collinear triples
  const collTriples = [];
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
    const p = pts[i], q = pts[j], r = pts[k];
    const u = [q[0]-p[0], q[1]-p[1], q[2]-p[2]];
    const v = [r[0]-p[0], r[1]-p[1], r[2]-p[2]];
    if (u[0]*v[1]===u[1]*v[0] && u[0]*v[2]===u[2]*v[0] && u[1]*v[2]===u[2]*v[1]) collTriples.push([i,j,k]);
  }
  const ctOf = Array.from({length: n}, () => []);
  collTriples.forEach((t, tid) => t.forEach(p => ctOf[p].push(tid)));
  const ctCnt = new Int32Array(collTriples.length);
  const cnt = new Int32Array(forb.length);
  const S = new Uint8Array(n);
  let witness = null, nodes = 0;
  function addStone(i) {
    S[i] = 1;
    xs[pts[i][0]]++; ys[pts[i][1]]++; zs[pts[i][2]]++;
    for (const tid of ctOf[i]) ctCnt[tid]++;
    for (const fid of fsc[i]) cnt[fid]++;
  }
  function removeStone(i) {
    S[i] = 0;
    xs[pts[i][0]]--; ys[pts[i][1]]--; zs[pts[i][2]]--;
    for (const tid of ctOf[i]) ctCnt[tid]--;
    for (const fid of fsc[i]) cnt[fid]--;
  }
  function canPlace(i) {
    if (S[i]) return false;
    if (xs[pts[i][0]] >= 3 || ys[pts[i][1]] >= 3 || zs[pts[i][2]] >= 3) return false;
    for (const tid of ctOf[i]) if (ctCnt[tid] >= 2) return false;
    for (const fid of fsc[i]) if (cnt[fid] >= 3) return false;
    return true;
  }
  function verifyGeom(sel) {
    // independent check: all C(k,4) coplanar + C(k,3) collinear, direct
    for (let i = 0; i < sel.length; i++) for (let j = i+1; j < sel.length; j++) for (let k = j+1; k < sel.length; k++) {
      const p = pts[sel[i]], q = pts[sel[j]], r = pts[sel[k]];
      const u = [q[0]-p[0], q[1]-p[1], q[2]-p[2]], v = [r[0]-p[0], r[1]-p[1], r[2]-p[2]];
      if (u[0]*v[1]===u[1]*v[0] && u[0]*v[2]===u[2]*v[0] && u[1]*v[2]===u[2]*v[1]) return 'COLLINEAR';
    }
    for (let i = 0; i < sel.length; i++) for (let j = i+1; j < sel.length; j++) for (let k = j+1; k < sel.length; k++) for (let l = k+1; l < sel.length; l++) {
      const p = pts[sel[i]], q = pts[sel[j]], r = pts[sel[k]], s = pts[sel[l]];
      const u = [q[0]-p[0], q[1]-p[1], q[2]-p[2]], v = [r[0]-p[0], r[1]-p[1], r[2]-p[2]], w = [s[0]-p[0], s[1]-p[1], s[2]-p[2]];
      const cr = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
      if (cr[0]*w[0]+cr[1]*w[1]+cr[2]*w[2] === 0) return 'COPLANAR';
    }
    return 'OK';
  }
  function freeCap() {
    let f = 0;
    for (let x = 0; x < a; x++) f += Math.max(0, 3 - xs[x]);
    return f;
  }
  function dfs(last, placed) {
    if (witness) return;
    nodes++;
    if (placed === T) { witness = sel.slice(); return; }
    if (freeCap() < T - placed) return;
    for (let j = last + 1; j < n; j++) {
      if (n - j < T - placed) break;
      if (canPlace(j)) {
        sel.push(j); addStone(j);
        dfs(j, placed + 1);
        removeStone(j); sel.pop();
        if (witness) return;
      }
    }
  }
  const sel = [];
  dfs(-1, 0);
  if (witness) {
    const verdict = verifyGeom(witness);
    return {a, b, c, T, found: true, nodes, witness: witness.map(i => pts[i].join(',')), verify: verdict};
  }
  return {a, b, c, T, found: false, nodes};
}

const [a, b, c] = [parseInt(process.argv[2]), parseInt(process.argv[3]), parseInt(process.argv[4])];
const mode = process.argv[5] || 'full';
const t0 = Date.now();
let out;
if (mode === 'full') out = solveFull(a, b, c);
else if (mode === 'count') out = solveCount(a, b, c);
else if (mode === 'cap') out = capSearch(a, b, c, parseInt(process.argv[6]));
out.wall_ms = Date.now() - t0;
console.log(JSON.stringify(out));

