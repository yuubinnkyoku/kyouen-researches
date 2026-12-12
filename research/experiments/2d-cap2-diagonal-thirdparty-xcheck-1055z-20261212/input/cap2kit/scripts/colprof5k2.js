// colprof5k2.js — colprof5 with column capacity restricted to k<=2 points
// ("all-columns-two-points" subspace explorer for the cap2 diagonal series:
// can a x a carry T=2a-1..2a with at most 2 points per column?).
// Base: the published colprof5.js (v5 arbitrary-width masks, ceil(n/32)
// disjoint words, multi-word Lemma S sum bitset) — byte-derived with ONE
// functional change: kmax = min(2, b) instead of min(3, b).
//
// Completeness: UNSAT is complete FOR THE k<=2 SUBSPACE (every column-size
// profile with sizes 0..2 is explored). It is NOT a statement about the full
// configuration space (k<=3 profiles are excluded) — cap2(a,b) <= cap(a,b).
// SAT witnesses are verified with both ablib predicates (verify3d).
// For n<=64 the masks are identical to colprof4k2 (published), so its node
// counts must reproduce EXACTLY (calibration).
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
function minPairs(r, c) { if (r <= c) return 0; if (r <= 2 * c) return r - c; return 2 * r - 3 * c; }

function colProf5k2(a, b, T, deadlineMs) {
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
  const kmax = Math.min(2, b); // <— the only functional change vs colprof5
  // subsets per column, grouped by size, with precomputed multi-word sum masks
  const subs = [];
  for (let x = 0; x < a; x++) {
    const bySize = [{ pts: [], sm: new Array(SW).fill(0) }];
    for (let s = 1; s <= kmax; s++) {
      const lst = [];
      const rec = (start, acc) => {
        if (acc.length === s) {
          const sm = new Array(SW).fill(0);
          for (let i = 0; i < s; i++) for (let j = i+1; j < s; j++) { const s2 = acc[i] + acc[j]; sm[(s2 - 1) >> 5] |= 1 << ((s2 - 1) & 31); }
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
  function dfs(x, placed, m, used) {
    if (witness !== null) return;
    if (placed === T) { witness = cur.slice(); return; }
    if (x === a) return;
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    const remCols = a - x, remPts = T - placed;
    if (remPts > remCols * kmax) return;
    if (countFreeSums(used) < minPairs(remPts, remCols)) { sumPruned++; return; }
    const bySize = subs[x];
    for (let s = Math.min(kmax, remPts); s >= 0; s--) {
      if (remPts - s > (remCols - 1) * kmax) continue;
      const lst = bySize[s];
      for (let c = 0; c < lst.length; c++) {
        const { pts, sm } = lst[c];
        let conflict = false;
        for (let t = 0; t < SW; t++) if (sm[t] & used[t]) { conflict = true; break; }
        if (conflict) { sumPruned++; continue; }
        let ok = true, mm = m.slice(), pushed = 0;
        for (let pi = 0; pi < pts.length; pi++) {
          if (!okPoint(pts[pi], mm)) { ok = false; break; }
          const bb = bitOf(pts[pi]);
          for (let w = 0; w < W; w++) mm[w] |= bb[w];
          cur.push(pts[pi]); pushed++;
        }
        if (ok) {
          const used2 = used.slice();
          for (let t = 0; t < SW; t++) used2[t] |= sm[t];
          dfs(x + 1, placed + s, mm, used2);
        }
        for (let i = 0; i < pushed; i++) cur.pop();
        if (witness !== null) return;
      }
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, 0, new Array(W).fill(0), new Array(SW).fill(0)); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T, kmax, status, nodes, sumPruned, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc, engine: 'colprof5k2', maskWords: W };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3], T = +process.argv[4];
  const maxsec = +(process.argv[5] || 280);
  const out = process.argv[6] || null;
  const res = colProf5k2(a, b, T, Date.now() + maxsec * 1000);
  console.log(`(${a},${b}) colprof5k2 T=${T}: ${res.status} nodes=${res.nodes} sumPruned=${res.cumPruned} checks=${res.checks} ms=${res.ms} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colProf5k2 };
