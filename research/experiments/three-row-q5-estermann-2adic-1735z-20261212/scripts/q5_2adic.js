#!/usr/bin/env node
// q5_2adic.js — 2-adic 局所密度の明示公式・完全テーブル・整数恒等式の機械証明
//
// R_k(s) = #{(a,b) mod 2^k: a²+b² ≡ s mod 2^k}
// A_k(h) = Σ_s R_k(s)·R_k(s+h)      = #{(a,b,c,d) mod 2^k: c²+d² ≡ a²+b²+h mod 2^k}
// B_k(h) = Σ_{s odd} R_k(s)·R_k(s+h) = 同・a²+b² 奇制約（n odd 部分格子）
//
// 明示公式（Gauss 型・README で帰納法証明）:
//   v₂(n) =: j。
//   j ≤ k−2 のとき R_k(n) = 2^{k+1}·𝟙[n/2^j ≡ 1 (mod 4)]（奇数部が mod 2^k で 3 mod 4 なら 0）
//   j ≥ k−1 のとき R_k(n) = 2^k（0 を含む）
//
// 整数恒等式（Estermann 2 部分係数の独立検証・README 定理 E2'):
//   A_k(h)/2^{3k} = 1 (h 奇), = 1/2 (h≡2 mod 4), = 2−3/2^v (h = 2^v·m, v ≥ 2, k ≥ v+2)
//   B_k(h)/2^{3k} = 1/2 (h 奇), = 0 (h≡2 mod 4), = 1 (h ≡ 0 mod 4, k ≥ 2)
//   A_k(0)/2^{3k} = 2 − 2^{1−k}
//
// usage: node q5_2adic.js <out.json>
'use strict';
const fs = require('fs');
const OUT = process.argv[2] || 'output/q5_2adic.json';
const t0 = Date.now();
const KMAX = 12;
const R = { script: 'q5_2adic.js', KMAX, formula_check: { all_ok: true, bad: [] }, identity_check: { all_ok: true, bad: [] }, tables: [] };

function v2(n) { let v = 0; while ((n & 1) === 0 && n > 0) { n >>= 1; v++; } return v; }

for (let k = 1; k <= KMAX; k++) {
  const M = 1 << k;
  const Rk = new Float64Array(M);
  for (let a = 0; a < M; a++) {
    const a2 = (a * a) % M;
    for (let b = 0; b < M; b++) Rk[(a2 + (b * b) % M) % M]++;
  }
  // --- 明示公式の全数検証 ---
  for (let n = 0; n < M; n++) {
    let j = 0, m = n; while ((m & 1) === 0 && m > 0) { m >>= 1; j++; }
    let pred;
    if (n === 0) pred = Math.pow(2, k);            // j = ∞ ≥ k−1
    else if (j >= k - 1) pred = Math.pow(2, k);
    else pred = (m % 4 === 1) ? Math.pow(2, k + 1) : 0;
    if (Rk[n] !== pred) {
      R.formula_check.all_ok = false;
      if (R.formula_check.bad.length < 5) R.formula_check.bad.push({ k, n, actual: Rk[n], pred });
    }
  }
  // --- A, B の計算と恒等式検証 ---
  const norm = Math.pow(2, 3 * k);
  const row = { k, M, A0: 0, checks: 0, bad: [] };
  // A_k(h) は畳み込み: まず R の分布を s の類ごとに集計
  for (let h = 0; h < M; h++) {
    let A = 0, B = 0;
    for (let s = 0; s < M; s++) {
      const w = Rk[s] * Rk[(s + h) % M];
      A += w;
      if (s & 1) B += w;
    }
    if (h === 0) row.A0 = A / norm;
    row.checks++;
    // 恒等式（k が十分大きい範囲で）
    let predA = null, predB = null;
    if (h > 0) {
      const v = v2(h);
      if (v === 0) { predA = 1; predB = 0.5; }
      else if (v === 1) { predA = 0.5; predB = 0; }
      else { if (k >= v + 2) predA = 2 - 3 / Math.pow(2, v); if (k >= 2) predB = 1; }
    } else {
      predA = 2 - Math.pow(2, 1 - k); // h = 0
    }
    if (predA !== null && A / norm !== predA) {
      R.identity_check.all_ok = false;
      if (row.bad.length < 5) row.bad.push({ h, kind: 'A', actual: A / norm, pred: predA });
    }
    if (h > 0 && predB !== null && B / norm !== predB) {
      R.identity_check.all_ok = false;
      if (row.bad.length < 5) row.bad.push({ h, kind: 'B', actual: B / norm, pred: predB });
    }
  }
  R.tables.push(row);
}
R.elapsed_ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(R, null, 1));
console.log('formula_check all_ok:', R.formula_check.all_ok, R.formula_check.bad.length ? JSON.stringify(R.formula_check.bad) : '');
console.log('identity_check all_ok:', R.identity_check.all_ok);
for (const t of R.tables) console.log('k=' + t.k, 'checks=' + t.checks, 'A0=' + t.A0, 'bad=' + JSON.stringify(t.bad.slice(0, 2)));
console.log('DONE', R.elapsed_ms, 'ms');
