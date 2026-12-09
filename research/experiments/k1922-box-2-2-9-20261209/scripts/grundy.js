// grundy.js — 3D箱のGrundy値完全計算（canonical DFS + 開番地ハッシュ mex DP）。
// 順序の鍵（補題）: canonical（昇順列）DFSは列を辞書順で訪問する。Sの拡大S+pは
//   (i) p > max(S) ならSの子（Sのpost-order前に完了）、
//   (ii) p < max(S) なら辞書順でSより小さく、Sに入る前に完了済み。
//   よってpost-order評価時点で全てのg(S+p)が計算済みになる。
// ハッシュキー: マスク（n<=52ならdoubleで厳密）。mexは加可能点のg参照のみ。
// 出力: g(∅)・g_hist・max_g・単独局面g1（全点）・runtime。
// 使用法: node grundy.js a b c [output.json] [log2slots]
'use strict';
const fs = require('fs');
const { points, enumerateQuads, buildPerPoint } = require('./boxlib.js');

const [A, B, C] = [parseInt(process.argv[2]), parseInt(process.argv[3]), parseInt(process.argv[4])];
const outPath = process.argv[5];
const log2slots = process.argv[6] ? parseInt(process.argv[6]) : 26;
const pts = points(A, B, C);
const n = pts.length;
if (n > 52) throw new Error('n>52 unsupported (double mask)');
const t0 = Date.now();
const quads = enumerateQuads(pts);
const qn = quads.length;
const { qArr, restLo, restHi } = buildPerPoint(pts, quads);

const inS = new Uint8Array(n);
const blockCount = new Int32Array(n);
let SLo = 0, SHi = 0, size = 0, unblockedFree = n;
let nodes = 0;

// 開番地ハッシュ（キー=マスクのdouble、値=Grundy値）
const SLOTS = 2 ** log2slots;
const HMASK = SLOTS - 1;
const keyTab = new Float64Array(SLOTS);
const valTab = new Uint8Array(SLOTS);
const EMPTY = 0; // マスク0は空盤（必ず挿入される）なので、空スロット区別に valTab 側は使えない
// → keyTab を -1 (不可能なマスク) で埋めて空表現にする
keyTab.fill(-1);

function mix32(x) {
  x = Math.imul(x ^ (x >>> 16), 0x21f0aaad);
  x = Math.imul(x ^ (x >>> 15), 0x735a2d97);
  return (x ^ (x >>> 15)) >>> 0;
}
function hashOf(lo, hi) {
  return (mix32(lo) ^ Math.imul(mix32(hi), 0x9e3779b1)) & HMASK;
}
function put(mask, g) {
  let h = hashOf(mask % 4294967296, Math.floor(mask / 4294967296));
  while (keyTab[h] !== -1 && keyTab[h] !== mask) h = (h + 1) & HMASK;
  keyTab[h] = mask; valTab[h] = g;
}
function get(mask) {
  let h = hashOf(mask % 4294967296, Math.floor(mask / 4294967296));
  while (keyTab[h] !== -1) {
    if (keyTab[h] === mask) return valTab[h];
    h = (h + 1) & HMASK;
  }
  return 255; // 未挿入（内部エラー）
}

const seen = new Uint8Array(64);
function addPoint(p) {
  if (blockCount[p] === 0) unblockedFree--;
  inS[p] = true;
  if (p < 32) SLo |= (1 << p); else SHi |= (1 << (p - 32));
  size++;
  const qs = qArr[p], rlo = restLo[p], rhi = restHi[p], m = qs.length;
  for (let e = 0; e < m; e++) {
    if ((SLo & rlo[e]) === rlo[e] && (SHi & rhi[e]) === rhi[e]) {
      const q = qs[e];
      if (blockCount[q]++ === 0 && !inS[q]) unblockedFree--;
    }
  }
}
function removePoint(p) {
  const qs = qArr[p], rlo = restLo[p], rhi = restHi[p], m = qs.length;
  for (let e = 0; e < m; e++) {
    if ((SLo & rlo[e]) === rlo[e] && (SHi & rhi[e]) === rhi[e]) {
      const q = qs[e];
      if (--blockCount[q] === 0 && !inS[q]) unblockedFree++;
    }
  }
  inS[p] = false;
  if (p < 32) SLo &= ~(1 << p); else SHi &= ~(1 << (p - 32));
  size--;
  if (blockCount[p] === 0) unblockedFree++;
}

const gHist = {};
let maxG = 0;
const g1 = new Int32Array(n).fill(-1);

function dfs(next) {
  nodes++;
  for (let p = next; p < n; p++) {
    if (!inS[p] && blockCount[p] === 0) {
      addPoint(p);
      dfs(p + 1);
      removePoint(p);
    }
  }
  // post-order: mex over 加可能点（next未満も含む全点）
  let mex = 0;
  for (let p = 0; p < n; p++) {
    if (!inS[p] && blockCount[p] === 0) {
      let mLo = SLo, mHi = SHi;
      if (p < 32) mLo |= (1 << p); else mHi |= (1 << (p - 32));
      const mask = (mLo >>> 0) + mHi * 4294967296;
      const g = get(mask);
      if (g === 255) throw new Error('missing hash entry for extension, size=' + size);
      seen[g] = 1;
    }
  }
  while (seen[mex]) mex++;
  for (let k = 0; k <= n; k++) seen[k] = 0;
  if (mex > maxG) maxG = mex;
  gHist[mex] = (gHist[mex] || 0) + 1;
  const maskS = (SLo >>> 0) + SHi * 4294967296;
  put(maskS, mex);
  if (size === 1) { for (let p = 0; p < n; p++) if (inS[p]) g1[p] = mex; }
}

dfs(0);
const gEmpty = get(0);
const runtimeS = (Date.now() - t0) / 1000;
const gHistSorted = {};
Object.keys(gHist).map(Number).sort((a, b) => a - b).forEach(k => { gHistSorted[k] = gHist[k]; });
const result = {
  box: [A, B, C], n, quads: qn, safe_sets: nodes,
  g_empty: gEmpty, g_hist: gHistSorted, max_g: maxG,
  g_single: Array.from(g1), g_single_uniform: g1.every(v => v === g1[0]),
  runtime_s: runtimeS, log2slots,
};
console.log(JSON.stringify({ ...result, g_single: '(array)' }, null, 1));
if (outPath) fs.writeFileSync(outPath, JSON.stringify(result));
console.log('DONE');
