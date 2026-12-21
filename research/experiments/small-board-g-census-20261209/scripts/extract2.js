#!/usr/bin/env node
'use strict';
// Extract stranded / maxima structures for small boards from g10.js datasets.
//   node extract2.js N MINSIZE OUTDIR K MODE
// MODE=maxima : component structure of the maxima (size maxSize) in G_K
// MODE=stranded : list size-(K+1) vertices outside maxima roots in G_K (stranded maximal sets)
// Outputs JSON to OUTDIR/extract-K-MODE.json

const fs = require('fs');
const path = require('path');

const N = +process.argv[2], minSize = +process.argv[3], outdir = process.argv[4], K = +process.argv[5], MODE = process.argv[6];
const P = N * N;

function maskToPoints(lo, hi) {
  const pts = [];
  for (let d = 0; d < P; d++) if (d < 32 ? (lo & (1 << d)) : (hi & (1 << (d - 32)))) pts.push(d);
  return pts;
}
// D4
const defs = [
  (x, y) => [x, y], (x, y) => [y, N - 1 - x], (x, y) => [N - 1 - x, N - 1 - y], (x, y) => [N - 1 - y, x],
  (x, y) => [N - 1 - x, y], (x, y) => [x, N - 1 - y], (x, y) => [y, x], (x, y) => [N - 1 - y, N - 1 - x],
];
const d4names = ['e', 'r90', 'r180', 'r270', 'fv', 'fh', 'fd', 'fa'];
const d4 = defs.map((f, t) => {
  const a = new Int32Array(P);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const [nx, ny] = f(x, y); a[y * N + x] = ny * N + nx; }
  return a;
});
for (const a of d4) { const s = new Set(); for (let i = 0; i < P; i++) { if (s.has(a[i])) throw new Error('d4 not bijection'); s.add(a[i]); } }

const prog = JSON.parse(fs.readFileSync(path.join(outdir, 'progress.json'), 'utf8'));
const V = prog.nextId, E = prog.nextEdge;
const nlo = new Uint32Array(V), nhi = new Uint32Array(V), nmeta = new Uint8Array(V * 2);
{
  const fL = fs.openSync(path.join(outdir, 'nlo.bin'), 'r'), fH = fs.openSync(path.join(outdir, 'nhi.bin'), 'r'), fM = fs.openSync(path.join(outdir, 'nmeta.bin'), 'r');
  const CH = 1 << 24;
  for (let off = 0; off < V; off += CH) {
    const len = Math.min(CH, V - off);
    fs.readSync(fL, Buffer.from(nlo.buffer, off * 4, len * 4), 0, len * 4, off * 4);
    fs.readSync(fH, Buffer.from(nhi.buffer, off * 4, len * 4), 0, len * 4, off * 4);
    fs.readSync(fM, Buffer.from(nmeta.buffer, off * 2, len * 2), 0, len * 2, off * 2);
  }
  fs.closeSync(fL); fs.closeSync(fH); fs.closeSync(fM);
}
const sizeOf = (i) => nmeta[i * 2], addOf = (i) => nmeta[i * 2 + 1];
let maxSize = 0; for (let i = 0; i < V; i++) if (sizeOf(i) > maxSize) maxSize = sizeOf(i);

const perm = new Uint32Array(V); for (let i = 0; i < V; i++) perm[i] = i;
{
  const tmp = new Uint32Array(V);
  const keyfs = [(id) => nlo[id] & 0xffff, (id) => (nlo[id] >>> 16) & 0xffff, (id) => nhi[id] & 0x1ffff];
  const NBs = [65536, 65536, 131072];
  let src = perm, dst = tmp;
  for (let p = 0; p < 3; p++) {
    const keyf = keyfs[p], NB = NBs[p];
    const counts = new Uint32Array(NB + 1);
    for (let i = 0; i < V; i++) counts[keyf(src[i]) + 1]++;
    for (let b = 0; b < NB; b++) counts[b + 1] += counts[b];
    for (let i = 0; i < V; i++) dst[counts[keyf(src[i])]++] = src[i];
    const sw = src; src = dst; dst = sw;
  }
  if (src !== perm) perm.set(src);
}
function bsearch(lo, hi) {
  let l = 0, r = V - 1;
  while (l <= r) { const m = (l + r) >> 1; const id = perm[m]; if (nhi[id] === hi && nlo[id] === lo) return m; if (nhi[id] < hi || (nhi[id] === hi && nlo[id] < lo)) l = m + 1; else r = m - 1; }
  return -1;
}
const uf = new Uint32Array(V); for (let i = 0; i < V; i++) uf[i] = i;
const find = (x) => { while (uf[x] !== x) { uf[x] = uf[uf[x]]; x = uf[x]; } return x; };
{
  const fEI = fs.openSync(path.join(outdir, 'eid.bin'), 'r'), fEX = fs.openSync(path.join(outdir, 'ex.bin'), 'r');
  const CH = 1 << 22; const eiBuf = new Uint32Array(CH), exBuf = new Uint8Array(CH);
  for (let off = 0; off < E; off += CH) {
    const len = Math.min(CH, E - off);
    fs.readSync(fEI, Buffer.from(eiBuf.buffer, 0, len * 4), 0, len * 4, off * 4);
    fs.readSync(fEX, Buffer.from(exBuf.buffer, 0, len), 0, len, off);
    for (let i = 0; i < len; i++) {
      const idS = eiBuf[i]; if (sizeOf(idS) < K + 1) continue;
      const x = exBuf[i];
      const lo = (nlo[idS] ^ (x < 32 ? (1 << x) : 0)) >>> 0;
      const hi = (nhi[idS] ^ (x < 32 ? 0 : (1 << (x - 32)))) >>> 0;
      const pos = bsearch(lo, hi); if (pos < 0) throw new Error('missing edge target');
      uf[find(idS)] = find(perm[pos]);
    }
  }
  fs.closeSync(fEI); fs.closeSync(fEX);
}
const maxRoots = new Set();
for (let i = 0; i < V; i++) if (sizeOf(i) === maxSize) maxRoots.add(find(i));

