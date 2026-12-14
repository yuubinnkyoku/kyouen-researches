#!/usr/bin/env node
'use strict';
// G_t reconfiguration graph census for n x n kyouen (4-on-circle-or-line) boards.
// Vertices: safe subsets of size >= minSize. Edges: add/remove one stone (both endpoints safe).
// Method: exact integer 4x4-determinant concyclicity/collinearity table (BAD table),
//         canonical-order DFS with incremental banned-mask, checkpointed per (p0,p1) task.
// Modes:
//   node g10.js run     N MINSIZE OUTDIR [maxSeconds]
//   node g10.js analyze N MINSIZE OUTDIR
//   node g10.js badtest N          (spot-check BAD table against independent Leibniz det4)

const fs = require('fs');
const path = require('path');

function det3(a, b, c, d, e, f, g, h, i) {
  return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g);
}

function buildBAD(N) {
  const P = N * N;
  const px = new Int32Array(P), py = new Int32Array(P);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = y * N + x; px[i] = x; py[i] = y; }
  const s2 = new Int32Array(P);
  for (let i = 0; i < P; i++) s2[i] = px[i] * px[i] + py[i] * py[i];
  const pairIdx = new Uint32Array(P * P);
  let np = 0;
  for (let a = 0; a < P; a++) for (let b = a + 1; b < P; b++) {
    pairIdx[a * P + b] = np; pairIdx[b * P + a] = np; np++;
  }
  // BAD[pair][c] = { d : det4(a,b,c,d) = 0 } as bitmask (lo 32 bits, hi rest)
  const BADf = new Uint32Array(np * P * 2);
  for (let a = 0; a < P; a++) for (let b = a + 1; b < P; b++) {
    const pi = pairIdx[a * P + b];
    for (let c = 0; c < P; c++) {
      if (c === a || c === b) continue;
      const A = det3(px[a], py[a], 1, px[b], py[b], 1, px[c], py[c], 1);
      const B = -det3(s2[a], py[a], 1, s2[b], py[b], 1, s2[c], py[c], 1);
      const C = det3(s2[a], px[a], 1, s2[b], px[b], 1, s2[c], px[c], 1);
      const D = -det3(s2[a], px[a], py[a], s2[b], px[b], py[b], s2[c], px[c], py[c]);
      let lo = 0, hi = 0;
      for (let d = 0; d < P; d++) {
        if (A * s2[d] + B * px[d] + C * py[d] + D === 0) {
          if (d < 32) lo |= 1 << d; else hi |= 1 << (d - 32);
        }
      }
      const off = (pi * P + c) * 2;
      BADf[off] = lo; BADf[off + 1] = hi;
    }
  }
  return { P, N, pairIdx, BADf, np };
}

const PC16 = new Uint8Array(65536);
for (let i = 1; i < 65536; i++) PC16[i] = PC16[i >> 1] + (i & 1);
function popcount49(lo, hi) {
  return PC16[lo & 0xffff] + PC16[(lo >>> 16) & 0xffff] + PC16[hi & 0xffff] + PC16[(hi >>> 16) & 0x1ffff];
}
function himask(P) { const r = P - 32; return r <= 0 ? 0 : (r >= 32 ? 0xffffffff : ((1 << r) - 1)); }
function lomask(P) { return P >= 32 ? 0xffffffff : ((1 << P) - 1); }

function maskToPoints(lo, hi, N) {
  const pts = [];
  for (let d = 0; d < N * N; d++) {
    if (d < 32 ? (lo & (1 << d)) : (hi & (1 << (d - 32)))) pts.push(d);
  }
  return pts;
}

