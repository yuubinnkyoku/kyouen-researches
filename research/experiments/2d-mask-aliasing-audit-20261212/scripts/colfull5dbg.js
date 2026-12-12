// colfull5.js — column-full exhaustive search for T=3a on the a x b 2D grid
// (q=4 curve game). IDENTICAL search logic to the published colfull4.js
// (Lemma S sum pruning + lookahead + per-column triple enumeration), with one
// fix: arbitrary-width trigger bitmasks.
//
// WHY v5 EXISTS (soundness audit 2026-12-12, 4th masking bug in the lineage):
// colfull4/colprof4 use a TWO-word bitOf: i<32 -> word0, else word1 bit
// (i-32). JS shift counts are mod 32, so for i>=64 word1 bit (i-32)%32
// ALIASES points i and i+32 on any board with n=a*b>64. Aliased bits cause
// FALSE trigger fires (over-pruning), so every UNSAT claim from those engines
// on n>64 boards is UNSOUND. Concrete false fires exhibited by alias_probe.js
// on (7,12): trigger of p=0 requiring {1,14,36} fires with point 68 chosen
// (36+32, same word1 bit 4) while 36 is NOT chosen.
// Affected published claims (all n>64 UNSAT runs):
//   (6,11)@17, (6,11)@18, (6,12)@18, (6,13)@18, (7,12)@21
//   => cap(6,11)=16 / cap(6,12)=17 / cap(6,13)=17 upper bounds,
//      position(6)=14, cap(7,12)<=20, position(7)>=13 are UNPROVEN until
//      re-run sound. SAT results are unaffected (witnesses independently
//      verified with both ablib predicates).
// v5 bitOf: ceil(n/32) disjoint words. For n<=64 the word assignment is
// IDENTICAL to v3/v4 (points 0..31 word0, 32..63 word1), so all published
// n<=64 node counts must reproduce EXACTLY (calibration below).
// The Lemma S sum bitset is likewise multi-word (sums 1..2b-3, safe for b<=32).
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
  // triples per column with precomputed multi-word sum masks (bit s-1)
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
  // count available sum bits directly (sums 1..2b-3, bit s-1 in word (s-1)>>5)
  const sumAvailMask = [];
  for (let t = 0; t < SW; t++) {
    const lo = 32 * t + 1;          // lowest sum index in word t (1-based sums, bit s-1)
    const hi = Math.min(32 * t + 32, 2 * b - 3);
    let m = 0;
    for (let s = lo; s <= hi; s++) m |= 1 << ((s - 1) & 31);
    sumAvailMask.push(m);
  }
  const countFreeSums = (used) => { let c = 0; for (let t = 0; t < SW; t++) c += popcount32(sumAvailMask[t] & ~used[t]); return c; };
  let nodes = 0, sumPruned = 0, checks = 0, witness = null; const depthNodes = new Array(a+1).fill(0);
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
    nodes++; depthNodes[x]++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    if (countFreeSums(used) < 3 * (a - x)) { sumPruned++; return; }
    const tl = triples[x];
    for (let c = 0; c < tl.length; c++) {
      const [p, q, r, sm] = tl[c];
      let conflict = false;
      for (let t = 0; t < SW; t++) if (sm[t] & used[t]) { conflict = true; break; }
      if (conflict) { sumPruned++; continue; }
      if (!okPoint(p, m)) continue;
      const bp = bitOf(p), mp = orInto(m, bp);
      if (!okPoint(q, mp)) continue;
      const bq = bitOf(q), mq = orInto(mp, bq);
      if (!okPoint(r, mq)) continue;
      const br = bitOf(r), mr = orInto(mq, br);
      const used2 = used.slice();
      for (let t = 0; t < SW; t++) used2[t] |= sm[t];
      cur.push(p, q, r);
      dfs(x + 1, mr, used2);
      cur.length -= 3;
      if (witness !== null) return;
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, mAll(), new Array(SW).fill(0)); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T: 3*a, status, nodes, sumPruned, checks, depthNodes, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc, seed: seed || 0, engine: 'colfull5', maskWords: W };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const seed = +(process.argv[6] || 0);
  const res = colFull5(a, b, Date.now() + maxsec * 1000, seed);
  console.log("depthNodes=" + JSON.stringify(res.depthNodes) + `\n(${a},${b}) colfull5 T=${res.T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull5 };
