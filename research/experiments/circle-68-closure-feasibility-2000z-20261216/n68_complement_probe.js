#!/usr/bin/env node
'use strict';
// n68_complement_probe.js — complementary-side FEASIBILITY PROBE for n=68
// (long-lane 2000z addendum). NOT a proof; a timed measurement.
// Identity: sumFlo(W) <= bound  <=>  sumFlo(E) >= TOT - bound,
// E = domain \ W (156 of 224 elements), descending order, suffix-MAX pruning.
// Time-capped: reports a lower bound if the cap hits.
const CAP_MS = Number(process.argv[2] || 120000);

function buildPrimitives() {
  const prim = [];
  for (let a = -14; a <= 14; a++) for (let b = -14; b <= 14; b++) {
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
// n=68 domain: len^2 <= 116 (forcing boundary, flo12(len) <= 10789226562738)
const CUT = PRIM.findIndex(v => isqrt24(v[2]) > 10789226562738 || v[2] > 116);
const DOM = PRIM.slice(0, CUT);
const DFLO = DOM.map(v => isqrt24(v[2]));
const N_EL = DOM.length;
const M = 68;
function boundK(k) { return Number((BigInt(4 * 67 * 408 - 239 * k) * 10n ** 12n) / 408n); }

console.log(`# n=68 complementary-side probe: domain=${N_EL} elements, |E|=${N_EL - M}, cap=${CAP_MS}ms`);

for (const k of [4, 3, 2]) {
  const bound = boundK(k);
  const TOT = DFLO.reduce((a, b) => a + b, 0);
  const threshold = TOT - bound;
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
  let enumerated = 0, closed = 0, timedOut = false;
  const t0 = Date.now();
  const deadline = t0 + CAP_MS;
  function dfs(i, cnt, s, sx, sy) {
    if ((enumerated & 0xfffff) === 0 && Date.now() > deadline) { timedOut = true; return; }
    if (timedOut) return;
    if (cnt === nE) { enumerated++; if (sx === 0 && sy === 0) closed++; return; }
    if (i >= nF) return;
    const rem = nE - cnt;
    if (s + sufmax[i][rem] < threshold) return;
    const v = DOM[order[i]];
    dfs(i + 1, cnt + 1, s + fflo[i], sx + v[0], sy + v[1]);
    if (timedOut) return;
    dfs(i + 1, cnt, s, sx, sy);
  }
  dfs(0, 0, 0, 0, 0);
  const ms = Date.now() - t0;
  const rate = enumerated / (ms / 1000) / 1e6;
  console.log(`k=${k} (all-t=1): ${timedOut ? "TIMED OUT, lower bound" : "COMPLETE"} enumerated=${enumerated} closed=${closed} (${ms}ms, ${rate.toFixed(2)}M/s)`);
  if (timedOut) break;
}
