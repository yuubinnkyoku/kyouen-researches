#!/usr/bin/env node
// eps2_closed_form.js — 4×m q=8 の IE 第2レベル δ₂ の完全閉形式（計数公式版）の検証
//
// カタログ列挙を一切使わず、ペアクラスの計数公式（区分線形・正部付き）のみから
// δ₂ と ε₂ を計算し、K1689 実測（anchored-DFS IE エンジン）と比較する。
//
// カタログ（K1689; K0317 分類に依存）:
//   L: w=(1,3,3,1),  S 奇数 ∈ [3, 2m−5]      → m−3 個
//   A: w=(35,51,63,73), S 奇数 ∈ [73, 2m−75] → m−73 個
//   B: w=(73,63,51,35), S 奇数 ∈ [73, 2m−75] → m−73 個
//   N(m) = 3m−149
//
// ペアの共有点分類（行 r での共有条件 |ΔS| ∈ {|w_r−w'_r|, w_r+w'_r}、
// すべての値が互いに素であることから最大2点共有）:
//   Σu=14（2点共有）:
//     LL |ΔS|=2  → u=(3,4,4,3), 個数 [m−4]₊
//     LL |ΔS|=6  → u=(4,3,3,4), 個数 [m−6]₊
//     AB |ΔS|∈{38,108} → u=(3,4,4,3), 各符号 [m−73−|d|/2]₊（d=38→m−92, 108→m−127）
//     AB |ΔS|∈{12,114} → u=(4,3,3,4),（d=12→m−79, 114→m−130）
//     sU=15（1点共有）:
//     AL/BL, 行,0,1,2 共有きクラス」: 4 はべ ΔS 値そヌぞヌ [m−73]₊
//      AL/BL, 行0,3/0 共有（2クラス）: |ΔS|∈{72,74} → 2[m−74]₊-2[m−75]₊
//     AA/BB （3クラス）: |ΔS|∈{70,102,126,146} → [m−108]₊+[m−124]₊-[m−136]₊#[m−146]₊の名
//
// 閉形式:
//   c14(m) = [m−4]₊+[m−6]₊+2[m−79]₊+2[m−92]₊+2[m−127]₊+2[m−130]₊
//   c15(m) = 24[m−73]₊+4[m−74]₊+4[m−75]₊+2[m−108]₊+2[m−124]₊+2[m−136]₊+2[m−146]₊
//   c16(m) = C(N,2) − c14 − c15
//   δ₂ = c14·C(m−3,4)²C(m−4,3)² + c15·C(m−3,4)C(m−4,3)³ + c16·C(m−4,3)⁴
//   ε₂ = −δ₂/δ₁,  δ₁ = N·C(m−2,5)⁴
//   （C(m,7)⁴ で規格化した相対値 rel_terms[2] = δ₂/C(m,7)⁴ と直接比較）
import { readFileSync, writeFileSync } from "node:fs";
// 入力: K1689 キット出版ファイル analysis.jsonl（m=73..500 の181行: m, N, P, rel_terms, eps）
//   node scripts/eps2_closed_form.js <analysis.jsonl>

const Cn = (n, k) => { if (k < 0 || k > n) return 0n; let r = 1n; for (let i = 0n; i < k; i++) r = r * BigInt(n - Number(i)) / (i + 1n); return r; };
const pos = (x) => Math.max(0, x);

function closedCounts(m) {
  const N = (m - 3) + 2 * (m - 73);
  const c14 = pos(m - 4) + pos(m - 6) + 2 * pos(m - 79) + 2 * pos(m - 92) + 2 * pos(m - 127) + 2 * pos(m - 130);
  const c15 = 24 * pos(m - 73) + 4 * pos(m - 74) + 4 * pos(m - 75) + 2 * pos(m - 108) + 2 * pos(m - 124) + 2 * pos(m - 136) + 2 * pos(m - 146);
  const c16 = (N * (N - 1)) / 2 - c14 - c15;
  return { N, c14, c15, c16 };
}

const meas = readFileSync(process.argv[2] || "../four-row-q8-f-table-m73-500-20261205/output/analysis.jsonl", "utf8").trim().split("\n").map(JSON.parse);
const out = [];
let maxRel2 = 0, maxRel2M = 0, pOK = 0, pBad = 0, nOK = 0;
for (const row of meas) {
  const m = row.m;
  const { N, c14, c15, c16 } = closedCounts(m);
  if (N !== row.N) { console.error(`N mismatch at m=${m}: ${N} vs ${row.N}`); process.exit(1); }
  const P = c14 + c15;
  const pMatch = P === row.P;
  if (pMatch) pOK++; else { pBad++; console.error(`P mismatch at m=${m}: cf=${P} meas=${row.P}`); }
  // δ₂ は整数で最大 ~C(500,7)⁴·N² オーダー → 倍精度 float で十分（C⁴ との比が 1e-14 台のため）
  const C34 = Number(Cn(m - 3, 4)), C43 = Number(Cn(m - 4, 3));
  const d2 = c14 * C34 * C34 * C43 * C43 + c15 * C34 * C43 * C43 * C43 + c16 * C43 * C43 * C43 * C43;
  const C74 = Math.pow(Number(Cn(m, 7)), 4);
  const d2rel = d2 / C74;
  const rel2 = Math.abs(d2rel / row.rel_terms[2] - 1);
  if (rel2 > maxRel2) { maxRel2 = rel2; maxRel2M = m; }
  const d1 = N * Math.pow(Number(Cn(m - 2, 5)), 4);
  const epsPred = -d2 / d1;
  const resid = (row.eps - epsPred) / epsPred; // 理論残差 ~ δ₃/δ₂
  if (pMatch && rel2 < 1e-12) nOK++;
  out.push({ m, N, c14, c15, c16, P, P_m: row.P, d2rel, d2relMeas: row.rel_terms[2], rel2, epsPred, epsMeas: row.eps, resid });
}
writeFileSync("output/eps2_closed_form_verification.jsonl", out.map(o => JSON.stringify(o)).join("\n") + "\n");
console.log("n_points:", out.length, "P_ok:", pOK, "P_bad:", pBad, "all_ok(P&d2<1e-12):", nOK);
console.log("maxRelDev(d2cf vs rel_terms[2]):", maxRel2.toExponential(4), "at m =", maxRel2M);
for (const m of [73, 74, 79, 92, 100, 147, 200, 250, 300, 400, 500]) {
  const o = out.find(r => r.m === m);
  console.log(`m=${m}: c14=${o.c14} c15=${o.c15} c16=${o.c16} P=${o.P}/${o.P_m} rel2=${o.rel2.toExponential(3)} epsPred=${o.epsPred.toExponential(10)} resid=${o.resid.toExponential(3)} eps2*m^6=${(o.epsPred * Math.pow(m, 6)).toFixed(1)}`);
}
// 漸近定数の収束（第2族レジーム内）
console.log("\neps2*m^6 convergence (regime m in [147,2773]):");
for (const m of [150, 200, 300, 400, 500]) {
  const o = out.find(r => r.m === m);
  console.log(`  m=${m}: ${(o.epsPred * Math.pow(m, 6)).toFixed(2)}  (limit -100000/3 = ${(-100000 / 3).toFixed(2)})`);
}