function run(N, minSize, outdir, maxSeconds) {
  const { P, pairIdx, BADf } = buildBAD(N);
  const HM = himask(P);
  fs.mkdirSync(outdir, { recursive: true });
  const progPath = path.join(outdir, 'progress.json');
  let prog = { nextTask: 0, nextId: 0, nextEdge: 0, sizeCounts: [], visited: [] };
  for (let i = 0; i <= P; i++) { prog.sizeCounts[i] = prog.sizeCounts[i] || 0; prog.visited[i] = prog.visited[i] || 0; }
  if (fs.existsSync(progPath)) {
    const old = JSON.parse(fs.readFileSync(progPath, 'utf8'));
    prog = Object.assign(prog, old);
  }
  const tasks = [];
  for (let a = 0; a < P; a++) for (let b = a + 1; b < P; b++) tasks.push([a, b]);

  const fNL = fs.openSync(path.join(outdir, 'nlo.bin'), 'a');
  const fNH = fs.openSync(path.join(outdir, 'nhi.bin'), 'a');
  const fNM = fs.openSync(path.join(outdir, 'nmeta.bin'), 'a');
  const fEI = fs.openSync(path.join(outdir, 'eid.bin'), 'a');
  const fEX = fs.openSync(path.join(outdir, 'ex.bin'), 'a');

  const CAPN = 1 << 23, CAPE = 1 << 25;
  const bufLo = new Uint32Array(CAPN), bufHi = new Uint32Array(CAPN);
  const bufMeta = new Uint8Array(CAPN * 2);
  const bufEi = new Uint32Array(CAPE), bufEx = new Uint8Array(CAPE);
  let bn = 0, be = 0;

  const path_ = new Int32Array(P + 2);
  const Blo = new Uint32Array(P + 3), Bhi = new Uint32Array(P + 3);
  const nxt = new Int32Array(P + 3);
  const maxPairs = P * (P - 1) / 2 + 8;
  const pairList = [];
  for (let i = 0; i <= P + 3; i++) pairList.push(new Int32Array(maxPairs));
  const pairLen = new Int32Array(P + 3);

  const t0 = Date.now();
  let nodesVisited = 0;
  let lastReport = t0;

  function flushBuffers() {
    if (bn > 0) {
      fs.writeSync(fNL, Buffer.from(bufLo.buffer, bufLo.byteOffset, bn * 4));
      fs.writeSync(fNH, Buffer.from(bufHi.buffer, bufHi.byteOffset, bn * 4));
      fs.writeSync(fNM, Buffer.from(bufMeta.buffer, bufMeta.byteOffset, bn * 2));
    }
    if (be > 0) {
      fs.writeSync(fEI, Buffer.from(bufEi.buffer, bufEi.byteOffset, be * 4));
      fs.writeSync(fEX, Buffer.from(bufEx.buffer, bufEx.byteOffset, be));
    }
    prog.nextId += bn; prog.nextEdge += be;
    bn = 0; be = 0;
  }
  function checkpoint(t) {
    flushBuffers();
    prog.nextTask = t + 1;
    const tmp = progPath + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(prog));
    fs.renameSync(tmp, progPath);
  }

  for (let t = prog.nextTask; t < tasks.length; t++) {
    const p0 = tasks[t][0], p1 = tasks[t][1];
    path_[0] = p0; path_[1] = p1;
    Blo[2] = 0; Bhi[2] = 0; nxt[2] = p1 + 1;
    pairLen[2] = 1; pairList[2][0] = pairIdx[p0 * P + p1];
    let L = 2;
    while (L >= 2) {
      let c = nxt[L];
      const blo = Blo[L], bhi = Bhi[L];
      let found = -1;
      while (c < P) {
        if (c < 32) { if (!(blo & (1 << c))) { found = c; break; } }
        else { if (!(bhi & (1 << (c - 32)))) { found = c; break; } }
        c++;
      }
      if (found < 0) { L--; continue; }
      c = found;
      nxt[L] = c + 1;
      let nlo = blo, nhi = bhi;
      const pl = pairList[L], plen = pairLen[L];
      for (let i = 0; i < plen; i++) {
        const off = (pl[i] * P + c) * 2;
        nlo |= BADf[off]; nhi |= BADf[off + 1];
      }
      const size = L + 1;
      let slo = 0, shi = 0;
      for (let i = 0; i < L; i++) { const q = path_[i]; if (q < 32) slo |= 1 << q; else shi |= 1 << (q - 32); }
      if (c < 32) slo |= 1 << c; else shi |= 1 << (c - 32);
      const LM = lomask(P);
      const availLo = (~(slo | nlo) & LM) >>> 0, availHi = ((~(shi | nhi)) & HM) >>> 0;
      const avail = popcount49(availLo, availHi);
      prog.visited[size]++;
      nodesVisited++;
      if (size >= minSize) {
        prog.sizeCounts[size]++;
        if (bn >= CAPN - 2 || be >= CAPE - 20) {
          throw new Error(`buffer overflow in task ${t}: bn=${bn} be=${be} (task too large; increase CAPN/CAPE)`);
        }
        const idS = prog.nextId + bn;
        bufLo[bn] = slo; bufHi[bn] = shi;
        bufMeta[bn * 2] = size; bufMeta[bn * 2 + 1] = avail;
        bn++;
        if (size >= minSize + 1) {
          for (let i = 0; i < L; i++) { bufEi[be] = idS; bufEx[be] = path_[i]; be++; }
          bufEi[be] = idS; bufEx[be] = c; be++;
        }
      }
      if (size + avail < minSize) continue;
      path_[L] = c;
      const npl = pairList[L + 1];
      npl.set(pl.subarray(0, plen));
      let npn = plen;
      for (let i = 0; i < L; i++) npl[npn++] = pairIdx[path_[i] * P + c];
      pairLen[L + 1] = npn;
      L++;
      Blo[L] = nlo; Bhi[L] = nhi; nxt[L] = c + 1;
    }
    checkpoint(t);
    const now = Date.now();
    if (now - lastReport > 30000) {
      const rate = nodesVisited / ((now - t0) / 1000);
      console.log(`task ${t + 1}/${tasks.length} visited=${nodesVisited} rate=${rate.toFixed(0)}/s elapsed=${((now - t0) / 1000).toFixed(0)}s`);
      lastReport = now;
    }
    if (maxSeconds && (now - t0) / 1000 > maxSeconds) {
      console.log(`time budget reached at task ${t + 1}/${tasks.length}; checkpoint saved`);
      process.exit(0);
    }
  }
  console.log(`DONE all ${tasks.length} tasks. visited=${nodesVisited} totalMs=${Date.now() - t0}`);
  console.log('visited by size:', JSON.stringify(prog.visited));
  console.log('recorded by size:', JSON.stringify(prog.sizeCounts));
  fs.closeSync(fNL); fs.closeSync(fNH); fs.closeSync(fNM); fs.closeSync(fEI); fs.closeSync(fEX);
}

