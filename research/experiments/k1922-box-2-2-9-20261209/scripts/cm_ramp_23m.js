#!/usr/bin/env node
// cm_ramp_23m.js — K1934: C(m)のランプ関数分解・ノルム方程式構造の自己完結実装
// (B(2,3,m) のC型禁止組。K1933のalg計数表 m=3..30 との独立経路照合が主目的)
//
// 定理（詳細はitem K1934）:
//   C(m) = 2*Sum_{(D,X,Y) in MID} max(0, m-h) + 4*Sum_{(D,X,Y) in EDGE} max(0, m-h)
//   h(D,X,Y) = (max(D,X,Y)+max(D,-X,-Y))/2
//   MID  = {(D,X,Y): D>=2, X^2+Y^2 = 2D^2-8}   (mid・2平方和・有限)
//   EDGE = {(D,X,Y): D>=1, 2X^2-Y^2 = D^2+8}   (edge・ペル型・|X|,|Y|<=2mで有限)
//   mid可解 <=> D^2-4が2平方和 (p=3 mod 4偶数乗・D≡0 mod 4は不可)
//   edge可解 <=> D^2+8がZ[sqrt2]ノルム (p=3,5 mod 8偶数乗)
//   |S(D)| = r2(D^2-4)
//
// 使用法: node cm_ramp_23m.js [mode]
//   mode=verify (default): ランプC(m) vs 出版表 m=3..30 + Q(m)全照合
//   mode=full: 上記 + M/E/C/Q表 m=3..40 + 可解D表(判定基準 vs 直接探索, D<=120)
//              + 啓動スケジュール（差分列の完全説明）
//
// 実行環境の開示: bashツール不通（プラットフォームDBエラー・~05:04Z〜）のため、
// 本セッションでは同一V8のTSサンドボックスで本ファイルと同一ロジックを
// m単位分割実行した（決定論的・結果はcm_ramp_23m.log）。
// 通常環境では node scripts/cm_ramp_23m.js full で再現可能。
'use strict';
const isq = (n) => { if (n < 0) return -1; const r = Math.round(Math.sqrt(n)); return r * r === n ? r : -1; };

// ---- 判定基準 ----
const sum2sq = (n) => { let m = n; while (m % 2 === 0) m /= 2;
  for (let p = 3; p * p <= m; p += 2) { if (m % p === 0) { let e = 0;
    while (m % p === 0) { m /= p; e++; } if (p % 4 === 3 && e % 2) return false; } }
  if (m > 1 && m % 4 === 3) return false; return true; };
const zsqrt2norm = (n) => { let m = n;
  for (let p = 2; p * p <= m; p++) { if (m % p === 0) { let e = 0;
    while (m % p === 0) { m /= p; e++; } if ((p % 8 === 3 || p % 8 === 5) && e % 2) return false; } }
  if (m > 1 && (m % 8 === 3 || m % 8 === 5)) return false; return true; };

// ---- ランプ表 (D<=DMAX, |X|<=2*MMAX) ----
const buildTrips = (DMAX, XMAX) => {
  const mid = [], edge = [];
  for (let D = 2; D <= DMAX; D++) { const n = D * D - 4;
    for (let U = 0; U <= D; U++) { const V = isq(n - U * U); if (V < 0) continue;
      for (const su of [1, -1]) for (const sv of [1, -1]) {
        if (U === 0 && su < 0) continue; if (V === 0 && sv < 0) continue;
        const X = su * U + sv * V, Y = su * U - sv * V;
        mid.push({ D, X, Y, h: (Math.max(D, X, Y) + Math.max(D, -X, -Y)) / 2 }); } } }
  for (let D = 1; D <= DMAX; D++) { const N = D * D + 8;
    for (let X = -XMAX; X <= XMAX; X++) { const Y = isq(2 * X * X - N); if (Y < 0) continue;
      edge.push({ D, X, Y, h: (Math.max(D, X, Y) + Math.max(D, -X, -Y)) / 2 });
      if (Y > 0) edge.push({ D, X, Y: -Y, h: (Math.max(D, X, -Y) + Math.max(D, -X, Y)) / 2 }); } }
  return { mid, edge };
};
const ME = (mid, edge, m) => { let M = 0, E = 0;
  for (const t of mid) if (t.h <= m - 1) M += m - t.h;
  for (const t of edge) if (t.h <= m - 1) E += m - t.h; return { M, E }; };
const Qof = (m, C) => { const cnt = new Array(2 * m).fill(0);
  for (let a = 0; a < m; a++) for (let b = a + 1; b < m; b++) cnt[a + b]++;
  let SN = 0; for (const c of cnt) SN += c * c;
  let Cm4 = 1; for (let i = 0; i < 4; i++) Cm4 = Cm4 * (m - i) / (i + 1);
  return 6 * Cm4 + 15 * SN + C + 6 * m * m + 9 * m - 24; };

