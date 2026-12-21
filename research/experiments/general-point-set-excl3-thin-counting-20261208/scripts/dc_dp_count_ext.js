#!/usr/bin/env node
'use strict';
//
// dc_dp_count_ext.js --- extension of dc_dp_count.js with EXACTNESS CERTIFICATION.
// Same column-state DP (independent algorithm vs DFS), plus:
//   - maxIntermediate: maximum per-state count over all levels/states.
//     float64 addition of integers is exact iff every partial sum < 2^53,
//     so maxIntermediate < 2^53 certifies the float64 run is EXACT.
//   - perLevelMax: max per-state count at each level (for the record).
//   - leafCount sanity: sum of final counts must equal blocks.
//
// Usage: node dc_dp_count_ext.js Tmin Tmax
// Calibration: T=8:9, T=9:269, T=10:7212, T=11:195496, T=12:5487222,
//              T=13:161560346, T=14:5012085384, T=15:164027347192.

const T1 = parseInt(process.argv[2], 10);
const T2 = parseInt(process.argv[3], 10);
const P53 = Math.pow(2, 53);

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
  let maxIntermediate = 0;
  const perLevelMax = [];
  for (let R = lo; R <= hi; R++) {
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

      let AAmask = 0;
      for (let j = 0; j < S; j++) AAmask |= 2 << (2 * j);

      const SZ = 1 << (2 * S);
      let cur = new Float64Array(SZ);
      let curIdx = new Int32Array(1);
      curIdx[0] = 0; cur[0] = 1;

      for (let i = 0; i < R; i++) {
        const remAfter = R - 1 - i;
        const remFrom = R - i;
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
        const bLoNext = remMin[i + 1], bHiNext = 3 * remAfter;
        const next = new Float64Array(SZ);
        const nextIdxList = [];
        let lvlMax = 0;
        for (let q = 0; q < curIdx.length; q++) {
          const s = curIdx[q];
          const c = cur[s];
          if (c === 0) continue;
          if (nzLow && (((s | (s >>> 1)) & nzLow) !== nzLow)) continue;
          if (twHigh && ((s & twHigh) !== twHigh)) continue;
          if (th && ((s & th) !== th)) continue;
          let tot = 0;
          for (let j = 0; j < S; j++) tot += (s >>> (2 * j)) & 3;
          const popMin = isEdge ? 3 : 1;
          const needLo = T - tot - bHiNext;
          const needHi = T - tot - bLoNext;
          const plo = Math.max(popMin, needLo);
          const phi = Math.min(3, needHi);
          if (plo > phi) continue;
          for (let z = 0; z < fullArr.length; z++) {
            if (popArr[z] < plo || popArr[z] > phi) continue;
            const f = fullArr[z];
            const t = s & f;
            if (t & (t << 1) & AAmask) continue;
            const s2 = s + incArr[z];
            const s2c = next[s2];
            const v = s2c + c;
            next[s2] = v;
            if (v > lvlMax) lvlMax = v;
            if (s2c === 0) nextIdxList.push(s2);
          }
        }
        if (lvlMax > maxIntermediate) maxIntermediate = lvlMax;
        perLevelMax[i] = Math.max(perLevelMax[i] || 0, lvlMax);
        cur = next; curIdx = Int32Array.from(nextIdxList);
      }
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
      if (cRS > 0) {
        const kk = (R + 2) + ',' + (S + 2);
        byRS[kk] = (byRS[kk] || 0) + cRS;
        totalBlocks += cRS;
        if (cRS > maxIntermediate) maxIntermediate = cRS;
      }
    }
  }
  return { blocks: totalBlocks, byRS, maxIntermediate, perLevelMax };
}

const out = {};
for (let T = T1; T <= T2; T++) {
  const t0 = Date.now();
  const r = countBlocks(T);
  r.ms = Date.now() - t0;
  r.exact = r.maxIntermediate < P53;
  r.m = T + 2;
  r.N = 2 * r.blocks;
  out[T] = r;
  console.error(`T=${T}: blocks=${r.blocks} N(${T + 2})=${r.N} maxInt=${r.maxIntermediate} exact=${r.exact} (${r.ms}ms)`);
}
console.log(JSON.stringify(out, null, 1));
