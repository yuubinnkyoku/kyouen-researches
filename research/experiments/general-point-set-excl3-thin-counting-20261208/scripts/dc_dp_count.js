#!/usr/bin/env node
'use strict';
//
// dc_dp_count.js --- count DC blocks by column-state dynamic programming.
// INDEPENDENT ALGORITHM vs the DFS enumeration (dc_block_enum2.js).
//   State = packed per-column 1-counts (2 bits per column, values 0..3).
//   Row 0 and row R-1: popcount 3. Interior rows: popcount in [1,3].
//   Total-sum constraint enforced via tot = sum of column counts
//   (= points placed so far) with per-level min/max remaining budgets.
//   Final: edge cols == 3, interior cols in [1,3], tot == T.
//   (Interior popcounts free in [1,3] => the DP sums over all interior
//    row-sum compositions automatically.)
//
// Usage: node dc_dp_count.js Tmin Tmax
// Calibration: T=8:9, T=9:269, T=10:7212, T=11:195496 (DFS full).

const T1 = parseInt(process.argv[2], 10);
const T2 = parseInt(process.argv[3], 10);

function masksOf(S, k) {
  const out = [];
  const rec = (start, left, cur) => {
    if (left === 0) { out.push(cur); return; }
    for (let j = start; j <= S - left; j++) rec(j + 1, left - 1, cur | (1 << j));
  };
  rec(0, k, 0);
  return out;
}