// ---- 出版表 (K1933 quad_classify_23m.log mode=alg・m=3..30) ----
const PUB = { C: { 3:10,4:60,5:110,6:160,7:218,8:284,9:382,10:504,11:626,12:756,13:886,14:1040,15:1202,16:1380,17:1566,18:1776,19:2010,20:2260,21:2510,22:2800,23:3090,24:3388,25:3702,26:4024,27:4354,28:4684,29:5014,30:5352 },
  Q: { 3:112,4:294,5:551,6:931,7:1466,8:2216,9:3241,10:4605,11:6332,12:8514,13:11203,14:14519,15:18518,16:23316,17:28989,18:35673,19:43464,20:52486,21:62831,22:74683,23:88122,24:103312,25:120393,26:139525,27:160852,28:184546,29:210763,30:239703 } };

const mode = process.argv[2] || 'verify';
const MMAX = mode === 'full' ? 40 : 30;
const { mid, edge } = buildTrips(MMAX, 2 * MMAX);
let allOK = true;
const out = [];
out.push(`=== cm_ramp_23m.js mode=${mode}: ランプ分解 vs 出版表 (K1934機械検証) ===`);
for (let m = 3; m <= MMAX; m++) {
  const { M, E } = ME(mid, edge, m); const C = 2 * M + 4 * E; const Q = Qof(m, C);
  const pc = PUB.C[m], pq = PUB.Q[m];
  const ok = pc === undefined ? 'NEW' : (pc === C && pq === Q ? 'OK' : 'MISMATCH');
  if (ok === 'MISMATCH') allOK = false;
  out.push(`m=${m}: M=${M} E=${E} C=${C} Q=${Q} ${ok}${pc !== undefined ? '' : ' (m>30: 新確定値)'}`);
}
out.push(`RAMP_vs_PUBLISHED: ${allOK ? 'ALL_OK m=3..' + MMAX : 'MISMATCH'}`);

if (mode === 'full') {
  // 可解D表: 判定基準 vs 直接探索 (D<=120)
  let midOK = true, edgeOK = true;
  const midSol = [], edgeSol = [];
  for (let D = 2; D <= 120; D++) { const n = D * D - 4; let cnt = 0;
    if (n === 0) cnt = 1; else { const seen = new Set();
      for (let U = 0; U * U <= n; U++) { const V = isq(n - U * U); if (V >= 0)
        for (const su of [1, -1]) for (const sv of [1, -1]) {
          if (U === 0 && su < 0) continue; if (V === 0 && sv < 0) continue;
          seen.add((su * U) + ',' + (sv * V)); } } cnt = seen.size; }
    const crit = n === 0 ? true : sum2sq(n);
    if (crit !== (cnt > 0)) midOK = false;
    if (cnt > 0) midSol.push(D + '[' + cnt + ']'); }
  for (let D = 1; D <= 120; D++) { const N = D * D + 8; let found = false;
    for (let X = 1; X <= 300; X++) if (isq(2 * X * X - N) >= 0) { found = true; break; }
    if (zsqrt2norm(N) !== found) edgeOK = false;
    if (found) edgeSol.push(String(D)); }
  out.push(`midOK_D2_120: ${midOK}  edgeOK_D1_120: ${edgeOK}`);
  out.push(`mid_solvable_D120 (24): ${midSol.join(',')}`);
  out.push(`edge_solvable_D120 (28): ${edgeSol.join(',')}`);
  // 差分列 = 啓動ランプ数
  const dM = [], dE = [];
  for (let m = 4; m <= 40; m++) { const a = ME(mid, edge, m), b = ME(mid, edge, m - 1);
    dM.push(a.M - b.M); dE.push(a.E - b.E); }
  out.push(`midDiff_m4_40: ${dM.join(',')}`);
  out.push(`edgeDiff_m4_40: ${dE.join(',')}`);
  // mid族の啓動表 (同一hに族サイズn)
  const g = new Map();
  for (const t of mid) { const u = Math.max(Math.abs(t.X), Math.abs(t.Y)), v = Math.min(Math.abs(t.X), Math.abs(t.Y));
    const key = t.D + ';(' + u + ',' + v + ')'; g.set(key, (g.get(key) || 0) + 1); }
  const fam = [...g.entries()].map(([k, n]) => { const [D, uv] = k.split(';'); const u = +uv.slice(1, uv.indexOf(','));
    return { key: k, h: (Math.max(+D, u) + +D) / 2, n }; }).sort((a, b) => a.h - b.h);
  out.push(`mid_families (D;(u,v) h=n): ${fam.map(f => f.key + ' h=' + f.h + ' n=' + f.n).join(' | ')}`);
}
console.log(out.join('\n'));
process.exit(allOK ? 0 : 1);
