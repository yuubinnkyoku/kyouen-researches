// colfull4.js — column-full exhaustive search for T=3a on the a x b 2D grid
// (q=4 curve game), adding Lemma S sum pruning to colfull3.
//
// At T=3a every column holds exactly 3 points (pigeonhole; 4 in a column =
// 4 collinear), so per-column triple enumeration is COMPLETE for this level.
// New prune vs colfull3 (which timed out on (6,13)@18):
//   (S) all 3a pair sums must be distinct and lie in [1, 2b-3]
//       (Lemma S: 2+2 split <=> equal pair sums <=> concyclic; verified
//       equivalent to the engine quad lists in sumbound_verify.js).
//       Maintained as a bitset (bit s-1), so a triple is rejected in O(1)
//       when any of its 3 sums is already used.
//   (S2) lookahead: remaining columns need 3 fresh sums each.
// Geometry triggers identical to colfull3 (v3 disjoint words).
// UNSAT is complete (sum prune only removes branches that necessarily
// contain a forbidden quad); SAT witnesses verified with both predicates.
'use strict';
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

// v3 bitOf, CORRECT disjoint words (the published colfull3.js carries
// [1 << (i & 31), ...] in word0 — the very aliasing K2156 describes; points
// i and i+32 share word0 bit i, causing false trigger fires and UNSOUND
// UNSAT on n>32 boards. Caught by the (7,7)@14 positive control: colprof4
// with the aliased bitOf returned false UNSAT against the published witness.)
const bitOf = (i) => i < 32 ? [1 << i, 0] : [0, 1 << (i - 32)];

function verify3d(a, b, idxs) {
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

function popcount32(x) { x -= (x >> 1) & 0x55555555; x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x + (x >> 4)) & 0x0f0f0f0f; return (x * 0x01010101) >> 24; }

function colFull4(a, b, deadlineMs, seed) {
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
  // triples per column with precomputed sum masks (bit s-1, s in [1,2b-3])
  const triples = [];
  for (let x = 0; x < a; x++) {
    const t = [];
    for (let i = 0; i < b; i++) for (let j = i+1; j < b; j++) for (let k = j+1; k < b; k++) {
      const sm = (1 << (i + j - 1)) | (1 << (i + k - 1)) | (1 << (j + k - 1));
      t.push([x*b+i, x*b+j, x*b+k, sm]);
    }
    if (seed) { // deterministic shuffle for random-restart SAT hunting
      let s = seed * 2654435761 >>> 0;
      for (let i1 = t.length - 1; i1 > 0; i1--) {
        s = (1103515245 * s + 12345) >>> 0;
        const i2 = s % (i1 + 1);
        const tmp = t[i1]; t[i1] = t[i2]; t[i2] = tmp;
      }
    }
    triples.push(t);
  }
  const fullMask = b >= 2 ? ((1 << (2*b - 3)) - 1) << 0 : 0; // bits for sums 1..2b-3
  let nodes = 0, sumPruned = 0, checks = 0, witness = null;
  const cur = [];
  function okPoint(p, m0, m1) {
    const tl = trig[p];
    for (let i = 0; i < tl.length; i++) { checks++; const t = tl[i]; if ((t[0] & m0) === t[0] && (t[1] & m1) === t[1]) return false; }
    return true;
  }
  function dfs(x, m0, m1, used) {
    if (witness !== null) return;
    if (x === a) { witness = cur.slice(); return; }
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    // lookahead: each remaining column needs 3 fresh sums
    if (popcount32(fullMask & ~used) < 3 * (a - x)) { sumPruned++; return; }
    const tl = triples[x];
    for (let c = 0; c < tl.length; c++) {
      const [p, q, r, sm] = tl[c];
      if (sm & used) { sumPruned++; continue; }
      if (!okPoint(p, m0, m1)) continue;
      const bp = bitOf(p), m0p = m0 | bp[0], m1p = m1 | bp[1];
      if (!okPoint(q, m0p, m1p)) continue;
      const bq = bitOf(q), m0q = m0p | bq[0], m1q = m1p | bq[1];
      if (!okPoint(r, m0q, m1q)) continue;
      const br = bitOf(r);
      cur.push(p, q, r);
      dfs(x + 1, m0q | br[0], m1q | br[1], used | sm);
      cur.length -= 3;
      if (witness !== null) return;
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, 0, 0, 0); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T: 3*a, status, nodes, sumPruned, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc, seed: seed || 0 };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const seed = +(process.argv[6] || 0);
  const res = colFull4(a, b, Date.now() + maxsec * 1000, seed);
  console.log(`(${a},${b}) colfull4 T=${res.T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull4 };
