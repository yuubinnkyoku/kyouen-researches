#!/usr/bin/env node
'use strict';
// n69_complement.js — complementary-side enumeration (third algorithm).
// Identity: sumFlo(F) <= effBound  <=>  sumFlo(E') >= TOT' - effBound
// where F = free part of W, E' = (domain \ pinned) \ F, TOT' = sumFlo(domain \ pinned).
// E' enumerated in DESCENDING order with suffix-MAX pruning (reachability).
// Cross-checks counts against the forward-DFS results.
const fs = require('fs');

function buildPrimitives() {
  const prim = [];
  for (let a = -9; a <= 9; a++) for (let b = -9; b <= 9; b++) {
    if (a === 0 && b === 0) continue;
    let x = Math.abs(a), y = Math.abs(b);
    while (y) { const t = x % y; x = y; y = t; }
    if (x === 1) prim.push([a, b, a * a + b * b]);
  }
  return prim.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1]);
}
const PRIM = buildPrimitives();
function isqrt24(v2) {
  let r = Math.round(Math.sqrt(v2) * 1e12);
  const target = BigInt(v2) * 10n ** 24n;
  let rb = BigInt(r);
  while (rb * rb > target) rb--;
  while ((rb + 1n) * (rb + 1n) <= target) rb++;
  return Number(rb);
}
const CUT = PRIM.findIndex(v => v[2] > 80);
const DOM = PRIM.slice(0, CUT);
const DFLO = DOM.map(v => isqrt24(v[2]));
const N_EL = DOM.length;
const M = 69;
function boundK(k) { return Number((BigInt(4 * 68 * 408 - 239 * k) * 10n ** 12n) / 408n); }

function runComplement(k, pinnedIdx) {
  // pinnedIdx: array of domain indices pinned in W (t-subcase vectors)
  const bound = boundK(k);
  const pinned = new Set(pinnedIdx);
  const free = [];   // domain \ pinned, will sort descending by flo
  for (let i = 0; i < N_EL; i++) if (!pinned.has(i)) free.push(i);
  free.sort((a, b) => DFLO[b] - DFLO[a] || DOM[b][0] - DOM[a][0] || DOM[b][1] - DOM[a][1]);
  const nF = free.length;         // 152 - r
  const needW = M - pinnedIdx.length;  // |F|
  const nE = nF - needW;          // |E'| = 83
  const fflo = free.map(i => DFLO[i]);
  const TOTp = fflo.reduce((a, b) => a + b, 0);
  const effBound = bound; // caller adjusts for extras beforehand? -> we take effBound as arg
  return { free, fflo, nF, nE, TOTp };
}

// ---- run all-t=1 cases (no pinned) with closure tracking ----
// For all-t=1: pinned empty, vecTOT = (0,0) (domain negation-closed), so
// sum(F) = -sum(E'); closure sum(F)=0 <=> sum(E')=0.
// Track: sx accumulates +v when v in E'. At leaf check sx==0 && sy==0.
function countAllT1(k) {
  const bound = boundK(k);
  const TOT = DFLO.reduce((a, b) => a + b, 0);
  const threshold = TOT - bound;
  // descending order
  const order = [];
  for (let i = 0; i < N_EL; i++) order.push(i);
  order.sort((a, b) => DFLO[b] - DFLO[a] || DOM[b][0] - DOM[a][0] || DOM[b][1] - DOM[a][1]);
  const nF = N_EL, nE = N_EL - M;
  const fflo = order.map(i => DFLO[i]);
  const sufmax = [];
  for (let i = 0; i <= nF; i++) sufmax.push(new Float64Array(nE + 2).fill(-Infinity));
  for (let i = 0; i <= nF; i++) sufmax[i][0] = 0;
  for (let i = nF - 1; i >= 0; i--) {
    for (let c = 1; c <= Math.min(nE, nF - i); c++) {
      const take = sufmax[i + 1][c - 1] + fflo[i];
      const skip = sufmax[i + 1][c];
      sufmax[i][c] = take > skip ? take : skip;
    }
  }
  let enumerated = 0, closed = 0;
  function dfs(i, cnt, s, sx, sy) {
    if (cnt === nE) { enumerated++; if (sx === 0 && sy === 0) closed++; return; }
    if (i >= nF) return;
    const rem = nE - cnt;
    if (s + sufmax[i][rem] < threshold) return;
    const v = DOM[order[i]];
    dfs(i + 1, cnt + 1, s + fflo[i], sx + v[0], sy + v[1]);
    dfs(i + 1, cnt, s, sx, sy);
  }
  const t0 = Date.now();
  dfs(0, 0, 0, 0, 0);
  return { k, enumerated, closed, ms: Date.now() - t0 };
}

console.log(`# complementary-side enumeration (n=69, all-t=1 cases)`);
const out = [];
for (const k of [4, 3, 2]) {
  const r = countAllT1(k);
  out.push(r);
  console.log(`k=${k} (all-t=1): enumerated=${r.enumerated} closed=${r.closed} (${r.ms}ms)`);
}
const path = require('path');
fs.writeFileSync(path.join(__dirname, '..', 'output', 'node-complement.json'), JSON.stringify(out));
console.log('# expected from forward DFS: k4 1920600/3496, k3 19062520/25488, k2 130842848/159424');