function countBlocks(T) {
  const lo = Math.max(3, 2 + Math.max(1, Math.ceil((T - 6) / 3)));
  const hi = T - 4;
  const byRS = {};
  let totalBlocks = 0;
  for (let R = lo; R <= hi; R++) {
    // remaining-budget bounds per level: rows k=i..R-1, edge pop=3, interior in [1,3]
    // remMin(i) = sum of minpops, remMax(i) = 3*(R-i)
    const remMin = new Array(R + 1).fill(0);
    for (let i = R - 1; i >= 0; i--) {
      const isEdge = (i === 0 || i === R - 1);
      remMin[i] = remMin[i + 1] + (isEdge ? 3 : 1);
    }
    for (let S = lo; S <= hi; S++) {
      const edgeMasks = masksOf(S, 3);
      const interiorMasks = [];
      for (let k = 1; k <= 3; k++) interiorMasks.push(...masksOf(S, k));
      const pack = (m) => { let v = 0; for (let j = 0; j < S; j++) if (m & (1 << j)) v |= 3 << (2 * j); return v; };
      const incOf = (m) => { let v = 0; for (let j = 0; j < S; j++) if (m & (1 << j)) v |= 1 << (2 * j); return v; };
      const edgeFull = edgeMasks.map(pack), edgeInc = edgeMasks.map(incOf);
      const intFull = interiorMasks.map(pack), intInc = interiorMasks.map(incOf);
      const edgePop = edgeMasks.map(m => { let c = 0; for (let j = 0; j < S; j++) if (m & (1 << j)) c++; return c; });
      const intPop = interiorMasks.map(m => { let c = 0; for (let j = 0; j < S; j++) if (m & (1 << j)) c++; return c; });

      // AA mask: odd bit positions (2j+1), for the "some pair complete" test
      let AAmask = 0;
      for (let j = 0; j < S; j++) AAmask |= 2 << (2 * j);

      const SZ = 1 << (2 * S);
      let cur = new Float64Array(SZ);
      let curIdx = new Int32Array(1);
      curIdx[0] = 0; cur[0] = 1;

      for (let i = 0; i < R; i++) {
        const remAfter = R - 1 - i;        // rows after row i
        const remFrom = R - i;             // rows i..R-1
        // column lower bounds BEFORE placing row i (rows i..R-1 each add <=1/col):
        //   c_j >= need_j - remFrom
        let nzLow = 0, twHigh = 0, th = 0;
        for (let j = 0; j < S; j++) {
          const need = (j === 0 || j === S - 1) ? 3 : 1;
          const minc = Math.max(0, need - remFrom);
          if (minc >= 1) nzLow |= 1 << (2 * j);
          if (minc >= 2) twHigh |= 2 << (2 * j);
          if (minc >= 3) th |= 3 << (2 * j);
        }
        const isEdge = (i === 0 || i === R - 1);
        const fullArr = isEdge ? edgeFull : intFull;
        const incArr = isEdge ? edgeInc : intInc;
        const popArr = isEdge ? edgePop : intPop;
        // budget: tot must satisfy T - tot in [remMin[i] (includes row i), 3*remFrom]
        // row i itself is placed by the transition; budget check uses tot after row i:
        //   T - tot' in [remMin[i+1], 3*remAfter]  (remMin[i+1] = remMin after row i)
        const bLoNext = remMin[i + 1], bHiNext = 3 * remAfter;
        const next = new Float64Array(SZ);
        const nextIdxList = [];
        for (let q = 0; q < curIdx.length; q++) {
          const s = curIdx[q];
          const c = cur[s];
          if (c === 0) continue;
          if (nzLow && (((s | (s >>> 1)) & nzLow) !== nzLow)) continue; // some col needs >=1
          if (twHigh && ((s & twHigh) !== twHigh)) continue;           // some col needs >=2
          if (th && ((s & th) !== th)) continue;                        // some col needs =3
          // tot = sum of 2-bit fields
          let tot = 0;
          for (let j = 0; j < S; j++) tot += (s >>> (2 * j)) & 3;
          // after placing row i (popcount in [rowmin, rowmax]):
          const popMin = isEdge ? 3 : 1;
          // require: exists pop in [popMin,3] with T-(tot+pop) in [bLoNext, bHiNext]
          const needLo = T - tot - bHiNext;   // pop >= T - tot - bHiNext
          const needHi = T - tot - bLoNext;   // pop <= T - tot - bLoNext
          const plo = Math.max(popMin, needLo);
          const phi = Math.min(3, needHi);
          if (plo > phi) continue;
          for (let z = 0; z < fullArr.length; z++) {
            if (popArr[z] < plo || popArr[z] > phi) continue;  // budget window
            const f = fullArr[z];
            // cap 3: skip if ANY mask column is already at 3.
            // t = s & f keeps both field bits where s has them, for mask cols.
            // u bit (2j+1) set <=> pair (2j, 2j+1) both set <=> col j at 3.
            const t = s & f;
            if (t & (t << 1) & AAmask) continue;
            const s2 = s + incArr[z];
            // budget check (cheap): tot2 = tot + pop of mask
            // (pop of mask = popcount of original mask bit list; precompute)
            const s2c = next[s2];
            if (s2c === 0) nextIdxList.push(s2);
            next[s2] = s2c + c;
          }
        }
        cur = next; curIdx = Int32Array.from(nextIdxList);
      }
      // final: edge == 3, interior >= 1, tot == T
      let fth = 0, fnzLow = 0;
      for (let j = 0; j < S; j++) {
        if (j === 0 || j === S - 1) fth |= 3 << (2 * j);
        else fnzLow |= 1 << (2 * j);
      }
      let cRS = 0;
      for (let q = 0; q < curIdx.length; q++) {
        const s = curIdx[q];
        const c = cur[s];
        if (c === 0) continue;
        if ((s & fth) !== fth) continue;
        if (fnzLow && (((s | (s >>> 1)) & fnzLow) !== fnzLow)) continue;
        let tot = 0;
        for (let j = 0; j < S; j++) tot += (s >>> (2 * j)) & 3;
        if (tot !== T) continue;
        cRS += c;
      }
      if (cRS > 0) { byRS[(R + 2) + ',' + (S + 2)] = cRS; totalBlocks += cRS; }
    }
  }
  return { blocks: totalBlocks, byRS };
}

const out = {};
for (let T = T1; T <= T2; T++) {
  const t0 = Date.now();
  const r = countBlocks(T);
  r.ms = Date.now() - t0;
  out[T] = r;
  console.error(`T=${T}: blocks=${r.blocks} (${r.ms}ms)`);
}
console.log(JSON.stringify(out, null, 1));
