// grundy_downset3.js — 点p0を含む安全集合のdown-set限定Grundy DP（コンパクトハッシュ版）。
// grundy_downset.js（Map版・公表）・grundy_downset2.js（Float64開番地版・公表）と
// 同じ数学: p0を先に加え、残り点のcanonical DFSでdown-setを列挙しpost-order mex。
// 差異はメモリ backend のみ: Uint32 keyLo + Uint16 keyHiVal（mask_hi<<4|g）の
// 6バイト/slot開番地ハッシュ。log2slots 27 = 805MB（2^27*6B）で42点箱が
// cgroup約1.09GB環境に収まる（downset2のFloat64 8B+Uint8 1B=9B/slotでは
// 2^27で1.15GB+でOOM）。有効範囲: n<=44（mask_hi*16<2^16）・g<=15。
// 空slot=(0xFFFFFFFF,0xFFFF)はn<=44で本キーと衝突しない（全ビット立ちは
// 禁止組を含みdown-setになり得ない）。
// 較正: (2,2,9)公表5軌道代表（downset3_calib_2_2_9.json）・(2,2,10) z0
// （downset3_calib_2_2_10.json）がdownset_nodes・g_single・g_hist_downset
// 全一致。(2,3,7) rep(0,1,3)二重実行はruntime以外完全一致。
// 使用法: node grundy_downset3.js a b c x y z [log2slots]
'use strict';
const { points, enumerateQuads, buildPerPoint } = require('./boxlib.js');

const [A, B, C] = [parseInt(process.argv[2]), parseInt(process.argv[3]), parseInt(process.argv[4])];
const [px, py, pz] = [parseInt(process.argv[5]), parseInt(process.argv[6]), parseInt(process.argv[7])];
const log2slots = process.argv[8] ? parseInt(process.argv[8]) : 27;
const pts = points(A, B, C);
const n0 = pts.length;
if (n0 > 52) throw new Error('n>52 unsupported (double mask)');
const p0 = pts.findIndex(p => p[0] === px && p[1] === py && p[2] === pz);
if (p0 < 0) throw new Error('point not found');
const t0 = Date.now();
const quads = enumerateQuads(pts);
const { qArr, restLo, restHi } = buildPerPoint(pts, quads);

const remap = new Int32Array(n0).fill(-1);
const order = [];
for (let i = 0; i < n0; i++) if (i !== p0) { remap[i] = order.length; order.push(i); }
const n = order.length;

const inS = new Uint8Array(n0);
const blockCount = new Int32Array(n0);
let SLo = 0, SHi = 0, unblockedFree = n0;
let nodes = 0;

const SLOTS = 2 ** log2slots;
const HMASK = SLOTS - 1;
// compact backend: keyLo (Uint32, low 32 bits of the mask) + keyHiVal (Uint16: mask_hi<<4 | g).
// valid for n <= 44 (mask_hi*16 < 2^16) and g <= 15. empty slot = (0xFFFFFFFF, 0xFFFF).
const keyLo = new Uint32Array(SLOTS).fill(0xFFFFFFFF);
const keyHiVal = new Uint16Array(SLOTS).fill(0xFFFF);

function mix32(x) {
  x = Math.imul(x ^ (x >>> 16), 0x21f0aaad);
  x = Math.imul(x ^ (x >>> 15), 0x735a2d97);
  return (x ^ (x >>> 15)) >>> 0;
}
function hashOf(mask) {
  return (mix32(mask % 4294967296) ^ Math.imul(mix32(Math.floor(mask / 4294967296)), 0x9e3779b1)) & HMASK;
}
function put(mask, g) {
  const lo = mask % 4294967296;
  const hi = (mask - lo) / 4294967296;
  const hv = hi * 16 + g;
  let h = hashOf(mask);
  while (!(keyLo[h] === 0xFFFFFFFF && keyHiVal[h] === 0xFFFF) && !(keyLo[h] === lo && (keyHiVal[h] >> 4) === hi)) h = (h + 1) & HMASK;
  keyLo[h] = lo; keyHiVal[h] = hv;
}
function get(mask) {
  const lo = mask % 4294967296;
  const hi = (mask - lo) / 4294967296;
  let h = hashOf(mask);
  for (;;) {
    const kl = keyLo[h];
    if (kl === 0xFFFFFFFF && keyHiVal[h] === 0xFFFF) return 255; // empty
    if (kl === lo) {
      const hv = keyHiVal[h];
      if ((hv >> 4) === hi) return hv & 15;
    }
    h = (h + 1) & HMASK;
  }
}

const POW2 = []; for (let i = 0; i < n; i++) POW2.push(2 ** i);

function addPoint(orig) {
  if (blockCount[orig] === 0) unblockedFree--;
  inS[orig] = true;
  if (orig < 32) SLo |= (1 << orig); else SHi |= (1 << (orig - 32));
  const qs = qArr[orig], rlo = restLo[orig], rhi = restHi[orig], m = qs.length;
  for (let e = 0; e < m; e++) {
    if ((SLo & rlo[e]) === rlo[e] && (SHi & rhi[e]) === rhi[e]) {
      const q = qs[e];
      if (blockCount[q]++ === 0 && !inS[q]) unblockedFree--;
    }
  }
}
function removePoint(orig) {
  const qs = qArr[orig], rlo = restLo[orig], rhi = restHi[orig], m = qs.length;
  for (let e = 0; e < m; e++) {
    if ((SLo & rlo[e]) === rlo[e] && (SHi & rhi[e]) === rhi[e]) {
      const q = qs[e];
      if (--blockCount[q] === 0 && !inS[q]) unblockedFree++;
    }
  }
  inS[orig] = false;
  if (orig < 32) SLo &= ~(1 << orig); else SHi &= ~(1 << (orig - 32));
  if (blockCount[orig] === 0) unblockedFree++;
}

const gHist = {};
const seen = new Uint8Array(64);
let maskS = 0; // Number mask（新インデックス・p0は含まれない）

function dfs(next) {
  nodes++;
  for (let k = next; k < n; k++) {
    const orig = order[k];
    if (!inS[orig] && blockCount[orig] === 0) {
      addPoint(orig);
      maskS += POW2[k];
      dfs(k + 1);
      maskS -= POW2[k];
      removePoint(orig);
    }
  }
  // post-order mex（p0以外の加可能点）
  let mex = 0;
  for (let k = 0; k < n; k++) {
    const orig = order[k];
    if (!inS[orig] && blockCount[orig] === 0) {
      const g = get(maskS + POW2[k]);
      if (g === 255) throw new Error('missing hash entry, mask=' + (maskS + POW2[k]));
      seen[g] = 1;
    }
  }
  while (seen[mex]) mex++;
  for (let k = 0; k <= n; k++) seen[k] = 0;
  gHist[mex] = (gHist[mex] || 0) + 1;
  put(maskS, mex);
}

addPoint(p0);
dfs(0);
const g1 = get(0);
const runtimeS = (Date.now() - t0) / 1000;
const histSum = Object.values(gHist).reduce((a, b) => a + b, 0);
console.log(JSON.stringify({
  box: [A, B, C], p0: [px, py, pz], downset_nodes: nodes,
  g_single: g1, g_hist_downset: gHist, hist_sum: histSum,
  runtime_s: runtimeS, log2slots,
}));
console.log('DONE');
