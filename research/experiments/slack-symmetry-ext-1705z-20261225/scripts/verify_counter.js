#!/usr/bin/env node
// verify_counter.js — independent from-scratch verification of the K2569
// counterexamples found by census_slack_ext.js (2026-12-25 1705z session).
// Deliberately different implementation choices:
//   * reps enumerated by direct sqrt loop (not buckets)
//   * ncut5 / ndiagMin by binary search on candidate spans + sliding-window
//     feasibility (not combinatorial recursion with warm start)
//   * symmetry by direct enumeration of ALL lattice-preserving reflections
//     that could map the point set to itself (not w0 classification)
// Usage: node verify_counter.js <details.jsonl>   (verifies every record)
'use strict';
const fs = require('fs');

function repsOf(M) { // all signed (x,y), x^2+y^2=M, direct sqrt enumeration
  const out = [];
  const R = Math.floor(Math.sqrt(M));
  for (let x = -R; x <= R; x++) {
    const r2 = M - x * x;
    if (r2 < 0) continue;
    const y = Math.round(Math.sqrt(r2));
    if (y >= 0 && y * y === r2) { out.push([x, y]); if (y !== 0) out.push([x, -y]); }
  }
  return out;
}
function classOf(M, q0, w0) { // point set of the class with this w0
  const rho = [(q0 - w0[0]) % q0, (q0 - w0[1]) % q0];
  const pts = [];
  for (const [x, y] of repsOf(M)) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    if (kx !== rho[0] || ky !== rho[1]) continue;
    const px = (x + w0[0]) / q0, py = (y + w0[1]) / q0;
    if (!Number.isInteger(px) || !Number.isInteger(py)) throw new Error('non-lattice point');
    pts.push([px, py]);
  }
  return pts;
}
// feasibility: exists 5 points with u-range<=T and v-range<=T ?
// sliding window on u; inside window, sliding window on sorted v's.
function feasible5(uv, T) {
  const s = uv.slice().sort((a, b) => a[0] - b[0]);
  const n = s.length;
  for (let i = 0; i + 4 < n; i++) {
    let j = i + 4;
    while (j < n && s[j][0] - s[i][0] <= T) j++;
    // window = s[i..j-1]; check 5 v's within T
    const vs = [];
    for (let k = i; k < j; k++) vs.push(s[k][1]);
    vs.sort((a, b) => a - b);
    for (let a = 0; a + 4 < vs.length; a++) {
      if (vs[a + 4] - vs[a] <= T) return true;
    }
  }
  return false;
}
function ndiagMinBS(pts) { // exact min over 5-subsets, binary search on candidates
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  if (pts.length < 5) return Infinity;
  if (pts.length === 5) return Math.max(uvMaxRange(uv, 0), uvMaxRange(uv, 1));
  const cand = new Set();
  for (const k of [0, 1]) {
    const vals = uv.map(p => p[k]).sort((a, b) => a - b);
    for (let i = 0; i < vals.length; i++) for (let j = i + 1; j < vals.length; j++) cand.add(vals[j] - vals[i]);
  }
  const sorted = [...cand].sort((a, b) => a - b);
  let lo = 0, hi = sorted.length - 1;
  while (lo < hi) { const mid = (lo + hi) >> 1; if (feasible5(uv, sorted[mid])) hi = mid; else lo = mid + 1; }
  return sorted[lo];
}
function uvMaxRange(uv, k) { let mn = Infinity, mx = -Infinity; for (const p of uv) { if (p[k] < mn) mn = p[k]; if (p[k] > mx) mx = p[k]; } return mx - mn; }
function ncut5BS(pts) { // min over 5-subsets of max(xrange,yrange)+1, same style
  if (pts.length < 5) return Infinity;
  if (pts.length === 5) return Math.max(uvMaxRange(pts, 0), uvMaxRange(pts, 1)) + 1;
  const cand = new Set();
  for (const k of [0, 1]) {
    const vals = pts.map(p => p[k]).sort((a, b) => a - b);
    for (let i = 0; i < vals.length; i++) for (let j = i + 1; j < vals.length; j++) cand.add(vals[j] - vals[i]);
  }
  const sorted = [...cand].sort((a, b) => a - b);
  let lo = 0, hi = sorted.length - 1;
  while (lo < hi) { const mid = (lo + hi) >> 1; if (feasible5xy(pts, sorted[mid])) hi = mid; else lo = mid + 1; }
  return sorted[lo] + 1;
}
function feasible5xy(pts, T) {
  const s = pts.slice().sort((a, b) => a[0] - b[0]);
  const n = s.length;
  for (let i = 0; i + 4 < n; i++) {
    let j = i + 4;
    while (j < n && s[j][0] - s[i][0] <= T) j++;
    const vs = [];
    for (let k = i; k < j; k++) vs.push(s[k][1]);
    vs.sort((a, b) => a - b);
    for (let a = 0; a + 4 < vs.length; a++) if (vs[a + 4] - vs[a] <= T) return true;
  }
  return false;
}
// all lattice-preserving reflections that fix the center (cx,cy) —
// vertical x=c (2c integer), horizontal y=c, diagonal x-y=c (c integer),
// anti-diagonal x+y=c. Returns list of names fixed.
function latticeRefls(cx, cy) {
  const out = [];
  if (2 * cx === Math.round(2 * cx)) out.push('vert');
  if (2 * cy === Math.round(2 * cy)) out.push('horiz');
  if (cx - cy === Math.round(cx - cy)) out.push('diag');
  if (cx + cy === Math.round(cx + cy)) out.push('antidiag');
  return out;
}
function applyRefl(name, x, y) {
  if (name === 'vert') return [2 * 0 - x, y]; // center line x=0 (cx=0 for type c)
  if (name === 'horiz') return [x, -y];
  if (name === 'diag') return [y, x];
  if (name === 'antidiag') return [1 - y, 1 - x];
  throw new Error(name);
}
// generic: any reflection preserving Z^2 is one of x->k-x, y->k-y, (x,y)->(y+k,x-k), (x,y)->(k-y,k-x) for integer k.
// a set symmetry must fix the circumcenter; enumerate all k near center.
function hasAnyLatticeReflSym(pts) {
  const n = pts.length;
  // circumcenter of pts (they are concyclic); compute from first 3 distinct non-collinear
  let cx = null, cy = null;
  outer: for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    const [x1, y1] = pts[i], [x2, y2] = pts[j], [x3, y3] = pts[k];
    const d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2));
    if (d === 0) continue;
    cx = ((x1 * x1 + y1 * y1) * (y2 - y3) + (x2 * x2 + y2 * y2) * (y3 - y1) + (x3 * x3 + y3 * y3) * (y1 - y2)) / d;
    cy = ((x1 * x1 + y1 * y1) * (x3 - x2) + (x2 * x2 + y2 * y2) * (x1 - x3) + (x3 * x3 + y3 * y3) * (x2 - x1)) / d;
    break outer;
  }
  if (cx === null) return { sym: false, why: 'degenerate' };
  const set = new Set(pts.map(p => p[0] + ':' + p[1]));
  const isSym = (f) => pts.every(p => { const q = f(p[0], p[1]); return set.has(q[0] + ':' + q[1]); });
  const refls = [];
  // vertical family x -> k - x, k integer, must fix center: k = 2cx
  if (Number.isInteger(2 * cx)) refls.push(['vert:x=' + (2 * cx) / 2, (x, y) => [2 * cx - x, y]]);
  if (Number.isInteger(2 * cy)) refls.push(['horiz:y=' + (2 * cy) / 2, (x, y) => [x, 2 * cy - y]]);
  if (Number.isInteger(cx - cy)) { const c = cx - cy; refls.push(['diag', (x, y) => [y + c, x - c]]); }
  if (Number.isInteger(cx + cy)) { const c = cx + cy; refls.push(['antidiag', (x, y) => [c - y, c - x]]); }
  for (const [name, f] of refls) if (isSym(f)) return { sym: true, why: name, center: [cx, cy] };
  return { sym: false, why: 'no lattice reflection fixes center+set', center: [cx, cy] };
}

