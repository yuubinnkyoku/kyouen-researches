#!/usr/bin/env node
'use strict';
// Extract the stranded maximal-11 configurations of the n=7 G_10 census.
// Stranded = size-11 vertex whose G_10 component does not contain the 16 maxima.
// Method: reload the n7 minSize=10 dataset, radix-sort perm by mask, union-find k=10,
//         then list size-11 vertices outside the maxima roots. Pure read of existing .bin.
// Output: stranded11.json with point lists, component sizes, maximality check.

const fs = require('fs');
const path = require('path');

const N = 7, P = N * N;
const outdir = '/home/user/work/g10/n7';

function maskToPoints(lo, hi) {
  const pts = [];
  for (let d = 0; d < P; d++) {
    if (d < 32 ? (lo & (1 << d)) : (hi & (1 << (d - 32)))) pts.push(d);
  }
  return pts;
}

function main() {
  const prog = JSON.parse(fs.readFileSync(path.join(outdir, 'progress.json'), 'utf8'));
  const V = prog.nextId, E = prog.nextEdge;
  console.log(`V=${V} E=${E}`);
  const nlo = new Uint32Array(V), nhi = new Uint32Array(V), nmeta = new Uint8Array(V * 2);
  {
    const fL = fs.openSync(path.join(outdir, 'nlo.bin'), 'r');
    const fH = fs.openSync(path.join(outdir, 'nhi.bin'), 'r');
    const fM = fs.openSync(path.join(outdir, 'nmeta.bin'), 'r');
    const CH = 1 << 24;
    for (let off = 0; off < V; off += CH) {
      const len = Math.min(CH, V - off);
      fs.readSync(fL, Buffer.from(nlo.buffer, off * 4, len * 4), 0, len * 4, off * 4);
      fs.readSync(fH, Buffer.from(nhi.buffer, off * 4, len * 4), 0, len * 4, off * 4);
      fs.readSync(fM, Buffer.from(nmeta.buffer, off * 2, len * 2), 0, len * 2, off * 2);
    }
    fs.closeSync(fL); fs.closeSync(fH); fs.closeSync(fM);
  }
  const sizeOf = (i) => nmeta[i * 2];
  const addOf = (i) => nmeta[i * 2 + 1];
  let maxSize = 0;
  for (let i = 0; i < V; i++) if (sizeOf(i) > maxSize) maxSize = sizeOf(i);
  console.log('maxSize =', maxSize);
  const perm = new Uint32Array(V);
  for (let i = 0; i < V; i++) perm[i] = i;
  console.time('radixsort');
  {
    const tmp = new Uint32Array(V);
    const keyfs = [
      (id) => nlo[id] & 0xffff,
      (id) => (nlo[id] >>> 16) & 0xffff,
      (id) => nhi[id] & 0x1ffff,
    ];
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
  console.timeEnd('radixsort');
  function bsearch(lo, hi) {
    let l = 0, r = V - 1;
    while (l <= r) {
      const m = (l + r) >> 1;
      const id = perm[m];
      if (nhi[id] === hi && nlo[id] === lo) return m;
      if (nhi[id] < hi || (nhi[id] === hi && nlo[id] < lo)) l = m + 1; else r = m - 1;
    }
    return -1;
  }
  const k = 10;
  const uf = new Uint32Array(V);
  for (let i = 0; i < V; i++) uf[i] = i;
  const find = (x) => { while (uf[x] !== x) { uf[x] = uf[uf[x]]; x = uf[x]; } return x; };
  let missing = 0, used = 0;
  const fEI = fs.openSync(path.join(outdir, 'eid.bin'), 'r');
  const fEX = fs.openSync(path.join(outdir, 'ex.bin'), 'r');
  const CH = 1 << 22;
  const eiBuf = new Uint32Array(CH), exBuf = new Uint8Array(CH);
  console.time('unionfind');
  for (let off = 0; off < E; off += CH) {
    const len = Math.min(CH, E - off);
    fs.readSync(fEI, Buffer.from(eiBuf.buffer, 0, len * 4), 0, len * 4, off * 4);
    fs.readSync(fEX, Buffer.from(exBuf.buffer, 0, len), 0, len, off);
    for (let i = 0; i < len; i++) {
      const idS = eiBuf[i];
      if (sizeOf(idS) < k + 1) continue;
      const x = exBuf[i];
      const lo = (nlo[idS] ^ (x < 32 ? (1 << x) : 0)) >>> 0;
      const hi = (nhi[idS] ^ (x < 32 ? 0 : (1 << (x - 32)))) >>> 0;
      const pos = bsearch(lo, hi);
      if (pos < 0) { missing++; continue; }
      uf[find(idS)] = find(perm[pos]);
      used++;
    }
  }
  fs.closeSync(fEI); fs.closeSync(fEX);
  console.timeEnd('unionfind');
  console.log(`used=${used} missing=${missing}`);
  // maxima roots
  const maxRoots = new Set();
  for (let i = 0; i < V; i++) if (sizeOf(i) === maxSize) maxRoots.add(find(i));
  console.log('maxRoots =', maxRoots.size);
  // collect stranded size-11
  const stranded = [];
  let outside11 = 0;
  for (let i = 0; i < V; i++) {
    if (sizeOf(i) !== 11) continue;
    if (!maxRoots.has(find(i))) { outside11++; stranded.push(i); }
  }
  console.log(`outside size-11 = ${outside11}`);
  // component sizes of stranded components
  const compSize = new Map();
  for (const i of stranded) {
    const r = find(i);
    compSize.set(r, (compSize.get(r) || 0));
  }
  // recompute full component sizes for those roots
  const rootCount = new Map();
  for (let i = 0; i < V; i++) {
    if (sizeOf(i) < k) continue;
    const r = find(i);
    if (compSize.has(r)) rootCount.set(r, (rootCount.get(r) || 0) + 1);
  }
  const compSizes = {};
  for (const [r, c] of rootCount) compSizes[c] = (compSizes[c] || 0) + 1;
  console.log('stranded component size hist:', JSON.stringify(compSizes));
  // maximality check + output
  const list = [];
  let nonMaximal = 0;
  for (const i of stranded) {
    const maximal = addOf(i) === 0;
    if (!maximal) nonMaximal++;
    list.push({ pts: maskToPoints(nlo[i], nhi[i]), maximal, compSize: rootCount.get(find(i)) });
  }
  console.log(`stranded=${list.length} nonMaximal=${nonMaximal}`);
  fs.writeFileSync(path.join(outdir, 'stranded11.json'), JSON.stringify({ N, k, V, E, used, missing, outside11, nonMaximal, compSizeHist: compSizes, list }, null, 1));
  console.log('written stranded11.json');
}
main();