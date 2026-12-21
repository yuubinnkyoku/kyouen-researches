// colfull5.js — column-full exhaustive search for T=3a on the a x b 2D grid
// (q=4 curve game), with Lemma S sum pruning.
// v5 fix vs the published colfull4.js: arbitrary-width trigger bitmasks
// (ceil(n/32) DISJOINT words) and a multi-word Lemma S sum bitset, so UNSAT
// is sound for ALL n. The published colfull4 two-word bitOf
//   (i) => i < 32 ? [1 << i, 0] : [0, 1 << (i - 32)]
// aliases points i and i+32 for i >= 64 (JS shift count mod 32), so its
// UNSAT results on n > 64 boards are UNSOUND by over-pruning (false trigger
// fires). For n <= 64 v5 is mask-identical to v4, so published n <= 64 node
// counts must reproduce EXACTLY (calibration: (3,6)@9 = 85n,
// (5,11)@15 = 218,022n).
// Search logic (per-column triple enumeration at T=3a, Lemma S sum prune
// with 3-fresh-sums-per-remaining-column lookahead) is IDENTICAL to colfull4.
'use strict';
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

function colFull5(a, b, deadlineMs, seed) {
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b;
  const W = Math.ceil(n / 32);
  const SW = Math.ceil((2 * b - 2) / 32);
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
  // triples per column with precomputed multi-word sum masks (bit s-1, s in [1,2b-3])
  const triples = [];
  for (let x = 0; x < a; x++) {
    const t = [];
    for (let i = 0; i < b; i++) for (let j = i+1; j < b; j++) for (let k = j+1; k < b; k++) {
      const sm = new Array(SW).fill(0);
      for (const s of [i + j, i + k, j + k]) sm[(s - 1) >> 5] |= 1 << ((s - 1) & 31);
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
  const sumAvailMask = [];
  for (let t = 0; t < SW; t++) {
    const lo = 32 * t + 1, hi = Math.min(32 * t + 32, 2 * b - 3);
    let m = 0;
    for (let s = lo; s <= hi; s++) m |= 1 << ((s - 1) & 31);
    sumAvailMask.push(m);
  }
  const countFreeSums = (used) => { let c = 0; for (let t = 0; t < SW; t++) c += popcount32(sumAvailMask[t] & ~used[t]); return c; };
  let nodes = 0, sumPruned = 0, checks = 0, witness = null;
  const cur = [];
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
  function dfs(x, m, used) {
    if (witness !== null) return;
    if (x === a) { witness = cur.slice(); return; }
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    // lookahead: each remaining column needs 3 fresh sums
    if (countFreeSums(used) < 3 * (a - x)) { sumPruned++; return; }
    const tl = triples[x];
    for (let c = 0; c < tl.length; c++) {
      const [p, q, r, sm] = tl[c];
      let conflict = false;
      for (let t = 0; t < SW; t++) if (sm[t] & used[t]) { conflict = true; break; }
      if (conflict) { sumPruned++; continue; }
      if (!okPoint(p, m)) continue;
      const bp = bitOf(p); const mp = m.slice(); for (let w = 0; w < W; w++) mp[w] |= bp[w];
      if (!okPoint(q, mp)) continue;
      const bq = bitOf(q); const mq = mp.slice(); for (let w = 0; w < W; w++) mq[w] |= bq[w];
      if (!okPoint(r, mq)) continue;
      const br = bitOf(r); const mr = mq.slice(); for (let w = 0; w < W; w++) mr[w] |= br[w];
      cur.push(p, q, r);
      const used2 = used.slice(); for (let t = 0; t < SW; t++) used2[t] |= sm[t];
      dfs(x + 1, mr, used2);
      cur.length -= 3;
      if (witness !== null) return;
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, new Array(W).fill(0), new Array(SW).fill(0)); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T: 3*a, status, nodes, sumPruned, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc, engine: 'colfull5', maskWords: W, seed: seed || 0 };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const seed = +(process.argv[6] || 0);
  const res = colFull5(a, b, Date.now() + maxsec * 1000, seed);
  console.log(`(${a},${b}) colfull5 T=${res.T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull5 };
