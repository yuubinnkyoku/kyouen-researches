'use strict';
// colfull2p.js — COMPLETE search for an all-2-points-per-column witness on
// the a x b 2D grid (q=4 curve game): does a valid set with EXACTLY 2 points
// in every column exist (T = 2a)? Uses the v5 sound multi-word trigger masks
// (ceil(n/32) disjoint words — see colfull5.js header for the n>64 word1
// wraparound aliasing bug this fixes) plus the Lemma S one-sum-per-column
// bitset (multi-word).
//
// REIMPLEMENTATION NOTE (2026-12-12 09:5xZ): the original colfull2p.js was
// lost in an execution-environment reset at 09:50Z after its a=1..9 results
// were published in the session log. This file is a faithful reimplementation
// mirroring colfull5.js structure exactly (pairs instead of triples, one
// pair-sum per column). Calibration: a=1..9 node counts MUST reproduce the
// published table 1, 1, 10, 53, 339, 2320, 15452, 102907, 748423 — verified
// in output/cf2p_repro_check.txt.
//
// UNSAT is complete for the all-2 PROFILE only (not for general T-point sets);
// SAT witnesses are verified with both ablib predicates (full C(n,4) scan).
// Usage: node colfull2p.js <a> <b> <maxsec> <out.json> [seed]
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function verify3d(a, b, idxs) {
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}
function popcount32(x) { x -= (x >> 1) & 0x55555555; x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x + (x >> 4)) & 0x0f0f0f0f; return (x * 0x01010101) >> 24; }

function colFull2p(a, b, deadlineMs, seed) {
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b;
  const W = Math.ceil(n / 32);            // trigger mask words
  const SW = Math.ceil((2 * b - 2) / 32); // sum bitset words (bits 0..2b-4 = sums 1..2b-3)
  const bitOf = (i) => { const w = new Array(W).fill(0); w[i >> 5] |= 1 << (i & 31); return w; };
  const trig = Array.from({ length: n }, () => []);
  for (const [i, j, k, l] of quads) {
    const bi = bitOf(i), bj = bitOf(j), bk = bitOf(k), bl = bitOf(l);
    const or3 = (x, y, z) => { const m = new Array(W); for (let t = 0; t < W; t++) m[t] = x[t] | y[t] | z[t]; return m; };
    trig[i].push(or3(bj, bk, bl));
    trig[j].push(or3(bi, bk, bl));
    trig[k].push(or3(bi, bj, bl));
    trig[l].push(or3(bi, bj, bk));
  }
  // pairs per column with precomputed single-sum masks (bit s-1)
  const pairs = [];
  for (let x = 0; x < a; x++) {
    const t = [];
    for (let i = 0; i < b; i++) for (let j = i+1; j < b; j++) {
      const sm = new Array(SW).fill(0);
      sm[(i + j - 1) >> 5] |= 1 << ((i + j - 1) & 31);
      t.push([x*b+i, x*b+j, sm]);
    }
    if (seed) { // deterministic shuffle for random-restart SAT hunting
      let s = seed * 2654435761 >>> 0;
      for (let i1 = t.length - 1; i1 > 0; i1--) {
        s = (1103515245 * s + 12345) >>> 0;
        const i2 = s % (i1 + 1);
        const tmp = t[i1]; t[i1] = t[i2]; t[i2] = tmp;
      }
    }
    pairs.push(t);
  }
  const sumAvailMask = [];
  for (let t = 0; t < SW; t++) {
    const lo = 32 * t + 1;
    const hi = Math.min(32 * t + 32, 2 * b - 3);
    let m = 0;
    for (let s = lo; s <= hi; s++) m |= 1 << ((s - 1) & 31);
    sumAvailMask.push(m);
  }
  const countFreeSums = (used) => { let c = 0; for (let t = 0; t < SW; t++) c += popcount32(sumAvailMask[t] & ~used[t]); return c; };
  let nodes = 0, sumPruned = 0, checks = 0, witness = null;
  const cur = [];
  const mAll = () => new Array(W).fill(0);
  function okPoint(p, m) {
    const tl = trig[p];
    for (let i = 0; i < tl.length; i++) {
      checks++;
      const t = tl[i];
      let fire = true;
      for (let w = 0; w < W; w++) if ((t[w] & m[w]) !== t[w]) { fire = false; break; }
      if (fire) return false;
    }
    return true;
  }
  function orInto(m, bits) { const r = m.slice(); for (let w = 0; w < W; w++) r[w] |= bits[w]; return r; }
  function dfs(x, m, used) {
    if (witness !== null) return;
    if (x === a) { witness = cur.slice(); return; }
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    if (countFreeSums(used) < 1 * (a - x)) { sumPruned++; return; }
    const pl = pairs[x];
    for (let c = 0; c < pl.length; c++) {
      const [p, q, sm] = pl[c];
      let conflict = false;
      for (let t = 0; t < SW; t++) if (sm[t] & used[t]) { conflict = true; break; }
      if (conflict) { sumPruned++; continue; }
      if (!okPoint(p, m)) continue;
      const bp = bitOf(p), mp = orInto(m, bp);
      if (!okPoint(q, mp)) continue;
      const bq = bitOf(q), mq = orInto(mp, bq);
      const used2 = used.slice();
      for (let t = 0; t < SW; t++) used2[t] |= sm[t];
      cur.push(p, q);
      dfs(x + 1, mq, used2);
      cur.length -= 2;
      if (witness !== null) return;
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, mAll(), new Array(SW).fill(0)); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T: 2*a, status, nodes, sumPruned, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc, seed: seed || 0, engine: 'colfull2p-v5masks', maskWords: W };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const seed = +(process.argv[6] || 0);
  const res = colFull2p(a, b, Date.now() + maxsec * 1000, seed);
  console.log(`(${a},${b}) colfull2p T=${res.T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull2p };
