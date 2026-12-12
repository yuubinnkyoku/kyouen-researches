// colfull7.js — column-full exhaustive search for T=3a on the a x b 2D grid
// (q=4 curve game). Extends colfull6 (K2185) with RECURSIVE height-flip
// canonicalization (mode=sym7, Lemma C):
//
//   The flip phi: y -> b-1-y is a grid isometry. A DFS prefix (columns
//   0..x-1) is flip-INVARIANT iff every assigned triple is self-symmetric
//   (heights (i,j,k) with i+k = b-1 and 2j = b-1; exists only for odd b).
//   While the prefix is flip-invariant, the subtree rooted at it is closed
//   under phi, so the NEXT column's triple can be restricted to canonical
//   orbit representatives {U : U <=lex phi(U)} — the same restriction
//   colfull6 applies at column 0 only, now applied at every column that
//   follows an all-self-symmetric prefix. The child prefix stays invariant
//   iff the chosen triple is itself self-symmetric.
//
//   Lemma C (completeness, paper): for every valid full config C, either C
//   or phi(C) is explored by the restricted DFS. Proof: let x* be the first
//   column where C's triple is not self-symmetric (if none, C = phi(C) and
//   every triple is canonical, so C is explored). The prefix before x* is
//   flip-invariant, so the restriction applies at x*; exactly one of
//   C's / phi(C)'s x*-triple is canonical (they are distinct), the passing
//   config has a non-self-symmetric triple at x* hence an unrestricted
//   (fully explored) remainder, and phi preserves validity. The sum-conflict
//   and trigger prunes are unconditionally sound, so the verdict is
//   preserved. QED.
//
// Modes:
//   noflip — colfull5-identical tree (trigger filtering only, tree-preserving).
//   sym    — colfull6-identical tree (first-column flip restriction only).
//            MUST reproduce published colfull6 values exactly (regression).
//   sym7   — recursive restriction (Lemma C). For even b no self-symmetric
//            triple exists, so sym7 == sym exactly. For odd b, sym7 <= sym
//            in nodes, same verdict.
//
// Engine lineage: colfull5 (K2164) -> colfull6 (K2185) -> colfull7.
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

function colFull7(a, b, deadlineMs, mode, seed) {
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b;
  const W = Math.ceil(n / 32);
  const SW = Math.ceil((2 * b - 2) / 32);
  const bitOf = (i) => { const w = new Array(W).fill(0); w[i >> 5] |= 1 << (i & 31); return w; };
  // classify quads by column-multiplicity pattern; keep [1111] and [211] only
  const trig = Array.from({ length: n }, () => []);
  let kept = 0, dropped4 = 0, dropped22 = 0, pat31 = 0;
  for (const [i, j, k, l] of quads) {
    const cm = new Map();
    for (const p of [i, j, k, l]) { const c = Math.floor(p / b); cm.set(c, (cm.get(c) || 0) + 1); }
    const counts = [...cm.values()];
    if (cm.size === 1) { dropped4++; continue; }              // [4] vertical line, never fires
    if (cm.size === 2 && counts[0] === 2 && counts[1] === 2) { dropped22++; continue; } // [2,2] pre-empted by sum check
    if (cm.size === 2 && (counts[0] === 3 || counts[1] === 3)) { pat31++; continue; }    // cannot exist; defensive
    kept++;
    const bi = bitOf(i), bj = bitOf(j), bk = bitOf(k), bl = bitOf(l);
    const or3 = (x, y, z) => { const m = new Array(W); for (let t = 0; t < W; t++) m[t] = x[t] | y[t] | z[t]; return m; };
    trig[i].push(or3(bj, bk, bl));
    trig[j].push(or3(bi, bk, bl));
    trig[k].push(or3(bi, bj, bl));
    trig[l].push(or3(bi, bj, bk));
  }
  const triples = [];
  for (let x = 0; x < a; x++) {
    const t = [];
    for (let i = 0; i < b; i++) for (let j = i+1; j < b; j++) for (let k = j+1; k < b; k++) {
      const sm = new Array(SW).fill(0);
      for (const s of [i + j, i + k, j + k]) sm[(s - 1) >> 5] |= 1 << ((s - 1) & 31);
      // self-symmetry of the height triple (i,j,k): i+k = b-1 and 2j = b-1
      const selfSym = (i + k === b - 1) && (2 * j === b - 1);
      t.push([x*b+i, x*b+j, x*b+k, sm, i, j, k, selfSym]);
    }
    if (seed) {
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
    const lo = 32 * t + 1;
    const hi = Math.min(32 * t + 32, 2 * b - 3);
    let m = 0;
    for (let s = lo; s <= hi; s++) m |= 1 << ((s - 1) & 31);
    sumAvailMask.push(m);
  }
  const countFreeSums = (used) => { let c = 0; for (let t = 0; t < SW; t++) c += popcount32(sumAvailMask[t] & ~used[t]); return c; };
  let nodes = 0, sumPruned = 0, checks = 0, symPruned = 0, symPrunedDeep = 0, witness = null;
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
  // mode flags
  const symAt0 = (mode === 'sym' || mode === 'sym7');
  const recursive = (mode === 'sym7');
  function dfs(x, m, used, inv) {
    if (witness !== null) return;
    if (x === a) { witness = cur.slice(); return; }
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    if (countFreeSums(used) < 3 * (a - x)) { sumPruned++; return; }
    const tl = triples[x];
    for (let c = 0; c < tl.length; c++) {
      const [p, q, r, sm, z1, z2, z3, selfSym] = tl[c];
      if (symAt0 && (x === 0 || (recursive && inv))) {
        // height-flip canonical restriction (colfull6: column 0 only;
        // colfull7 sym7: also any column that follows a flip-invariant prefix)
        const f1 = (b - 1) - z3, f2 = (b - 1) - z2, f3 = (b - 1) - z1;
        if (z1 > f1 || (z1 === f1 && (z2 > f2 || (z2 === f2 && z3 > f3)))) {
          if (x === 0) symPruned++; else symPrunedDeep++;
          continue;
        }
      }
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
      dfs(x + 1, mr, used2, inv && selfSym);
      cur.length -= 3;
      if (witness !== null) return;
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, mAll(), new Array(SW).fill(0), true); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T: 3*a, status, nodes, sumPruned, symPruned, symPrunedDeep, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc,
    quadsKept: kept, quadsDropped4: dropped4, quadsDropped22: dropped22, quadsPat31: pat31,
    seed: seed || 0, engine: 'colfull7', mode, maskWords: W };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const mode = process.argv[6] || 'sym7';
  const seed = +(process.argv[7] || 0);
  const res = colFull7(a, b, Date.now() + maxsec * 1000, mode, seed);
  console.log(`(${a},${b}) colfull7[${mode}] T=${res.T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} symPruned=${res.symPruned} symPrunedDeep=${res.symPrunedDeep} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} (kept=${res.quadsKept} drop4=${res.quadsDropped4} drop22=${res.quadsDropped22}) verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull7 };
