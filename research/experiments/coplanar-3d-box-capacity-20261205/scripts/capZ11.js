// capZ.js -- independent exclusion check: z-major cell DFS for safe T-stone configs.
// Complete search (no symmetry breaking, no precomputed planes): every z-slice must
// hold exactly 3 stones when T = 3c; slice caps <=3 per axis; no 3 collinear; no 4
// coplanar (counters). Boundary pruning: a z-slice must be exactly full before the
// DFS advances; row/col margin bounds at slice transitions.
// Usage: node capZ.js a b c T   (z-slice fill pattern given as 4th arg, e.g. 3,3,3,2)
'use strict';
const [a, b, c, T] = [2, 3, 4, 5].map((_, i) => parseInt(process.argv[i + 2]));
const pat = (process.argv[6] || '3,3,3,3').split(',').map(Number);
const t0 = Date.now();
const pts = [];
for (let z = 0; z < c; z++) for (let y = 0; y < b; y++) for (let x = 0; x < a; x++) pts.push([x, y, z]);
const n = pts.length;
const sub = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const cross = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const forb = [];
for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) {
  const u = sub(pts[j], pts[i]);
  for (let k = j+1; k < n; k++) {
    const v = sub(pts[k], pts[i]);
    const w = cross(u, v);
    if (w[0] === 0 && w[1] === 0 && w[2] === 0) { for (let l = k+1; l < n; l++) forb.push([i, j, k, l]); continue; }
    for (let l = k+1; l < n; l++) if (dot(w, sub(pts[l], pts[i])) === 0) forb.push([i, j, k, l]);
  }
}
const fsc = Array.from({length: n}, () => []);
forb.forEach((f, fid) => f.forEach(p => fsc[p].push(fid)));
const collTriples = [];
for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
  const u = sub(pts[j], pts[i]), v = sub(pts[k], pts[i]);
  if (u[0]*v[1] === u[1]*v[0] && u[0]*v[2] === u[2]*v[0] && u[1]*v[2] === u[2]*v[1]) collTriples.push([i, j, k]);
}
const ctOf = Array.from({length: n}, () => []);
collTriples.forEach((t, tid) => t.forEach(p => ctOf[p].push(tid)));
const xs = new Int32Array(a), ys = new Int32Array(b), zs = new Int32Array(c);
const ctCnt = new Int32Array(collTriples.length);
const cnt = new Int32Array(forb.length);
const S = new Uint8Array(n);
let witness = null, nodes = 0;
function addStone(i) {
  S[i] = 1; xs[pts[i][0]]++; ys[pts[i][1]]++; zs[pts[i][2]]++;
  for (const tid of ctOf[i]) ctCnt[tid]++;
  for (const fid of fsc[i]) cnt[fid]++;
}
function removeStone(i) {
  S[i] = 0; xs[pts[i][0]]--; ys[pts[i][1]]--; zs[pts[i][2]]--;
  for (const tid of ctOf[i]) ctCnt[tid]--;
  for (const fid of fsc[i]) cnt[fid]--;
}
function canPlace(i) {
  const [x, y, z] = pts[i];
  if (S[i]) return false;
  if (xs[x] >= 3 || ys[y] >= 3 || zs[z] >= 3) return false;
  for (const tid of ctOf[i]) if (ctCnt[tid] >= 2) return false;
  for (const fid of fsc[i]) if (cnt[fid] >= 3) return false;
  return true;
}
const sel = [];
function dfs(last, placed) {
  if (witness) return;
  nodes++;
  if (placed === T) { witness = sel.slice(); return; }
  for (let j = last + 1; j < n; j++) {
    if (n - j < T - placed) break;
    const zj = pts[j][2];
    if (zj > 0 && zs[zj - 1] !== pat[zj - 1]) break; // previous z-slice must be exactly full (z-major order)
    if (zs[zj] >= pat[zj]) continue;
    if (!canPlace(j)) continue;
    // row/col margin bound at slice entry
    if (zj > 0 && pts[last][2] < zj) {
      let ok = true;
      const rem = c - zj; // slices zj..c-1 remaining
      for (let x = 0; x < a && ok; x++) if (3 - xs[x] > 2 * rem) ok = false;
      for (let y = 0; y < b && ok; y++) if (3 - ys[y] > 2 * rem) ok = false;
      if (!ok) break;
    }
    if (pts[last] === undefined ? false : false) {}
    sel.push(j); addStone(j);
    dfs(j, placed + 1);
    removeStone(j); sel.pop();
    if (witness) return;
  }
}
dfs(-1, 0);
function verifyGeom(sel2) {
  const W = sel2.map(i => pts[i]);
  for (let i = 0; i < W.length; i++) for (let j = i+1; j < W.length; j++) for (let k = j+1; k < W.length; k++) {
    const u = sub(W[j], W[i]), v = sub(W[k], W[i]);
    if (u[0]*v[1] === u[1]*v[0] && u[0]*v[2] === u[2]*v[0] && u[1]*v[2] === u[2]*v[1]) return 'COLLINEAR';
  }
  for (let i = 0; i < W.length; i++) for (let j = i+1; j < W.length; j++) for (let k = j+1; k < W.length; k++) for (let l = k+1; l < W.length; l++) {
    const u = sub(W[j], W[i]), v = sub(W[k], W[i]), w = sub(W[l], W[i]);
    const cr = cross(u, v);
    if ((cr[0] === 0 && cr[1] === 0 && cr[2] === 0) || dot(cr, w) === 0) return 'COPLANAR';
  }
  return 'OK';
}
const out = { a, b, c, T, found: !!witness, nodes };
if (witness) { out.witness = witness.map(i => pts[i].join(',')); out.verify = verifyGeom(witness); }
out.wall_ms = Date.now() - t0;
console.log(JSON.stringify(out));