function main() {
  const file = process.argv[2];
  const recs = fs.readFileSync(file, 'utf8').trim().split('\n').map(JSON.parse);
  const onlyAsymLE4 = process.argv[3] === 'asym';
  let pass = 0, fail = 0;
  const out = [];
  for (const r of recs) {
    if (onlyAsymLE4 && (r.sym || r.s > 4)) continue;
    const pts = classOf(r.M, r.q0, r.w0);
    const size = pts.length;
    const n = ncut5BS(pts);
    const nd = ndiagMinBS(pts);
    const s = 2 * n - 4 - nd;
    const symCheck = hasAnyLatticeReflSym(pts);
    const ok = size === r.size && n === r.n && nd === r.nd && s === r.s && (r.sym ? symCheck.sym : !symCheck.sym);
    if (!ok) {
      fail++;
      console.log('FAIL', JSON.stringify({ M: r.M, q0: r.q0, w0: r.w0, census: { size: r.size, n: r.n, nd: r.nd, s: r.s, sym: r.sym }, indep: { size, n, nd, s, sym: symCheck.sym, why: symCheck.why } }));
    } else pass++;
    out.push({ M: r.M, q0: r.q0, w0: r.w0, size, n, nd, s, sym: symCheck.sym, symWhy: symCheck.why, center: symCheck.center });
  }
  fs.writeFileSync(__dirname + '/../outputs/verify-counter.jsonl', out.map(o => JSON.stringify(o)).join('\n') + '\n');
  console.log('verified ' + (pass + fail) + ' records: PASS=' + pass + ' FAIL=' + fail);
}
main();
