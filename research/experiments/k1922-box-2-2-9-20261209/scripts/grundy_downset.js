// grundy_downset.js — 点p0を含む安全集合のdown-setに限定したGrundy DP（独立検証用）。
// grundy.jsとの差異: マスクはNumberの2**i算術（bit演算・分割マスク不使用）・
// メモはMap（開番地Float64ハッシュ不使用）・列挙はp0除去後の35点でcanonical。
// 出力: g({p0})・down-set内のgヒストグラム・ノード数。
// 使用法: node grundy_downset.js a b c x y z
'use strict';
const { points, enumerateQuads, buildPerPoint } = require('./boxlib.js');

const [A, B, C] = [parseInt(process.argv[2]), parseInt(process.argv[3]), parseInt(process.argv[4])];
const [px, py, pz] = [parseInt(process.argv[5]), parseInt(process.argv[6]), parseInt(process.argv[7])];
const pts = points(A, B, C);
const n0 = pts.length;
const p0 = pts.findIndex(p => p[0] === px && p[1] === py && p[2] === pz);
if (p0 < 0) throw new Error('point not found');
const t0 = Date.now();
const quads = enumerateQuads(pts);
const { qArr, restLo, restHi } = buildPerPoint(pts, quads);

// 35点のリスト（p0除去）。newIdx: 元idx -> 新idx or -1
const remap = new Int32Array(n0).fill(-1);
const order = [];
for (let i = 0; i < n0; i++) if (i !== p0) { remap[i] = order.length; order.push(i); }
const n = order.length;

const inS = new Uint8Array(n0);   // 元インデックスで管理
const blockCount = new Int32Array(n0);
let SLo = 0, SHi = 0, unblockedFree = n0;
let nodes = 0;
const memo = new Map();  // Number mask -> g
const POW2 = []; for (let i = 0; i < n; i++) POW2.push(2 ** i);
let maskS = 0; // Number mask（新インデックス）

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
  // post-order: mex over 加可能点（p0以外・全点）
  let mex = 0;
  for (let k = 0; k < n; k++) {
    const orig = order[k];
    if (!inS[orig] && blockCount[orig] === 0) {
      const g = memo.get(maskS + POW2[k]);
      if (g === undefined) throw new Error('missing memo entry, mask=' + (maskS + POW2[k]));
      seen[g] = 1;
    }
  }
  while (seen[mex]) mex++;
  for (let k = 0; k <= n; k++) seen[k] = 0;
  gHist[mex] = (gHist[mex] || 0) + 1;
  memo.set(maskS, mex);
}

// p0を先に加えてから、残り35点のdown-setを列挙
addPoint(p0);
dfs(0);
const g1 = memo.get(0);
const runtimeS = (Date.now() - t0) / 1000;
const histSum = Object.values(gHist).reduce((a, b) => a + b, 0);
console.log(JSON.stringify({
  box: [A, B, C], p0: [px, py, pz], downset_nodes: nodes,
  g_single: g1, g_hist_downset: gHist, hist_sum: histSum, runtime_s: runtimeS,
}));
console.log('DONE');
