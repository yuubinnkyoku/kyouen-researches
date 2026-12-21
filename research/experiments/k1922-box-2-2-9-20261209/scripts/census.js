// census.js — 3D箱の全安全集合を訪問するcanonical DFSによる極大センサス。
// 各点のblockCount（S内の他3点と組んで禁止組になる残り1点としての組数）を
// 増分更新し、unblockedFree===0 を極大性判定に使う（ノードあたりO(1)）。
// 出力: 安全集合数・極大サイズ別ヒストグラム・s（最小極大サイズ）・容量・
//       各サイズの最初の極大証人・runtime・quads数。
// 使用法: node census.js a b c [output.json]
'use strict';
const fs = require('fs');
const { points, enumerateQuads, buildPerPoint } = require('./boxlib.js');

const [A, B, C] = [parseInt(process.argv[2]), parseInt(process.argv[3]), parseInt(process.argv[4])];
const outPath = process.argv[5];
const pts = points(A, B, C);
const n = pts.length;
if (n > 64) throw new Error('n>64 unsupported');
const t0 = Date.now();
const quads = enumerateQuads(pts);
const qn = quads.length;
const { qArr, restLo, restHi } = buildPerPoint(pts, quads);

const inS = new Uint8Array(n);
const blockCount = new Int32Array(n);
let SLo = 0, SHi = 0;      // 現在の集合（2分割マスク）
let size = 0;
let unblockedFree = n;     // !inS && blockCount==0 の点数
let nodes = 0;
let maximalTotal = 0;
const hist = new Float64Array(n + 1);
const witness = {};        // size -> 点座標配列

function addPoint(p) {
  if (blockCount[p] === 0) unblockedFree--;   // pは自由点だった（inSでない保証: DFS内）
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

function dfs(next) {
  nodes++;
  if (unblockedFree === 0) {
    maximalTotal++;
    hist[size]++;
    if (!(size in witness)) {
      const w = [];
      for (let i = 0; i < n; i++) if (inS[i]) w.push(pts[i]);
      witness[size] = w;
    }
  }
  for (let p = next; p < n; p++) {
    if (!inS[p] && blockCount[p] === 0) {
      addPoint(p);
      dfs(p + 1);
      removePoint(p);
    }
  }
}

dfs(0);
const runtimeS = (Date.now() - t0) / 1000;
let sMin = null, cap = 0, maximalHist = {};
for (let k = 0; k <= n; k++) {
  if (hist[k] > 0) {
    maximalHist[k] = hist[k];
    if (sMin === null) sMin = k;
    cap = k;
  }
}
const result = {
  box: [A, B, C], n, quads: qn, safe_sets: nodes, maximal_total: maximalTotal,
  maximal_hist: maximalHist, s: sMin, capacity: cap,
  witnesses: witness, runtime_s: runtimeS,
};
console.log(JSON.stringify({ ...result, witnesses: '(see json)' }, null, 1));
if (outPath) fs.writeFileSync(outPath, JSON.stringify(result));
console.log('DONE');
