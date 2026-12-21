#!/usr/bin/env node
'use strict';
// G_9 bridge analysis for 7x7 without holding the 82.5M size-9 layer in RAM.
// G_9 connectivity = G_10 components (on size>=10 vertices, from n7 dataset)
//   + "9-bridges": pairs of size-10 subsets sharing a 9-subset.
// Size-9 vertices attach to their extensions' components; maximal-9s are isolated.
// usage: node g9bridge.js n7dir
const fs = require('fs');
const path = require('path');

const N = 7, P = 49, MIN10 = 10;
const outdir = process.argv[2] || 'n7';
const prog = JSON.parse(fs.readFileSync(path.join(outdir, 'progress.json'), 'utf8'));
const V = prog.nextId, E = prog.nextEdge;
console.log(`V=${V} E=${E}`);

// ---------- BAD table (same as g10.js) ----------
function det3(a, b, c, d, e, f, g, h, i) {
  return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g);
}
function buildBAD(N, P) {
  const px = new Int32Array(P), py = new Int32Array(P);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = y * N + x; px[i] = x; py[i] = y; }
  const s2 = new Int32Array(P);
  for (let i = 0; i < P; i++) s2[i] = px[i] * px[i] + py[i] * py[i];
  const pairIdx = new Uint32Array(P * P);
  let np = 0;
  for (let a = 0; a < P; a++) for (let b = a + 1; b < P; b++) { pairIdx[a * P + b] = np; pairIdx[b * P + a] = np; np++; }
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
  return { pairIdx, BADf };
}
const PC16 = new Uint8Array(65536);
for (let i = 1; i < 65536; i++) PC16[i] = PC16[i >> 1] + (i & 1);
function popcount(lo, hi) {
  return PC16[lo & 0xffff] + PC16[(lo >>> 16) & 0xffff] + PC16[hi & 0xffff] + PC16[(hi >>> 16) & 0x1ffff];
}
const HM = (1 << 17) - 1;

// ---------- phase 1: G_10 union-find over size>=10 vertices ----------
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
const uf = new Uint32Array(V);
for (let i = 0; i < V; i++) uf[i] = i;
const find = (x) => { while (uf[x] !== x) { uf[x] = uf[uf[x]]; x = uf[x]; } return x; };
{
  const perm = new Uint32Array(V);
  for (let i = 0; i < V; i++) perm[i] = i;
  console.time('radix');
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
  console.timeEnd('radix');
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
  console.time('g10edges');
  const CH = 1 << 22;
  const ei = new Uint32Array(CH), ex = new Uint8Array(CH);
  const fEI = fs.openSync(path.join(outdir, 'eid.bin'), 'r');
  const fEX = fs.openSync(path.join(outdir, 'ex.bin'), 'r');
  let missing = 0;
  for (let off = 0; off < E; off += CH) {
    const len = Math.min(CH, E - off);
    fs.readSync(fEI, Buffer.from(ei.buffer, 0, len * 4), 0, len * 4, off * 4);
    fs.readSync(fEX, Buffer.from(ex.buffer, 0, len), 0, len, off);
    for (let i = 0; i < len; i++) {
      const idS = ei[i];
      if (sizeOf(idS) < 11) continue;
      const x = ex[i];
      const lo = (nlo[idS] ^ (x < 32 ? (1 << x) : 0)) >>> 0;
      const hi = (nhi[idS] ^ (x < 32 ? 0 : (1 << (x - 32)))) >>> 0;
      const pos = bsearch(lo, hi);
      if (pos < 0) { missing++; continue; }
      uf[find(idS)] = find(perm[pos]);
    }
  }
  fs.closeSync(fEI); fs.closeSync(fEX);
  console.timeEnd('g10edges');
  if (missing) { console.error('MISSING EDGES:', missing); process.exit(1); }
}
// main G_10 root
let mainRoot = -1;
for (let i = 0; i < V; i++) if (sizeOf(i) === 14) { mainRoot = find(i); break; }
console.log('G_10 mainRoot set:', mainRoot);

// free nmeta; keep nlo/nhi (needed for hash keys and size via popcount)
// (nmeta is a closure capture via sizeOf; we just stop using it)

