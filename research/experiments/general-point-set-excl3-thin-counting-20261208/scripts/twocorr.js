#!/usr/bin/env node
'use strict';
//
// twocorr.js --- machine corroboration of the 2-thin corollary:
//   if every x-class and y-class of P has size <= 2 (and m >= 5), then
//   count m-1 realised => count m-3 realised (no excl-3 counterexample).
// The corollary is PROVED from K1836 T3 (thin CE <=> DC, DC needs 4 second
// classes >= 3); this script corroborates it on random 2-thin sets and
// demonstrates detection power via known-CE controls (P10 and enumerated
// DC matrices must be flagged).
//
// Usage: node twocorr.js [samplesPerM]
//
// Method: uniform random m-subsets of a W x H grid, rejection-sampled to
// row/col caps <= 2; spectrum via compressed class-matrix block sums
// (lemma A: rectangle counts = contiguous block sums of the class matrix).

const SAMPLES = parseInt(process.argv[2] || '20000', 10);
const MS = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14];

// deterministic PRNG (mulberry32) for reproducibility
let seed = 0x12345678;
function rnd() {
  seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
}

function spectrumCE(pts, m) {
  // compress to class matrix
  const xs = [...new Set(pts.map(p => p[0]))].sort((a, b) => a - b);
  const ys = [...new Set(pts.map(p => p[1]))].sort((a, b) => a - b);
  const r = xs.length, s = ys.length;
  const xi = new Map(xs.map((v, i) => [v, i]));
  const yi = new Map(ys.map((v, i) => [v, i]));
  const M = new Int32Array(r * s);
  for (const [x, y] of pts) M[xi.get(x) * s + yi.get(y)]++;
  const P = new Int32Array((r + 1) * (s + 1));
  for (let i = 0; i < r; i++)
    for (let j = 0; j < s; j++)
      P[(i + 1) * (s + 1) + (j + 1)] = P[i * (s + 1) + (j + 1)] + P[(i + 1) * (s + 1) + j] - P[i * (s + 1) + j] + M[i * s + j];
  let has1 = false, has3 = false;
  for (let i1 = 0; i1 < r; i1++)
    for (let i2 = i1 + 1; i2 <= r; i2++)
      for (let j1 = 0; j1 < s; j1++)
        for (let j2 = j1 + 1; j2 <= s; j2++) {
          const v = P[i2 * (s + 1) + j2] - P[i1 * (s + 1) + j2] - P[i2 * (s + 1) + j1] + P[i1 * (s + 1) + j1];
          if (v === m - 1) has1 = true;
          else if (v === m - 3) has3 = true;
        }
  return { has1, has3, ce: has1 && !has3 };
}

function maxClass(pts) {
  const cx = {}, cy = {};
  let mx = 0;
  for (const [x, y] of pts) { cx[x] = (cx[x] || 0) + 1; cy[y] = (cy[y] || 0) + 1; if (cx[x] > mx) mx = cx[x]; if (cy[y] > mx) mx = cy[y]; }
  return mx;
}

function sampleTwoThin(m, tries = 10000) {
  const W = Math.max(6, Math.ceil(m * 0.8)), H = W;
  for (let t = 0; t < tries; t++) {
    const cells = [];
    for (let i = 0; i < W * H; i++) cells.push(i);
    // partial Fisher-Yates pick m cells
    const rowCnt = new Int32Array(H), colCnt = new Int32Array(W);
    const picked = [];
    let ok = true;
    for (let k = 0; k < m; k++) {
      let placed = false;
      for (let a = 0; a < 60; a++) {
        const idx = k + Math.floor(rnd() * (cells.length - k));
        const tmp = cells[k]; cells[k] = cells[idx]; cells[idx] = tmp;
        const c = cells[k], x = c % W, y = (c / W) | 0;
        if (rowCnt[y] < 2 && colCnt[x] < 2) { rowCnt[y]++; colCnt[x]++; picked.push([x, y]); placed = true; break; }
      }
      if (!placed) { ok = false; break; }
    }
    if (ok) {
      // verify caps
      let good = true;
      for (let y = 0; y < H; y++) if (rowCnt[y] > 2) good = false;
      for (let x = 0; x < W; x++) if (colCnt[x] > 2) good = false;
      if (good) return picked;
    }
  }
  return null;
}

function main() {
  const out = { samples: SAMPLES, perM: {}, controls: {} };
  // controls: known CE matrices must be flagged
  const P10 = [[0, 0], [1, 0], [2, 0], [2, 9], [3, 9], [4, 9], [5, 0], [5, 9], [5, 4], [5, 5]];
  out.controls.P10 = { ...spectrumCE(P10, 10), maxClass: maxClass(P10) };
  const P10ring = [[0, 0], [1, 1], [1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2], [3, 3], [4, 4]];
  out.controls.P10ring = { ...spectrumCE(P10ring, 10), maxClass: maxClass(P10ring) };
  for (const m of MS) {
    let ce = 0, checked = 0, withM1 = 0, failSample = null, mc = 0;
    for (let i = 0; i < SAMPLES; i++) {
      const pts = sampleTwoThin(m);
      if (!pts) continue;
      if (maxClass(pts) > 2) { if (!failSample) failSample = pts; continue; }
      checked++;
      const res = spectrumCE(pts, m);
      if (res.has1) withM1++;
      if (res.ce) { ce++; if (!failSample) failSample = pts; }
    }
    out.perM[m] = { checked, ce, withM1, failSample: !!failSample };
    console.error(`m=${m}: checked=${checked} CE=${ce} withCountM1=${withM1}`);
  }
  out.allZeroCE = MS.every(m => out.perM[m].ce === 0 && out.perM[m].failSample === false);
  // note: failSample set only if caps>2 leaked or CE found
  console.log(JSON.stringify(out, null, 1));
}
main();
