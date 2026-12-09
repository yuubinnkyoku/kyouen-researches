'use strict';
// dimgrundy_big.js — 3D曲線q=4ゲーム・大きい箱（n≤32）のGrundy DP。
// 2^n配列が作れない大きい箱向け: canonical DFSで全安全マスクを列挙し
// （dimdfs.jsと同一の探索・int32正規化済みquad）、開番地ハッシュで
// 降順mex DP: g(S) = mex{ g(S+p) : p∉S, S+p安全 }。
// 出力: g(∅)・g_hist・max_g・全1点局面のg・safe数。
// 検証: (2,2,7)でdimbox.js（全マスク配列版・公表値較正済み）と
// g(∅)・g_histが完全一致要。
//
// 用法: node dimgrundy_big.js <quads.json>
const fs = require('fs');
const q = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const n = q.points;
if (n > 32) throw new Error('n too large');
const quads = q.quad_masks.map((m) => m | 0);
const [A, B, C] = q.box;
const idxToPoint = (i) => [Math.floor(i / (B * C)), Math.floor((i % (B * C)) / C), (i % (B * C)) % C];

const at = Array.from({ length: n }, () => []);
for (const m of quads) for (let p = 0; p < n; p++) if ((m >>> p) & 1) at[p].push(m);

const t0 = Date.now();
// ---- DFS: collect all safe masks ----
let masksF = new Uint32Array(1 << 24);
let maskCount = 0;
function safeAdd(Sm, i) {
  const ai = at[i];
  const Si = Sm | (1 << i);
  for (let k = 0; k < ai.length; k++) if ((ai[k] & Si) === ai[k]) return false;
  return true;
}
function dfs(Sm, last) {
  if (maskCount >= masksF.length) {
    const grown = new Uint32Array(masksF.length * 2);
    grown.set(masksF);
    masksF = grown;
  }
  masksF[maskCount++] = Sm >>> 0;
  for (let i = last + 1; i < n; i++) {
    if (safeAdd(Sm, i)) dfs(Sm | (1 << i), i);
  }
}
dfs(0, -1);
const all = masksF.subarray(0, maskCount);
console.error(`dfs done t=${((Date.now()-t0)/1000).toFixed(0)}s safe=${maskCount}`);
// sort ascending, iterate descending
all.sort();
// ---- open-addressing hash: key=mask(uint32), val=g ----
const cap = 1 << 24; // 16.7M slots
const EMPTY = 0xFFFFFFFF;
const hkey = new Uint32Array(cap).fill(EMPTY);
const hval = new Uint8Array(cap);
function probe(m) {
  let h = (m ^ (m >>> 15)) & (cap - 1);
  for (;;) {
    const k = hkey[h];
    if (k === m) return h;
    if (k === EMPTY) return -1;
    h = (h + 1) & (cap - 1);
  }
}
function insert(m, v) {
  let h = (m ^ (m >>> 15)) & (cap - 1);
  for (;;) {
    if (hkey[h] === m) { hval[h] = v; return; }
    if (hkey[h] === EMPTY) { hkey[h] = m; hval[h] = v; return; }
    h = (h + 1) & (cap - 1);
  }
}
// ---- descending mex DP ----
const gHist = new Float64Array(n + 2);
let gEmpty = -1;
for (let idx = maskCount - 1; idx >= 0; idx--) {
  const m = all[idx];
  let seen = 0;
  for (let p = 0; p < n; p++) {
    if ((m >>> p) & 1) continue;
    const cm = (m | (1 << p)) >>> 0;
    const h = probe(cm);
    if (h >= 0) seen |= 1 << hval[h];
  }
  let v = 0; while ((seen >>> v) & 1) v++;
  insert(m, v);
  gHist[v]++;
  if (m === 0) gEmpty = v;
}
const gHistO = {};
for (let v = 0; v <= n; v++) if (gHist[v] > 0) gHistO[v] = gHist[v];
// single-point g values
const g1 = {};
for (let p = 0; p < n; p++) { const h = probe((1 << p) >>> 0); g1[JSON.stringify(idxToPoint(p))] = h >= 0 ? hval[h] : -1; }
console.log(JSON.stringify({
  box: q.box, points: n, forbidden_quads: q.forbidden_quads,
  safe_positions: maskCount, g_empty: gEmpty, g_hist: gHistO,
  max_g: Math.max(...Object.keys(gHistO).map(Number)), g_single: g1,
  runtime_s: +((Date.now() - t0) / 1000).toFixed(1),
}));
