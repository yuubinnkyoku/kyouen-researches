#!/usr/bin/env node
'use strict';
// Dump the maxima-adjacency graph H for representative maxima components.
//   node hdump.js N MINSIZE OUTDIR K COMPSIZE
// Finds components of the given size that contain maxima, lists their maxima
// as point sets, and computes H (edges = pairs sharing exactly K points).

const fs = require('fs');
const path = require('path');
const N = +process.argv[2], minSize = +process.argv[3], outdir = process.argv[4], K = +process.argv[5], WANT = +process.argv[6];
const P = N * N;
function maskToPoints(lo, hi) { const pts = []; for (let d = 0; d < P; d++) if (d < 32 ? (lo & (1 << d)) : (hi & (1 << (d - 32)))) pts.push(d); return pts; }
const prog = JSON.parse(fs.readFileSync(path.join(outdir, 'progress.json'), 'utf8'));
const V = prog.nextId, E = prog.nextEdge;
const nlo = new Uint32Array(V), nhi = new Uint32Array(V), nmeta = new Uint8Array(V * 2);
{
  const fL = fs.openSync(path.join(outdir, 'nlo.bin'), 'r'), fH = fs.openSync(path.join(outdir, 'nhi.bin'), 'r'), fM = fs.openSync(path.join(outdir, 'nmeta.bin'), 'r');
  const CH = 1 << 24;
  for (let off = 0; off < V; off += CH) { const len = Math.min(CH, V - off);
    fs.readSync(fL, Buffer.from(nlo.buffer, off * 4, len * 4), 0, len * 4, off * 4);
    fs.readSync(fH, Buffer.from(nhi.buffer, off * 4, len * 4), 0, len * 4, off * 4);
    fs.readSync(fM, Buffer.from(nmeta.buffer, off * 2, len * 2), 0, len * 2, off * 2); }
  fs.closeSync(fL); fs.closeSync(fH); fs.closeSync(fM);
}
const sizeOf = (i) => nmeta[i * 2];
let maxSize = 0; for (let i = 0; i < V; i++) if (sizeOf(i) > maxSize) maxSize = sizeOf(i);
const perm = new Uint32Array(V); for (let i = 0; i < V; i++) perm[i] = i;
{
  const tmp = new Uint32Array(V);
  const keyfs = [(id) => nlo[id] & 0xffff, (id) => (nlo[id] >>> 16) & 0xffff, (id) => nhi[id] & 0x1ffff];
  const NBs = [65536, 65536, 131072];
  let src = perm, dst = tmp;
  for (let p = 0; p < 3; p++) { const keyf = keyfs[p], NB = NBs[p]; const counts = new Uint32Array(NB + 1);
    for (let i = 0; i < V; i++) counts[keyf(src[i]) + 1]++;
    for (let b = 0; b < NB; b++) counts[b + 1] += counts[b];
    for (let i = 0; i < V; i++) dst[counts[keyf(src[i])]++] = src[i];
    const sw = src; src = dst; dst = sw; }
  if (src !== perm) perm.set(src);
}
function bsearch(lo, hi) { let l = 0, r = V - 1; while (l <= r) { const m = (l + r) >> 1; const id = perm[m]; if (nhi[id] === hi && nlo[id] === lo) return m; if (nhi[id] < hi || (nhi[id] === hi && nlo[id] < lo)) l = m + 1; else r = m - 1; } return -1; }
const uf = new Uint32Array(V); for (let i = 0; i < V; i++) uf[i] = i;
const find = (x) => { while (uf[x] !== x) { uf[x] = uf[uf[x]]; x = uf[x]; } return x; };
{
  const fEI = fs.openSync(path.join(outdir, 'eid.bin'), 'r'), fEX = fs.openSync(path.join(outdir, 'ex.bin'), 'r');
  const CH = 1 << 22; const eiBuf = new Uint32Array(CH), exBuf = new Uint8Array(CH);
  for (let off = 0; off < E; off += CH) { const len = Math.min(CH, E - off);
    fs.readSync(fEI, Buffer.from(eiBuf.buffer, 0, len * 4), 0, len * 4, off * 4);
    fs.readSync(fEX, Buffer.from(exBuf.buffer, 0, len), 0, len, off);
    for (let i = 0; i < len; i++) { const idS = eiBuf[i]; if (sizeOf(idS) < K + 1) continue; const x = exBuf[i];
      const lo = (nlo[idS] ^ (x < 32 ? (1 << x) : 0)) >>> 0; const hi = (nhi[idS] ^ (x < 32 ? 0 : (1 << (x - 32)))) >>> 0;
      const pos = bsearch(lo, hi); if (pos < 0) throw new Error('missing'); uf[find(idS)] = find(perm[pos]); } }
  fs.closeSync(fEI); fs.closeSync(fEX);
}
// component sizes
const csize = new Map();
for (let i = 0; i < V; i++) if (sizeOf(i) >= K) { const r = find(i); csize.set(r, (csize.get(r) || 0) + 1); }
// find first component of size WANT containing a maximum
const target = null;
let done = false;
for (let i = 0; i < V && !done; i++) {
  if (sizeOf(i) !== maxSize) continue;
  const r = find(i);
  if (csize.get(r) !== WANT) continue;
  // collect this comp's maxima and vertices
  const maxima = [], sizes = {};
  for (let j = 0; j < V; j++) if (sizeOf(j) >= K && find(j) === r) { sizes[sizeOf(j)] = (sizes[sizeOf(j)] || 0) + 1; if (sizeOf(j) === maxSize) maxima.push(maskToPoints(nlo[j], nhi[j])); }
  // H edges
  const edges = [];
  for (let a = 0; a < maxima.length; a++) for (let b = a + 1; b < maxima.length; b++) {
    const sb = new Set(maxima[b]);
    const sh = maxima[a].filter(x => sb.has(x)).length;
    if (sh === K) edges.push([a, b, maxima[a].filter(x => sb.has(x)).join('.')]);
  }
  // verify size formula: |comp| = m + m*K - sum(t_T - 1)
  const ksub = new Map(); // shared k-subset -> count of maxima containing it
  for (const mpts of maxima) {
    for (let a = 0; a < mpts.length; a++) {
      // k-subsets containing point a removed? enumerate all k-subsets is C(K+1, K) = K+1 subsets
    }
  }
  // each maxima has K+1 subsets of size K: remove one point each
  for (const mpts of maxima) {
    for (let rmi = 0; rmi < mpts.length; rmi++) {
      const sub = mpts.filter((_, idx) => idx !== rmi).join('.');
      ksub.set(sub, (ksub.get(sub) || 0) + 1);
    }
  }
  let excess = 0; for (const [, t] of ksub) excess += t - 1;
  const predicted = maxima.length + maxima.length * K - excess;
  console.log(JSON.stringify({ N, K, compSize: WANT, sizeHist: sizes, m: maxima.length, hEdges: edges.length, distinctKsub: ksub.size, excess, predicted, actual: csize.get(r), maxima, edges }));
  done = true;
}
if (!done) console.log(JSON.stringify({ error: 'no component of size ' + WANT }));