// ---------- hash table over size-10 vertices ----------
console.time('hashbuild');
const HCAP = 1 << 25; // 33.5M slots for 23.48M keys (load 0.70)
const hkey = new Float64Array(HCAP);
const hval = new Uint32Array(HCAP);
let hcount = 0;
function hput(lo, hi, id) {
  let h = ((lo * 0x9E3779B1) ^ (hi * 0x85EBCA6B)) >>> 0;
  let i = h & (HCAP - 1);
  const key = lo + hi * 4294967296;
  while (hkey[i] !== 0) {
    if (hkey[i] === key) throw new Error('duplicate key');
    i = (i + 1) & (HCAP - 1);
  }
  hkey[i] = key; hval[i] = id;
  hcount++;
}
function hget(lo, hi) {
  let h = ((lo * 0x9E3779B1) ^ (hi * 0x85EBCA6B)) >>> 0;
  let i = h & (HCAP - 1);
  const key = lo + hi * 4294967296;
  while (hkey[i] !== 0) {
    if (hkey[i] === key) return hval[i];
    i = (i + 1) & (HCAP - 1);
  }
  return -1;
}
for (let i = 0; i < V; i++) {
  if (sizeOf(i) === 10) hput(nlo[i], nhi[i], i);
}
console.timeEnd('hashbuild');
console.log('hash entries:', hcount, '(expect 23478868)');

// ---------- DFS over 9-subsets with bridge union (pass A) and stats (single pass) ----------
const { pairIdx, BADf } = buildBAD(N, P);
const path_ = new Int32Array(P + 2);
const Blo = new Uint32Array(P + 3), Bhi = new Uint32Array(P + 3);
const nxt = new Int32Array(P + 3);
const maxPairs = P * (P - 1) / 2 + 8;
const pairList = [];
for (let i = 0; i <= P + 3; i++) pairList.push(new Int32Array(maxPairs));
const pairLen = new Int32Array(P + 3);

let count9 = 0, maximal9 = 0, bridgeUnions = 0;
const total9 = new Uint32Array(V); // per-root: >=10 members + attached 9s (filled after pass A)
console.time('passA');
for (let a = 0; a < P; a++) for (let b = a + 1; b < P; b++) {
  path_[0] = a; path_[1] = b;
  Blo[2] = 0; Bhi[2] = 0; nxt[2] = b + 1;
  pairLen[2] = 1; pairList[2][0] = pairIdx[a * P + b];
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
    let nlo_ = blo, nhi_ = bhi;
    const pl = pairList[L], plen = pairLen[L];
    for (let i = 0; i < plen; i++) {
      const off = (pl[i] * P + c) * 2;
      nlo_ |= BADf[off]; nhi_ |= BADf[off + 1];
    }
    const size = L + 1;
    let slo = 0, shi = 0;
    for (let i = 0; i < L; i++) { const q = path_[i]; if (q < 32) slo |= 1 << q; else shi |= 1 << (q - 32); }
    if (c < 32) slo |= 1 << c; else shi |= 1 << (c - 32);
    const availLo = (~(slo | nlo_)) >>> 0, availHi = ((~(shi | nhi_)) & HM) >>> 0;
    const avail = popcount(availLo, availHi);
    if (size === 9) {
      count9++;
      if (avail === 0) { maximal9++; }
      else {
        // extensions: R+x for x in avail; union their roots; attach R
        let r0 = -1;
        for (let x = 0; x < P; x++) {
          const inAvail = x < 32 ? (availLo & (1 << x)) : (availHi & (1 << (x - 32)));
          if (!inAvail) continue;
          const elo = (slo ^ (x < 32 ? (1 << x) : 0)) >>> 0;
          const ehi = (shi ^ (x < 32 ? 0 : (1 << (x - 32)))) >>> 0;
          const id = hget(elo, ehi);
          if (id < 0) { console.error('HASH MISS'); process.exit(1); }
          const r = find(id);
          if (r0 < 0) r0 = r;
          else if (r !== r0) { uf[r] = r0; bridgeUnions++; }
        }
      }
      continue; // never descend past size 9
    }
    if (size + avail < 9) continue;
    path_[L] = c;
    const npl = pairList[L + 1];
    npl.set(pl.subarray(0, plen));
    let npn = plen;
    for (let i = 0; i < L; i++) npl[npn++] = pairIdx[path_[i] * P + c];
    pairLen[L + 1] = npn;
    L++;
    Blo[L] = nlo_; Bhi[L] = nhi_; nxt[L] = c + 1;
  }
}
console.timeEnd('passA');
for (let i = 0; i < V; i++) total9[find(i)]++; // >=10 members by post-union root
console.log('size-9 subsets:', count9, '(expect 55173324)');
console.log('maximal-9:', maximal9);
console.log('bridge unions:', bridgeUnions);

