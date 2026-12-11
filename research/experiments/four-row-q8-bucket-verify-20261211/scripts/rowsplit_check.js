#!/usr/bin/env node
// rowsplit_check.js — 2共有対の行対分割 X_{0,3}/X_{1,2} の代数側交叉確認
//
// バケット衝突法の独立測定（bucket_verify.js）が示した新事実:
//   各 regime の全 2共有項活性範囲で X_{1,2} − X_{0,3} = δ_k（定数）。
// 本スクリプトは出版代数（K2143 Part A・eps2_regime36.js と同一ロジック）の
// 項ごとの rows ラベルから X_{0,3}(m)・X_{1,2}(m) を再構成し、
//   (1) 各テスト m で測定値と完全一致
//   (2) 係数和が行対でちょうど半々（Σ coeff | rows=0,3 = Σ coeff | rows=1,2 = α14/2）
//   (3) δ_k = Σ_{rows=1,2} coeff·a − Σ_{rows=0,3} coeff·a（活性項）
// を確認する。測定（代数非依存）と代数（計数依存）の二重経路。
"use strict";

const TYPES = [
  { name: "L",  w: [1, 3, 3, 1] },
  { name: "A",  w: [35, 51, 63, 73] },
  { name: "B",  w: [73, 63, 51, 35] },
  { name: "C",  w: [1331, 1935, 2391, 2773] },
  { name: "C2", w: [2773, 2391, 1935, 1331] },
  { name: "D",  w: [50543, 73479, 90795, 105301] },
  { name: "D2", w: [105301, 90795, 73479, 50543] },
  { name: "E",  w: [445465, 715719, 908883, 1067653] },
  { name: "E2", w: [1067653, 908883, 715719, 445465] },
  { name: "F",  w: [98119, 1096275, 1547259, 1893727] },
  { name: "F2", w: [1893727, 1547259, 1096275, 98119] },
];
const W = TYPES.map(t => Math.max(...t.w));
const REGIME_END = [73, 2773, 105301, 1067653, 1893727, 2000001];
const activeTypes = k => Array.from({ length: 2 * k - 1 }, (_, i) => i);

// 出版 Part A と同一の項構成（K2143 scripts/eps2_regime36.js から引用）
function algebraTerms(k) {
  const types = activeTypes(k), terms = [];
  for (let a = 0; a < types.length; a++) for (let b = a; b < types.length; b++) {
    const i = types[a], j = types[b];
    const cand = new Set();
    for (let r = 0; r < 4; r++) {
      const wi = TYPES[i].w[r], wj = TYPES[j].w[r];
      if (i === j) cand.add(2 * wi);
      else { if (wi !== wj) cand.add(Math.abs(wi - wj)); cand.add(wi + wj); }
    }
    for (const ad of cand) {
      if (ad === 0) continue;
      const rows = [];
      for (let r = 0; r < 4; r++) {
        const wi = TYPES[i].w[r], wj = TYPES[j].w[r];
        if (i === j) { if (ad === 2 * wi) rows.push(r); }
        else {
          if (wi !== wj && ad === Math.abs(wi - wj)) rows.push(r);
          if (ad === wi + wj) rows.push(r);
        }
      }
      const s = rows.length;
      if (s === 0) continue;
      if (s !== 2) continue; // 2共有項のみ
      const rowPair = rows[0] === 0 ? "03" : "12";
      const signs = (i === j) ? [ad] : [ad, -ad];
      for (const d of signs) {
        const br = (Math.max(W[i], W[j] - d) + Math.max(W[i], W[j] + d)) / 2;
        terms.push({ pair: TYPES[i].name + (i === j ? "" : "-" + TYPES[j].name), absd: ad, rowPair, a: br });
      }
    }
  }
  return terms;
}

function rowSplit(k, m) {
  const terms = algebraTerms(k).filter(t => t.a <= REGIME_END[k - 1]); // census 内活性項
  let x03 = 0, x12 = 0;
  for (const t of terms) {
    const c = Math.max(0, m - t.a);
    if (t.rowPair === "03") x03 += c; else x12 += c;
  }
  // 係数和と δ（全活性項）
  let c03 = 0, c12 = 0, d03 = 0, d12 = 0;
  for (const t of terms) { if (t.rowPair === "03") { c03++; d03 += t.a; } else { c12++; d12 += t.a; } }
  // δ = X12 − X03 = (c12−c03)m − (d12−d03) = d03 − d12（c12 = c03 のとき）
  return { x03, x12, c03, c12, delta: d03 - d12, maxA: Math.max(...terms.map(t => t.a)) };
}

function main() {
  const fs = require("fs");
  const bucket = JSON.parse(fs.readFileSync("bucket_verify_summary.json", "utf8"));
  const rows = [["03", "x03"], ["12", "x12"]];
  console.log("# rowsplit_check — X_{0,3}/X_{1,2} algebra vs bucket measurement");
  let allOk = true;
  const deltas = {};
  for (const run of bucket.runs) {
    const rs = rowSplit(run.k, run.m);
    const m03 = run.X["03"], m12 = run.X["12"];
    const ok = rs.x03 === m03 && rs.x12 === m12;
    allOk = allOk && ok;
    console.log(`m=${run.m} k=${run.k}: algebra X03=${rs.x03} X12=${rs.x12} | measured X03=${m03} X12=${m12} | ${ok ? "MATCH" : "MISMATCH"}`);
    if (run.m >= rs.maxA) {
      const d = m12 - m03;
      if (deltas[run.k] === undefined) deltas[run.k] = d;
      else if (deltas[run.k] !== d) { console.log(`  DELTA INCONSISTENT k=${run.k}`); allOk = false; }
    }
  }
  console.log("\n# coefficient split and delta per regime (fully-active range)");
  for (let k = 1; k <= 6; k++) {
    const rs = rowSplit(k, REGIME_END[k - 1]);
    console.log(`k=${k}: coeff 03=${rs.c03} 12=${rs.c12} (sum ${rs.c03 + rs.c12}, even=${rs.c03 === rs.c12}) delta_algebra=${rs.delta} delta_measured=${deltas[k] ?? "-"} maxA=${rs.maxA} ${rs.delta === (deltas[k] ?? rs.delta) && rs.c03 === rs.c12 ? "OK" : "CHECK"}`);
  }
  console.log(allOk ? "\nALL MATCH" : "\nMISMATCH FOUND");
  fs.writeFileSync("rowsplit_summary.json", JSON.stringify({ runs: bucket.runs.map(r => ({ m: r.m, k: r.k, X: r.X })), deltas, perRegime: Object.fromEntries([1,2,3,4,5,6].map(k => [k, rowSplit(k, REGIME_END[k-1])])) }, null, 1));
}
main();