function analyze(N, minSize, outdir, kmin, kmax) {
  const P = N * N;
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
    // stable LSD radix sort of perm by key (nhi, nlo): passes on lo16(nlo), hi16(nlo), nhi(17 bits)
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
    // 3 passes: perm now holds sorted order iff src === perm after swap; ensure result in perm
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
  const results = {};
  const fEI = fs.openSync(path.join(outdir, 'eid.bin'), 'r');
  const fEX = fs.openSync(path.join(outdir, 'ex.bin'), 'r');
  const CH = 1 << 22;
  const eiBuf = new Uint32Array(CH), exBuf = new Uint8Array(CH);
  const klo = kmin || minSize, khi = kmax || maxSize;
  for (let k = klo; k <= khi; k++) {
    const uf = new Uint32Array(V);
    for (let i = 0; i < V; i++) uf[i] = i;
    const find = (x) => { while (uf[x] !== x) { uf[x] = uf[uf[x]]; x = uf[x]; } return x; };
    let missing = 0, used = 0;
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
    const compMembers = new Map();
    for (let i = 0; i < V; i++) {
      if (sizeOf(i) < k) continue;
      const r = find(i);
      compMembers.set(r, (compMembers.get(r) || 0) + 1);
    }
    let ncomp = 0, isolated = 0, largest = 0, vertices = 0;
    const compHist = new Map();
    for (const c of compMembers.values()) {
      ncomp++; if (c === 1) isolated++; if (c > largest) largest = c;
      compHist.set(c, (compHist.get(c) || 0) + 1);
    }
    for (let i = 0; i < V; i++) if (sizeOf(i) >= k) vertices++;
    const maxRoots = new Set();
    let maximaCount = 0;
    for (let i = 0; i < V; i++) if (sizeOf(i) === maxSize) { maximaCount++; maxRoots.add(find(i)); }
    const outsideBySize = {};
    for (let s = k + 1; s <= maxSize; s++) {
      let out = 0;
      for (let i = 0; i < V; i++) if (sizeOf(i) === s && !maxRoots.has(find(i))) out++;
      outsideBySize[s] = out;
    }
    const histOut = {};
    const keys = [...compHist.keys()].sort((a, b) => a - b);
    for (const key of keys) histOut[key] = compHist.get(key);
    results['G' + k] = { vertices, ncomp, largest, isolated, maxRoots: maxRoots.size, maximaCount, outsideBySize, missing, used, compHist: histOut };
    console.log(`G_${k}: vertices=${vertices} components=${ncomp} largest=${largest} isolated=${isolated} maximaIn=${maxRoots.size}/${maximaCount} outside=${JSON.stringify(outsideBySize)} missing=${missing}`);
  }
  fs.closeSync(fEI); fs.closeSync(fEX);
  const maximalBySize = {};
  const maximalWitnesses = {};
  for (let i = 0; i < V; i++) {
    if (addOf(i) === 0) {
      const s = sizeOf(i);
      maximalBySize[s] = (maximalBySize[s] || 0) + 1;
      if (!maximalWitnesses[s]) maximalWitnesses[s] = [];
      if (maximalWitnesses[s].length < 2) maximalWitnesses[s].push(maskToPoints(nlo[i], nhi[i], N));
    }
  }
  const sizeCounts = {};
  for (let i = 0; i < V; i++) { const s = sizeOf(i); sizeCounts[s] = (sizeCounts[s] || 0) + 1; }
  const maximaList = [];
  for (let i = 0; i < V && maximaList.length < 20; i++) if (sizeOf(i) === maxSize) maximaList.push(maskToPoints(nlo[i], nhi[i], N));
  const out = { N, minSize, V, E, maxSize, sizeCounts, maximalBySize, maximalWitnesses, maximaList, G: results, visitedCensus: prog.visited };
  fs.writeFileSync(path.join(outdir, 'analysis.json'), JSON.stringify(out));
  console.log('sizeCounts:', JSON.stringify(sizeCounts));
  console.log('maximalBySize:', JSON.stringify(maximalBySize));
  console.log('written analysis.json');
}

