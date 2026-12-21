// colprof4.js — profile-structured COMPLETE search for arbitrary T on the
// a x b 2D grid (q=4 curve game), with Lemma S sum pruning.
//
// Answers: does a valid T-point set exist? (complete: every column-size
// profile is explored implicitly by letting each column take any subset of
// size 0..min(3,b); capacity bound k<=min(3,b) is Lemma R + column height).
// Prunes:
//   (R2) placed + remaining capacity < T
//   (S)  pair sums distinct, in [1,2b-3]; needed-sums lookahead:
//        r further points in c columns need >= minPairs(r,c) fresh sums,
//        minPairs(r,c) = 0 (r<=c), r-c (c<r<=2c), 2r-3c (r>2c).
//   (G)  v3 trigger masks (identical machinery to colfull4/colfull3).
// SAT witnesses verified with both predicates.
'use strict';
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

// v3 bitOf, CORRECT disjoint words (see colfull4.js note: the published
// colfull3.js word0 component aliases points i and i+32; false UNSAT on
// n>32 boards. Caught by the (7,7)@14 positive control.)
const bitOf = (i) => i < 32 ? [1 << i, 0] : [0, 1 << (i - 32)];

function verify3d(a, b, idxs) {
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

function popcount32(x) { x -= (x >> 1) & 0x55555555; x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x + (x >> 4)) & 0x0f0f0f0f; return (x * 0x01010101) >> 24; }
function minPairs(r, c) { if (r <= c) return 0; if (r <= 2 * c) return r - c; return 2 * r - 3 * c; }

function colProf4(a, b, T, deadlineMs) {
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b;
  const trig = Array.from({ length: n }, () => []);
  for (const [i, j, k, l] of quads) {
    const bi = bitOf(i), bj = bitOf(j), bk = bitOf(k), bl = bitOf(l);
    trig[i].push([bj[0]|bk[0]|bl[0], bj[1]|bk[1]|bl[1]]);
    trig[j].push([bi[0]|bk[0]|bl[0], bi[1]|bk[1]|bl[1]]);
    trig[k].push([bi[0]|bj[0]|bl[0], bi[1]|bj[1]|bl[1]]);
    trig[l].push([bi[0]|bj[0]|bk[0], bi[1]|bj[1]|bk[1]]);
  }
  const kmax = Math.min(3, b);
  // subsets per column, grouped by size, with precomputed sum masks
  const subs = [];
  for (let x = 0; x < a; x++) {
    // bySize[0] must be a list CONTAINING the empty subset (the original
    // `[[]]` made it an empty list, so empty columns were never tried —
    // profiles with an empty column were silently missed).
    const bySize = [{ pts: [], sm: 0 }];
    for (let s = 1; s <= kmax; s++) {
      const lst = [];
      const rec = (start, acc) => {
        if (acc.length === s) {
          let sm = 0;
          for (let i = 0; i < s; i++) for (let j = i+1; j < s; j++) sm |= 1 << (acc[i] + acc[j] - 1);
          lst.push({ pts: acc.map(z => x * b + z), sm });
          return;
        }
        for (let z = start; z < b; z++) rec(z + 1, [...acc, z]);
      };
      rec(0, []);
      bySize.push(lst);
    }
    subs.push(bySize);
  }
  const fullMask = b >= 2 ? ((1 << (2*b - 3)) - 1) : 0;
  let nodes = 0, sumPruned = 0, checks = 0, witness = null;
  const cur = [];
  function okPoint(p, m0, m1) {
    const tl = trig[p];
    for (let i = 0; i < tl.length; i++) { checks++; const t = tl[i]; if ((t[0] & m0) === t[0] && (t[1] & m1) === t[1]) return false; }
    return true;
  }
  function dfs(x, placed, m0, m1, used) {
    if (witness !== null) return;
    if (placed === T) { witness = cur.slice(); return; }
    if (x === a) return;
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    const remCols = a - x, remPts = T - placed;
    if (remPts > remCols * kmax) return;
    if (popcount32(fullMask & ~used) < minPairs(remPts, remCols)) { sumPruned++; return; }
    const bySize = subs[x];
    for (let s = Math.min(kmax, remPts); s >= 0; s--) {
      if (remPts - s > (remCols - 1) * kmax) continue;
      const lst = bySize[s];
      for (let c = 0; c < lst.length; c++) {
        const { pts, sm } = lst[c];
        if (sm & used) { sumPruned++; continue; }
        let ok = true, mm0 = m0, mm1 = m1, pushed = 0;
        for (let pi = 0; pi < pts.length; pi++) {
          if (!okPoint(pts[pi], mm0, mm1)) { ok = false; break; }
          const bb = bitOf(pts[pi]); mm0 |= bb[0]; mm1 |= bb[1];
          cur.push(pts[pi]); pushed++;
        }
        if (ok) dfs(x + 1, placed + s, mm0, mm1, used | sm);
        for (let i = 0; i < pushed; i++) cur.pop();
        if (witness !== null) return;
      }
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, 0, 0, 0, 0); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T, status, nodes, sumPruned, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3], T = +process.argv[4];
  const maxsec = +(process.argv[5] || 280);
  const out = process.argv[6] || null;
  const res = colProf4(a, b, T, Date.now() + maxsec * 1000);
  console.log(`(${a},${b}) colprof4 T=${T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} checks=${res.checks} ms=${res.ms} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colProf4 };
