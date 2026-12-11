#!/usr/bin/env node
// trow_check.js — 行別共有点計数 T_r と 1共有の行分割の閉形式（代数側交叉確認）
//
// バケット衝突法の測定（bucket_verify.js・T_r = 行 r で点を共有する
// (ペア, 共有点) 組の数）に対し、出版代数の項ラベル（2共有 rows {0,3}/{1,2}・
// 1共有 rows [r]）から T_r を再構成して全 m 値で比較する。
//
// 主張:
//   T1. T_r^alg(m) = Σ_{項が行 r を含む} coeff·[m−a]₊ が測定と全 m 値で一致。
//   T2. 鏡映対称性 T_0 = T_3・T_1 = T_2（census 型集合が行反転で不変なことの
//       帰結として代数項でも厳密に成立——全称補題: 型集合が鏡像閉なら
//       任意の m で T_0=T_3・T_1=T_2）。
//   T3. 1共有の行分割 L_r = T_r − X_{rowPair}: c₁₅ = 2(L_0+L_1)・
//       L_0 = L_3・L_1 = L_2（鏡映）。線形領域での閉形式を確定。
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
      if (s === 0 || s >= 3) continue;
      const signs = (i === j) ? [ad] : [ad, -ad];
      for (const d of signs) {
        const br = (Math.max(W[i], W[j] - d) + Math.max(W[i], W[j] + d)) / 2;
        terms.push({ pair: TYPES[i].name + (i === j ? "" : "-" + TYPES[j].name), rows, a: br, cls: s === 2 ? 14 : 15 });
      }
    }
  }
  return terms.filter(t => t.a <= REGIME_END[k - 1]); // census 内活性項
}

function tRow(k, m) {
  const terms = algebraTerms(k);
  const T = [0, 0, 0, 0];
  for (const t of terms) {
    const c = Math.max(0, m - t.a);
    if (c === 0) continue;
    for (const r of t.rows) T[r] += c;
  }
  // 線形係数（全活性前提）
  const A = [0, 0, 0, 0], B = [0, 0, 0, 0];
  let maxA = 0;
  for (const t of terms) {
    maxA = Math.max(maxA, t.a);
    for (const r of t.rows) { A[r] += 1; B[r] += t.a; }
  }
  return { T, A, B, maxA };
}

function main() {
  const fs = require("fs");
  const bucket = JSON.parse(fs.readFileSync("bucket_verify_summary.json", "utf8"));
  console.log("# trow_check — T_r algebra vs bucket measurement + mirror symmetry");
  let allOk = true;
  const lin = {};
  for (const run of bucket.runs) {
    const tr = tRow(run.k, run.m);
    const Tm = run.T;
    const ok = tr.T.every((v, r) => v === Tm[r]);
    const mirror = Tm[0] === Tm[3] && Tm[1] === Tm[2];
    allOk = allOk && ok && mirror;
    // 1共有の行分割: L_r = T_r − (2共有の行 r 寄与)
    const terms = algebraTerms(run.k);
    const X2 = [0, 0, 0, 0];
    for (const t of terms) {
      if (t.cls !== 14) continue;
      const c = Math.max(0, run.m - t.a);
      for (const r of t.rows) X2[r] += c;
    }
    const L = [0, 1, 2, 3].map(r => Tm[r] - X2[r]);
    const c15check = 2 * (L[0] + L[1]);
    const ok15 = c15check === run.c15;
    allOk = allOk && ok15 && L[0] === L[3] && L[1] === L[2];
    console.log(`m=${run.m} k=${run.k}: T alg=[${tr.T}] meas=[${Tm}] ${ok ? "MATCH" : "MISMATCH"} mirror=${mirror} | L(1共有行分割)=[${L}] c15=2(L0+L1)=${c15check}${ok15 ? "==measured" : " MISMATCH(" + run.c15 + ")"}`);
    if (run.m >= tr.maxA) {
      const key = run.k;
      const linForm = { A: tr.A, B: tr.B, tau: tr.T[1] - tr.T[0] };
      if (!lin[key]) lin[key] = linForm;
    }
  }
  console.log("\n# per-regime linear forms (fully-active range): T_r = A_r m − B_r");
  for (let k = 1; k <= 6; k++) {
    const e = REGIME_END[k - 1];
    const tr = tRow(k, e);
    console.log(`k=${k}: A=[${tr.A}] B=[${tr.B}] maxA=${tr.maxA} | T0=${tr.A[0]}m−${tr.B[0]} T1=${tr.A[1]}m−${tr.B[1]} | tau_k=T1−T0=tr.T[1]-tr.T[0]... (at m=${e}: T0=${tr.T[0]} T1=${tr.T[1]} tau=${tr.T[1]-tr.T[0]})`);
  }
  console.log(allOk ? "\nALL MATCH" : "\nMISMATCH FOUND");
  fs.writeFileSync("trow_summary.json", JSON.stringify({ runs: bucket.runs.map(r => ({ m: r.m, k: r.k, T: r.T, S_total: r.S_total })), perRegime: Object.fromEntries([1,2,3,4,5,6].map(k => { const tr = tRow(k, REGIME_END[k-1]); return [k, { A: tr.A, B: tr.B, maxA: tr.maxA }]; })) }, null, 1));
}
main();
