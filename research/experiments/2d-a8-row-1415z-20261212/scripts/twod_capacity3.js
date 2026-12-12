// twod_capacity3.js — v3 of the 2D capacity engine. IDENTICAL to v2 except
// bitOf: v2 used [1 << (i & 31), ...] so points i and i+32 shared the word0
// bit — trigger masks could FALSE-FIRE (e.g. trigger {2,22,34} fires when only
// {22,34} chosen, because point 34 supplies word0 bit 2). False fires only
// over-prune the DFS, so SAT witnesses were still valid (independently
// verified), but UNSAT results on n>=33 boards were UNSOUND. v3: disjoint
// words (i<32 -> word0 only, i>=32 -> word1 only). Discovered by the colfull2
// calibration contradiction (colfull2 UNSAT vs colfull SAT on (5,12)).
// — exact 2D capacity, q=4 curve game, a x b grid.
// (v2 lineage: two-word masks fixing the 32-bit shift wrap
// that invalidated the n>=32 run of v1; v3 fixes the word0 aliasing.)
// Method identical otherwise: forbidden-quad precompute (collinear cross test +
// concyclic 4x4 determinant), DFS with incremental trigger check, B&B.
// Witnesses verified with BOTH ablib 3D predicates at z=0.
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function pts2d(a, b) {
  const p = [];
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) p.push([x, y]);
  return p;
}
function collinear4(p1, p2, p3, p4) {
  const ux = p2[0]-p1[0], uy = p2[1]-p1[1];
  const c = (q) => ux * (q[1]-p1[1]) - uy * (q[0]-p1[0]);
  return c(p3) === 0 && c(p4) === 0;
}
function concyclicDet(p1, p2, p3, p4) {
  const rows = [p1, p2, p3, p4].map(p => [p[0]*p[0] + p[1]*p[1], p[0], p[1], 1]);
  const minor = (r, c) => {
    const m = [];
    for (let i = 0; i < 4; i++) { if (i === r) continue; const row = []; for (let j = 0; j < 4; j++) { if (j === c) continue; row.push(rows[i][j]); } m.push(row); }
    return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
  };
  return (minor(0,3) - minor(1,3) + minor(2,3) - minor(3,3)) === 0;
}
function genQuads2d(a, b) {
  const P = pts2d(a, b), n = P.length;
  const quads = [];
  let nCol = 0, nCirc = 0;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
    if (collinear4(P[i], P[j], P[k], P[l])) { quads.push([i, j, k, l]); nCol++; continue; }
    if (concyclicDet(P[i], P[j], P[k], P[l])) { quads.push([i, j, k, l]); nCirc++; }
  }
  return { P, quads, nCol, nCirc };
}
const bitOf = (i) => i < 32 ? [1 << i, 0] : [0, 1 << (i - 32)];
function buildTriggers(n, quads) {
  const trig = Array.from({ length: n }, () => []);
  for (const [i, j, k, l] of quads) {
    const b0 = bitOf(i), b1 = bitOf(j), b2 = bitOf(k);
    trig[l].push([b0[0] | b1[0] | b2[0], b0[1] | b1[1] | b2[1]]);
  }
  return trig;
}
function searchT(n, trig, T, deadlineMs) {
  let nodes = 0, witness = null;
  const cur = [];
  function dfs(i, count, m0, m1) {
    if (witness) return;
    if (count >= T) { witness = cur.slice(); return; }
    if (i >= n) return;
    nodes++;
    if ((nodes & 0xFFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    if (count + (n - i) < T) return;
    let ok = true;
    for (const [t0, t1] of trig[i]) if ((t0 & m0) === t0 && (t1 & m1) === t1) { ok = false; break; }
    if (ok) {
      const b = bitOf(i);
      cur.push(i);
      dfs(i + 1, count + 1, m0 | b[0], m1 | b[1]);
      cur.pop();
      if (witness) return;
    }
    dfs(i + 1, count, m0, m1);
  }
  try { dfs(0, 0, 0, 0); } catch (e) { if (e.message !== 'TIMEOUT') throw e; return { status: 'TIMEOUT', nodes }; }
  return witness ? { status: 'SAT', witness, nodes } : { status: 'UNSAT', nodes };
}
function verify3d(a, b, idxs) {
  const P = pts2d(a, b);
  const W = idxs.map(i => [P[i][0], P[i][1], 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++) {
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  }
  return true;
}
function capacity2d(a, b, deadlineMs, startT, order) {
  const { P, quads, nCol, nCirc } = genQuads2d(a, b);
  const n0 = P.length;
  // optional reordering: order = permutation array, new index -> old index
  let P2 = P, quads2 = quads;
  if (order) {
    P2 = order.map(i => P[i]);
    // remap quads to new indices
    const newPos = new Array(n0); order.forEach((old, neu) => { newPos[old] = neu; });
    quads2 = quads.map(q => q.map(old => newPos[old]).sort((x, y) => x - y));
  }
  const n = P2.length;
  const trig = buildTriggers(n, quads2);
  const results = { a, b, n, nCol, nCirc, levels: [], reordered: !!order };
  let T = startT !== undefined ? startT : n;
  while (T >= 0) {
    const t0 = Date.now();
    const r = searchT(n, trig, T, deadlineMs);
    const rec = { T, status: r.status, nodes: r.nodes, ms: Date.now() - t0 };
    if (r.status === 'SAT') {
      rec.witness = r.witness; // new-index order
      rec.witnessOrig = order ? r.witness.map(nu => order[nu]) : r.witness;
      rec.verified3d = verify3d(a, b, rec.witnessOrig);
      results.levels.push(rec);
      results.capacity = T;
      break;
    } else if (r.status === 'TIMEOUT') { results.levels.push(rec); break; }
    results.levels.push(rec);
    T--;
  }
  return results;
}
if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 120);
  const out = process.argv[5];
  const mode = process.argv[6] || 'normal'; // 'deg' = degree-descending point order
  let order = null;
  if (mode === 'deg') {
    const { P, quads } = genQuads2d(a, b);
    const deg = new Array(P.length).fill(0);
    for (const q of quads) for (const i of q) deg[i]++;
    order = deg.map((_, i) => i).sort((x, y) => deg[y] - deg[x]);
  }
  const startT = 3 * Math.min(a, b);
  const res = capacity2d(a, b, Date.now() + maxsec * 1000, startT, order);
  console.log(`(${a},${b})[${mode}]: n=${res.n} quads=${res.nCol + res.nCirc} capacity=${res.capacity} levels=` +
    res.levels.map(l => `${l.T}:${l.status}(${l.nodes}n)`).join(' '));
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { capacity2d, genQuads2d };
