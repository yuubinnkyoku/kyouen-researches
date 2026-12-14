// extend_k23.js — constructive extension search for a k-point witness on an A×B grid
// from published smaller-box witnesses (embedded at the origin corner).
//
// Forbidden quad: 4 points on a common circle OR common line
//   <=> det[[x^2+y^2, x, y, 1]] (4 rows) = 0.  All-integer, exact in double
//   (entries <= 274 for A,B <= 16; 3x3 minors <= 6*274^3 ~ 1.2e8; |det4| < 2^53).
//
// Modes: 'new' = extra points only in cells outside the base box footprint;
//        'all' = extra points anywhere unoccupied on the A×B board.
// DFS over combinations with incremental pruning: a point p is admissible iff
// no triple of already-placed points forms a forbidden quad with p.
//
// Usage: node extend_k23.js <A> <B> <K> <mode> <perBaseBudgetMs> <outJson>
'use strict';
const fs = require('fs');
const path = require('path');

const A = parseInt(process.argv[2], 10);
const B = parseInt(process.argv[3], 10);
const K = parseInt(process.argv[4], 10);
const MODE = process.argv[5] || 'new';
const BUDGET = parseInt(process.argv[6] || '120000', 10);
const OUT = process.argv[7];

const W = '/home/user/kwork/planar-a9-0355z/bases';
const N = A * B;
const px = new Int32Array(N), py = new Int32Array(N), pw = new Int32Array(N);
for (let y = 0; y < B; y++) for (let x = 0; x < A; x++) {
  const id = x + A * y; px[id] = x; py[id] = y; pw[id] = x * x + y * y;
}
// 3x3 minors of the 4x4 det rows (i,j,k are row indices)
const dxy = (i, j, k) => px[i] * (py[j] - py[k]) - px[j] * (py[i] - py[k]) + px[k] * (py[i] - py[j]);
const dwy = (i, j, k) => pw[i] * (py[j] - py[k]) - pw[j] * (py[i] - py[k]) + pw[k] * (py[i] - py[j]);
const dwx = (i, j, k) => pw[i] * (px[j] - px[k]) - px[i] * (pw[j] - pw[k]) + pw[j] * px[k] - px[j] * pw[k];
const dwxy = (i, j, k) =>
  pw[i] * (px[j] * py[k] - px[k] * py[j])
  - px[i] * (pw[j] * py[k] - pw[j] * pw[k])
  + py[i] * (pw[j] * px[k] - px[j] * pw[k]);
function forbidden(i, j, k, l) {
  // det[[w,x,y,1]] rows i,j,k,l, expanded along row i (signs +,-,+,-)
  const d = pw[i] * dxy(j, k, l) - px[i] * dwy(j, k, l) + py[i] * dwx(j, k, l) - dwxy(j, k, l);
  return d === 0;
}
// --- self-tests (must pass before any search) ---
(function selfTest() {
  // unit square corners: circle x^2+y^2-x-y=0 -> forbidden. ids: (0,0)=0,(1,0)=1,(0,1)=A,(1,1)=A+1
  if (!forbidden(0, 1, A, A + 1)) throw new Error('selftest1: unit square must be forbidden');
  // collinear (0,0),(1,0),(2,0),(3,0) -> forbidden (needs A>=4)
  if (A >= 4 && !forbidden(0, 1, 2, 3)) throw new Error('selftest2: collinear must be forbidden');
  // (0,0),(1,0),(0,1),(2,3): no common circle/line -> allowed (needs A>=3,B>=4)
  if (A >= 3 && B >= 4 && forbidden(0, 1, A, 2 + A * 3)) throw new Error('selftest3: non-concyclic must be allowed');
})();

// --- bases ---
const BASES = [
  'wit_9x14_k22_s5.json',
  'wit_9x13_k21_s1.json',
  'wit_9x12_k20_s6.json',
  'wit_8x14_k21_s4.json',
  'wit_7x15_k20_s2.json',
  'wit_8x13_k20_ext.json',
  'wit_7x14_k20.json',
  'wit_7x15_k19_s12.json',
  'wit_7x14_k19_s1.json',
  'wit_7x14_k19_s2.json',
  'wit_7x13_k19_s4.json',
  'wit_8x12_k19_s2.json',
  'wit_7x15_k18_s3.json',
  'wit_6x13_k18_T.json',
  'wit_7x12_k18_s3.json',
  'wit_8x11_k18_s2.json',
  'wit_8x11_k18_ext.json',
  'wit_8x11_k18_s1_cross.json',
  'wit_6x12_k17_c1.json',
  'wit_6x12_k17_c2.json',
  'wit_7x11_k17_s2.json',
  'wit_8x10_k17_s1.json',
  'wit_8x10_k17_s2.json',
  'wit_8x10_k17_s3.json',
  'wit_8x10_k17_s4.json',
  'wit_8x9_k17_s2.json',
  'wit_6x11_k16_s1.json',
  'wit_7x10_k16_s1.json',
  'wit_6x9_k14_s1.json',
];

class Abort extends Error {}

function runBase(file) {
  const j = JSON.parse(fs.readFileSync(path.join(W, file), 'utf8'));
  const [ba, bb] = j.box; // planar box [ba, bb, 1]
  if (ba > A || bb > B) return { file, skip: 'box does not embed' };
  const base = j.witness.map(id => {
    const x = id % ba, y = Math.floor(id / ba);
    if (x >= A || y >= B) throw new Error('embed fail');
    return x + A * y;
  });
  if (new Set(base).size !== base.length) throw new Error('dup');
  const k0 = base.length;
  const need = K - k0;
  if (need < 0) return { file, skip: 'base too large' };
  const inBase = new Set(base);
  const cands = [];
  for (let id = 0; id < N; id++) {
    if (inBase.has(id)) continue;
    if (MODE === 'new') {
      const x = id % A, y = Math.floor(id / A);
      if (x < ba && y < bb) continue; // inside base box footprint
    }
    cands.push(id);
  }
  cands.sort((u, v) => u - v);
  const t0 = Date.now();
  let nodes = 0, aborted = false, witness = null;
  const S = base.slice();
  function safe(p) {
    const n = S.length;
    for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) {
      if (forbidden(S[a], S[b], S[c], p)) return false;
    }
    return true;
  }
  function dfs(needLeft, start) {
    if (needLeft === 0) { witness = S.slice(); return true; }
    for (let t = start; t <= cands.length - needLeft; t++) {
      if ((++nodes & 0xFFFF) === 0 && Date.now() - t0 > BUDGET) throw new Abort();
      const p = cands[t];
      if (!safe(p)) continue;
      S.push(p);
      const r = dfs(needLeft - 1, t + 1);
      S.pop();
      if (r) return true;
    }
    return false;
  }
  let found = false;
  try { found = dfs(need, 0); } catch (e) { if (e instanceof Abort) { aborted = true; } else throw e; }
  return { file, box: j.box, base_k: k0, need, mode: MODE, cands: cands.length,
           nodes, ms: Date.now() - t0, aborted, found,
           witness: witness ? witness.slice().sort((u, v) => u - v) : null };
}

const results = [];
for (const f of BASES) {
  const r = runBase(f);
  results.push(r);
  fs.writeFileSync(OUT, JSON.stringify({ target: [A, B], K, mode: MODE,
    selftest: 'pass', results }, null, 1));
  console.error(JSON.stringify(r).slice(0, 300));
}
console.log(JSON.stringify({ target: [A, B], K, mode: MODE, results }, null, 1));