// ---------- pass B: attach 9s correctly (post-union roots) and final stats ----------
// re-walk 9-subsets; for each non-maximal R, root = find(first extension); total9[root]++
{
  let attached = 0;
  for (let a = 0; a < P; a++) for (let b = a + 1; b < P; b++) {
    path_[0] = a; path_[1] = b;
    Blo[2] = 0; Bhi[2] = 0; nxt[2] = b + 1;
    pairLen[2] = 1; pairList[2][0] = pairIdx[a * P + b];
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
      let nlo_ = blo, nhi_ = bhi;
      const pl = pairList[L], plen = pairLen[L];
      for (let i = 0; i < plen; i++) {
        const off = (pl[i] * P + c) * 2;
        nlo_ |= BADf[off]; nhi_ |= BADf[off + 1];
      }
      const size = L + 1;
      let slo = 0, shi = 0;
      for (let i = 0; i < L; i++) { const q = path_[i]; if (q < 32) slo |= 1 << q; else shi |= 1 << (q - 32); }
      if (c < 32) slo |= 1 << c; else shi |= 1 << (c - 32);
      const availLo = (~(slo | nlo_)) >>> 0, availHi = ((~(shi | nhi_)) & HM) >>> 0;
      const avail = popcount(availLo, availHi);
      if (size === 9) {
        if (avail > 0) {
          // find first extension's post-union root
          let r0 = -1;
          for (let x = 0; x < P; x++) {
            const inAvail = x < 32 ? (availLo & (1 << x)) : (availHi & (1 << (x - 32)));
            if (!inAvail) continue;
            const elo = (slo ^ (x < 32 ? (1 << x) : 0)) >>> 0;
            const ehi = (shi ^ (x < 32 ? 0 : (1 << (x - 32)))) >>> 0;
            const id = hget(elo, ehi);
            r0 = find(id);
            break;
          }
          total9[r0]++;
          attached++;
        }
        continue;
      }
      if (size + avail < 9) continue;
      path_[L] = c;
      const npl = pairList[L + 1];
      npl.set(pl.subarray(0, plen));
      let npn = plen;
      for (let i = 0; i < L; i++) npl[npn++] = pairIdx[path_[i] * P + c];
      pairLen[L + 1] = npn;
      L++;
      Blo[L] = nlo_; Bhi[L] = nhi_; nxt[L] = c + 1;
    }
  }
  console.log('attached 9s (non-maximal):', attached, '(expect', count9 - maximal9, ')');
}

// ---------- final aggregation ----------
mainRoot = find(mainRoot);
const mainSize9 = total9[mainRoot];
let ncomp9 = 0, isolated9 = maximal9;
const hist = new Map();
for (let i = 0; i < V; i++) {
  if (uf[i] === i && total9[i] > 0) {
    ncomp9++;
    const s = total9[i];
    hist.set(s, (hist.get(s) || 0) + 1);
  }
}
ncomp9 += maximal9; // isolated maximal-9s (not in uf/total9)
console.log('G_9: main component size =', mainSize9, '(of', V + count9, 'vertices)');
console.log('G_9: components =', ncomp9, ' (incl.', maximal9, 'isolated maximal-9)');
const top = [...hist.entries()].sort((a, b) => b[0] - a[0]).slice(0, 12);
console.log('largest component sizes:', top.map(x => x[0] + 'x' + x[1]).join(', '));
// outside-by-size for G_9 main
const outsideBySize = {};
for (let i = 0; i < V; i++) {
  const s = popcount(nlo[i], nhi[i]);
  if (s >= 10 && find(i) !== mainRoot) outsideBySize[s] = (outsideBySize[s] || 0) + 1;
}
console.log('G_9 outside-main by size (>=10):', JSON.stringify(outsideBySize));
const res = {
  V10: V, count9, maximal9, bridgeUnions, mainSize9, ncomp9,
  totalG9Vertices: V + count9,
  outsideBySize,
  histTop: top,
};
fs.writeFileSync(path.join(outdir, 'g9bridge.json'), JSON.stringify(res, null, 1));
console.log('written g9bridge.json');
