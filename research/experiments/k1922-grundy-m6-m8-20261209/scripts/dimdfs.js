'use strict';
// dimdfs.js — 3D曲線q=4ゲームの箱センサス（canonical DFS版・任意n）。
// dim_maximal_dfs.py（Python・公表実装）と同一の探索順序で全安全集合を
// ちょうど1回ずつ訪問し、極大サイズ別ヒストグラム・s・容量・guardセンサス
// （各極大の各空点の b・τ・G・二分法・size×ρ・証人）を計算する。
// Grundyは計算しない（2^n配列が要るため・dimgrundy_big.jsで別途計算）。
// 検証: (2,2,6)/(2,2,7) で公表値（DFS節点数=安全族サイズ・極大ヒストグラム・
// guard_226_234.json・dimbox.js出力）と完全一致要。
//
// 用法: node dimdfs.js <quads.json> [witnessOut.json]
const fs = require('fs');
const q = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const n = q.points;
if (n > 32) throw new Error('n>32 unsupported: JS bitmask truncates (the 2026-12-09 36-pt runs hit this and produced garbage: capacity non-monotone, |G|=2, dichotomy FAIL)');
const quads = q.quad_masks.map((m) => m | 0); // int32正規化（n=32でビット31が立つマスク対策）
const [A, B, C] = q.box;
const idxToPoint = (i) => [Math.floor(i / (B * C)), Math.floor((i % (B * C)) / C), (i % (B * C)) % C];
const pc16 = new Uint8Array(1 << 16);
for (let i = 1; i < (1 << 16); i++) pc16[i] = pc16[i >> 1] + (i & 1);
const popcount = (m) => pc16[m & 0xFFFF] + pc16[(m >>> 16) & 0xFFFF];

const at = Array.from({ length: n }, () => []);
for (const m of quads) for (let p = 0; p < n; p++) if ((m >>> p) & 1) at[p].push(m);

const t0 = Date.now();
let nodes = 0, maximalCount = 0;
const witnesses = {};
const maximalHist = {};
const guard = {
  block_points: 0, size_x_rho: {}, G_hist: {}, tau_hist: {}, b_hist: {},
  dichotomy_pass: true, witnesses: {}, b_max: 0,
};
const full = n === 32 ? (-1 >>> 0) : ((1 << n) - 1);

function guardAt(Sm, s) {
  // Sm: 極大安全マスク。全空点はブロック点（極大性）。
  let rho = 0;
  for (let p = 0; p < n; p++) {
    if ((Sm >>> p) & 1) continue;
    const ap = at[p];
    const triples = [];
    for (let i = 0; i < ap.length; i++) {
      const rest = ap[i] ^ (1 << p);
      if ((rest & Sm) === rest) triples.push(rest);
    }
    const b = triples.length;
    if (b === 0) { guard.dichotomy_pass = false; continue; }
    guard.block_points++;
    if (b > guard.b_max) guard.b_max = b;
    let Gm = full;
    for (let i = 0; i < b; i++) Gm &= triples[i];
    const gpop = popcount(Gm);
    if (gpop !== 0 && gpop !== 1 && gpop !== 3) guard.dichotomy_pass = false;
    let tau = 0;
    if (Gm !== 0) tau = 1;
    else {
      let stonesM = 0;
      for (let i = 0; i < b; i++) stonesM |= triples[i];
      const stones = [];
      for (let p2 = 0; p2 < n; p2++) if ((stonesM >>> p2) & 1) stones.push(1 << p2);
      const L = stones.length;
      outer:
      for (let r = 2; r <= Math.min(L, 6); r++) {
        const cur = [];
        (function rec(start, left) {
          if (tau) return;
          if (left === 0) {
            let hm = 0;
            for (const ix of cur) hm |= stones[ix];
            for (let i = 0; i < b; i++) if (!(hm & triples[i])) return;
            tau = r;
            return;
          }
          for (let i = start; i <= L - left; i++) { cur.push(i); rec(i + 1, left - 1); cur.pop(); if (tau) return; }
        })(0, r);
        if (tau) break outer;
      }
      if (tau === 0) tau = 7;
    }
    if (tau === 1 && Gm === 0) guard.dichotomy_pass = false;
    if (tau > 1 && Gm !== 0) guard.dichotomy_pass = false;
    guard.G_hist[gpop] = (guard.G_hist[gpop] || 0) + 1;
    guard.tau_hist[tau] = (guard.tau_hist[tau] || 0) + 1;
    guard.b_hist[b] = (guard.b_hist[b] || 0) + 1;
    if (tau > rho) rho = tau;
    if (tau >= 3) {
      const wk = 'rho' + tau;
      if (!guard.witnesses[wk]) guard.witnesses[wk] = {};
      if (!guard.witnesses[wk]['size' + s]) {
        guard.witnesses[wk]['size' + s] = { S: maskPts(Sm), p: idxToPoint(p), b };
      }
    }
  }
  const key = s + ',' + rho;
  guard.size_x_rho[key] = (guard.size_x_rho[key] || 0) + 1;
}
function maskPts(m) { const r = []; for (let i = 0; i < n; i++) if ((m >>> i) & 1) r.push(idxToPoint(i)); return r; }

function safeAdd(Sm, i) {
  const ai = at[i];
  const Si = Sm | (1 << i);
  for (let k = 0; k < ai.length; k++) if ((ai[k] & Si) === ai[k]) return false;
  return true;
}
function dfs(Sm, last, size) {
  nodes++;
  if ((nodes & 0xFFFFF) === 0) console.error(`t=${((Date.now()-t0)/1000).toFixed(0)}s nodes=${nodes} maximal=${maximalCount}`);
  let has = false;
  const exts = [];
  for (let i = 0; i < n; i++) {
    if ((Sm >>> i) & 1) continue;
    if (safeAdd(Sm, i)) { has = true; if (i > last) exts.push(i); }
  }
  if (!has) {
    maximalCount++;
    maximalHist[size] = (maximalHist[size] || 0) + 1;
    if (!witnesses[size]) witnesses[size] = maskPts(Sm);
    guardAt(Sm, size);
    return;
  }
  for (const i of exts) dfs(Sm | (1 << i), i, size + 1);
}
dfs(0, -1, 0);
const sizes = Object.keys(maximalHist).map(Number);
const out = {
  box: q.box, points: n, forbidden_quads: q.forbidden_quads,
  dfs_nodes: nodes, safe_positions: nodes,
  maximal_sizes: maximalHist, maximal_total: maximalCount,
  witnesses: witnesses,
  s: Math.min(...sizes), capacity: Math.max(...sizes),
  guard, runtime_s: +((Date.now() - t0) / 1000).toFixed(1),
};
console.log(JSON.stringify(out));
