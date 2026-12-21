// colfull6.js — column-full exhaustive search for T=3a on the a x b 2D grid
// (q=4 curve game). Two changes vs the published colfull5, both tree-preserving
// or tree-halving (see README in kit):
//
// (1) TRIGGER FILTERING (tree-preserving): colfull5 iterates ALL forbidden
//     quads as per-point trigger masks. In a column-full search (exactly 3
//     points per column) two families can never fire:
//     - [4] (4 points in one column): these are vertical lines; a column-full
//       config has only 3 points per column, so the trigger's 3 companions are
//       never all chosen. On (7,12): 3465 quads = 11.5% of trigger entries.
//     - [2,2] (2 points in each of two columns): concyclic iff the two pair
//       sums are equal (Lemma S mechanism), and the sum-conflict check rejects
//       any candidate triple whose pair sums collide with used sums BEFORE
//       okPoint runs, so a [2,2] trigger never contributes a rejection.
//       On (7,12): 5376 quads = 17.8% of entries.
//     [3,1] quads do not exist (a circle cannot contain 3 collinear points; a
//     vertical line contains no point of another column). colfull6 keeps only
//     [1,1,1,1] and [2,1,1] quads in the trigger lists. With mode=noflip the
//     search tree is IDENTICAL to colfull5 (nodes/sumPruned/witness must
//     reproduce published values exactly — the validation battery).
//
// (2) HEIGHT-FLIP SYMMETRY BREAKING at the first column (mode=sym, default):
//     the reflection y -> b-1-y is an isometry of the grid; it maps forbidden
//     quads to forbidden quads and valid configs to valid configs, and maps
//     the pair-sum set [1,2b-3] onto itself via s -> 2(b-1)-s. For any valid
//     config C, exactly one of C / flip(C) has a canonical (lexicographically
//     smaller-or-equal) first-column triple. Restricting the FIRST column to
//     canonical representatives preserves the SAT/UNSAT verdict (a found
//     witness is valid as-is; a missed witness has its flip found instead) and
//     halves the search tree. Later columns are NOT restricted (per-column
//     restriction would be unsound).
//
// Engine lineage: colfull5 (sound multi-word masks, K2164) -> colfull6.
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

function colFull6(a, b, deadlineMs, mode, seed) {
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
      t.push([x*b+i, x*b+j, x*b+k, sm]);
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
  let nodes = 0, sumPruned = 0, checks = 0, symPruned = 0, witness = null;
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
    if (countFreeSums(used) < 3 * (a - x)) { sumPruned++; return; }
    const tl = triples[x];
    for (let c = 0; c < tl.length; c++) {
      const [p, q, r, sm] = tl[c];
      if (x === 0 && mode === 'sym') {
        // height-flip canonical restriction at the first column
        const z1 = p, z2 = q, z3 = r; // x=0 so index == height
        const f1 = (b - 1) - z3, f2 = (b - 1) - z2, f3 = (b - 1) - z1;
        if (z1 > f1 || (z1 === f1 && (z2 > f2 || (z2 === f2 && z3 > f3)))) { symPruned++; continue; }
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
      dfs(x + 1, mr, used2);
      cur.length -= 3;
      if (witness !== null) return;
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, mAll(), new Array(SW).fill(0)); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T: 3*a, status, nodes, sumPruned, symPruned, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc,
    quadsKept: kept, quadsDropped4: dropped4, quadsDropped22: dropped22, quadsPat31: pat31,
    seed: seed || 0, engine: 'colfull6', mode, maskWords: W };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const mode = process.argv[6] || 'sym';
  const seed = +(process.argv[7] || 0);
  const res = colFull6(a, b, Date.now() + maxsec * 1000, mode, seed);
  console.log(`(${a},${b}) colfull6[${mode}] T=${res.T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} symPruned=${res.symPruned} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} (kept=${res.quadsKept} drop4=${res.quadsDropped4} drop22=${res.quadsDropped22}) verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull6 };