const keyOf = (pts) => pts.join(',');
const orbitOf = (pts) => {
  const keys = new Set(), stab = [];
  for (let t = 0; t < 8; t++) {
    const tp = pts.map((p) => d4[t][p]).sort((a, b) => a - b);
    const k = keyOf(tp); keys.add(k);
    if (k === keyOf(pts)) stab.push(d4names[t]);
  }
  return { orbitSize: keys.size, stab };
};

if (MODE === 'maxima') {
  // component sizes of maxima roots, D4 orbits of all maxima, orbit->root mapping
  const compSize = new Map();
  for (let i = 0; i < V; i++) if (sizeOf(i) >= K) { const r = find(i); if (maxRoots.has(r)) compSize.set(r, (compSize.get(r) || 0) + 1); }
  const maxima = [];
  for (let i = 0; i < V; i++) if (sizeOf(i) === maxSize) maxima.push(i);
  const seen = new Set(); const orbits = [];
  for (const i of maxima) {
    const pts = maskToPoints(nlo[i], nhi[i]); const k = keyOf(pts);
    if (seen.has(k)) continue;
    const o = orbitOf(pts);
    for (let t = 0; t < 8; t++) seen.add(keyOf(pts.map((p) => d4[t][p]).sort((a, b) => a - b)));
    orbits.push({ rep: pts, root: find(i), ...o });
  }
  const rootHist = {};
  for (const [, c] of compSize) rootHist[c] = (rootHist[c] || 0) + 1;
  const out = { N, K, maxSize, maximaCount: maxima.length, maxRoots: maxRoots.size, maximaCompSizeHist: rootHist, orbits: orbits.map(o => ({ rep: o.rep, orbitSize: o.orbitSize, stab: o.stab, compSize: compSize.get(o.root) })) };
  fs.writeFileSync(path.join(outdir, `extract-${K}-maxima.json`), JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ N, K, maxima: maxima.length, maxRoots: maxRoots.size, compHist: rootHist, nOrbits: orbits.length, orbitSizes: orbits.map(o => o.orbitSize).sort().join(',') }));
} else if (MODE === 'stranded') {
  const stranded = [];
  for (let i = 0; i < V; i++) if (sizeOf(i) === K + 1 && !maxRoots.has(find(i))) stranded.push(i);
  const compSize = new Map();
  for (let i = 0; i < V; i++) if (sizeOf(i) >= K) { const r = find(i); if (stranded.length && compSize.has(r)) compSize.set(r, compSize.get(r) + 1); }
  // recompute properly: roots of stranded
  const sroots = new Set(stranded.map(find));
  const cs = new Map();
  for (let i = 0; i < V; i++) if (sizeOf(i) >= K) { const r = find(i); if (sroots.has(r)) cs.set(r, (cs.get(r) || 0) + 1); }
  const hist = {}; for (const [, c] of cs) hist[c] = (hist[c] || 0) + 1;
  const seen = new Set(); const orbits = [];
  let nonMaximal = 0;
  for (const i of stranded) {
    const pts = maskToPoints(nlo[i], nhi[i]); const k = keyOf(pts);
    if (addOf(i) !== 0) nonMaximal++;
    if (seen.has(k)) continue;
    const o = orbitOf(pts);
    for (let t = 0; t < 8; t++) seen.add(keyOf(pts.map((p) => d4[t][p]).sort((a, b) => a - b)));
    orbits.push({ rep: pts, compSize: cs.get(find(i)), ...o });
  }
  const out = { N, K, stranded: stranded.length, nonMaximal, compSizeHist: hist, nOrbits: orbits.length, orbits };
  fs.writeFileSync(path.join(outdir, `extract-${K}-stranded.json`), JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ N, K, stranded: stranded.length, nonMaximal, compHist: hist, nOrbits: orbits.length, orbitHist: (() => { const h = {}; for (const o of orbits) h[o.orbitSize] = (h[o.orbitSize] || 0) + 1; return h; })() }));
} else if (MODE === 'minmax') {
  // all maximal sets of the minimum maximal size (avail==0 at that size) - D4 orbits
  // find min maximal size
  let minMax = -1;
  for (let i = 0; i < V; i++) if (addOf(i) === 0) { if (minMax < 0 || sizeOf(i) < minMax) minMax = sizeOf(i); }
  const seen = new Set(); const orbits = []; let count = 0;
  for (let i = 0; i < V; i++) if (addOf(i) === 0 && sizeOf(i) === minMax) {
    count++;
    const pts = maskToPoints(nlo[i], nhi[i]); const k = keyOf(pts);
    if (seen.has(k)) continue;
    const o = orbitOf(pts);
    for (let t = 0; t < 8; t++) seen.add(keyOf(pts.map((p) => d4[t][p]).sort((a, b) => a - b)));
    orbits.push({ rep: pts, ...o });
  }
  fs.writeFileSync(path.join(outdir, `extract-minmax.json`), JSON.stringify({ N, minMax, count, nOrbits: orbits.length, orbits }, null, 1));
  console.log(JSON.stringify({ N, minMax, count, nOrbits: orbits.length, orbitSizes: orbits.map(o => o.orbitSize).join(',') }));
}