function badtest(N) {
  const { P, pairIdx, BADf } = buildBAD(N);
  let checked = 0, bad = 0;
  const px = new Int32Array(P), py = new Int32Array(P);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = y * N + x; px[i] = x; py[i] = y; }
  const s2 = new Int32Array(P);
  for (let i = 0; i < P; i++) s2[i] = px[i] * px[i] + py[i] * py[i];
  for (let a = 0; a < P; a++) for (let b = a + 1; b < P; b++) for (let c = b + 1; c < P; c++) for (let d = c + 1; d < P; d++) {
    // independent Leibniz 4x4 determinant over rows (s2,x,y,1)
    const M = [[s2[a], px[a], py[a], 1], [s2[b], px[b], py[b], 1], [s2[c], px[c], py[c], 1], [s2[d], px[d], py[d], 1]];
    const sub3 = (rows, cols) => {
      const m = rows.map(r => cols.map(cc => M[r][cc]));
      return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
           - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
           + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
    };
    const det = M[0][0] * sub3([1, 2, 3], [1, 2, 3]) - M[1][0] * sub3([0, 2, 3], [1, 2, 3])
              + M[2][0] * sub3([0, 1, 3], [1, 2, 3]) - M[3][0] * sub3([0, 1, 2], [1, 2, 3]);
    const forbidden = det === 0;
    const pi = pairIdx[a * P + b];
    const off = (pi * P + c) * 2;
    const inBad = (d < 32 ? (BADf[off] & (1 << d)) : (BADf[off + 1] & (1 << (d - 32)))) !== 0;
    checked++;
    if (inBad !== forbidden) { bad++; if (bad < 5) console.log('MISMATCH', a, b, c, d, inBad, forbidden); }
  }
  console.log(`badtest N=${N}: checked=${checked} mismatches=${bad}`);
}

const mode = process.argv[2];
if (mode === 'run') {
  run(+process.argv[3], +process.argv[4], process.argv[5], +(process.argv[6] || 0));
} else if (mode === 'analyze') {
  analyze(+process.argv[3], +process.argv[4], process.argv[5], +(process.argv[6]||0), +(process.argv[7]||0));
} else if (mode === 'badtest') {
  badtest(+process.argv[3]);
} else {
  console.log('usage: node g10.js run|analyze|badtest ...');
}
