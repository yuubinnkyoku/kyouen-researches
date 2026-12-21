#!/usr/bin/env node
// bucket_verify.js — 4×m・q=8: c₁₄/c₁₅/c₁₆ 計数の第三独立検証（バケット衝突法）
//
// 目的: K2143 の c₁₄/c₁₅/c₁₆（[m−a]₊ 分解・線形形）を、ペアオフセット代数
// （|S−S′| ∈ {|w−w′|, w+w′}・ブレークポイント公式）を一切使わない
// 点バケット衝突計数で独立に再現する。regime 4..6（代数単独だった範囲）を含む
// 全 regime の代表 m で完全計数（サンプリングではない）。
//
// 共通入力（census 族配置式・K0317/K2053/K2143 と同一）:
//   11 型の w-vector。円 = (型 t, S)、S 奇数 ∈ [W_t, 2m−2−W_t] 刻み 2
//   （型あたり max(0, m−W_t) 個）。行 r の 2 点: x = (S−w_r)/2, (S+w_r)/2 ∈ [0, m−1]。
//
// 独立計数法（本スクリプトの本体。ペア代数不使用）:
//   B0: 円を全生成し、8 点 (r,x) を Int32 計数配列へ。
//       N の検証、行ごとのバケットサイズ s(r,x)。
//   B1: S_total = Σ_{(r,x)} C(s,2) = Σ_{ペア} (共有点数)。
//   B2: 行対 (r1,r2) ごと: X_{r1,r2} = 「行 r1 で点を共有しかつ行 r2 で点を共有する
//       ペア数」。円コードを r1 点で計数ソートし、バケット (r1,x) ごとに
//       一時配列 B[y]（r2 の点）で衝突計数 → Σ_y C(B[y],2)。
//       幾何事実（相異なる 2 円は最大 2 点共有・3 点共有は同一円）と合わせて
//       c₁₄ = Σ_{r1<r2} X_{r1,r2}（2共有対は必ず 2 行に 1 点ずつ）。
//   B3: 同行 2共有の直接検出: 弦 {x1,x2} は S=x1+x2・w=x2−x1 を決定するので、
//       同一 S グループ内で行 r の w が一致する型対を数える（0 予想）。
//   c₁₅ = S_total − 2·c₁₄（1共有対はちょうど 1 点共有）。
//       この恒等式が出版値と一致すること自体が「3+共有なし・同行 2共有なし」の
//       検証になる（違反があれば c₁₅ が破れる）。
//   c₁₆ = C(N,2) − c₁₄ − c₁₅。
//
// 期待値: eps2_regime36_summary.json の regimes[k−1].aggWithin
//   （cls 14/15・a・coeff）の Σ coeff·[m−a]₊ と lfWithin 線形形。
//
// 検証構造:
//   V-S: 小 m でフィルタなし全ペア素朴比較（O(N²)）とバケット法の完全一致
//        （計数実装自体の検証。kit の direct（フィルタ付き）とも交叉）。
//   V-R: 各 regime 代表 m（境界値を含む）で aggWithin・線形形と完全一致。
//   V-N: N(m) = Σ max(0, m−W_t) = (2k−1)m + ν_k。
//   V-X: 2共有の行構造 X_{0,3}+X_{1,2} = c₁₄・他の 4 行対 = 0（代数の
//        「行 {0,3}/{1,2}」主張の独立検証）。
//   V-W: 11 型 44 個の w 値の重複検査（行ごと・全体）。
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
const regimeOf = m => { for (let k = 1; k <= 6; k++) if (m <= REGIME_END[k - 1]) return k; throw new Error("m out of census"); };
const activeTypes = k => Array.from({ length: 2 * k - 1 }, (_, i) => i);

// ---------- V-W: w 重複検査 ----------
function wDuplicateCheck() {
  const issues = [];
  for (let r = 0; r < 4; r++) {
    const seen = new Map();
    TYPES.forEach((t, i) => {
      const key = t.w[r];
      if (seen.has(key)) issues.push(`row ${r}: ${TYPES[seen.get(key)].name} & ${t.name} share w=${key}`);
      else seen.set(key, i);
    });
  }
  return issues;
}

// ---------- 円生成（共通入力） ----------
function* circles(m, k) {
  for (const t of activeTypes(k)) {
    for (let S = W[t]; S <= 2 * m - 2 - W[t]; S += 2) yield { t, S };
  }
}
function countCircles(m, k) {
  let n = 0;
  for (const t of activeTypes(k)) n += Math.max(0, m - W[t]);
  return n;
}

// ---------- バケット衝突計数（独立法の本体） ----------
function bucketCount(m, k) {
  const NT = 2 * k - 1;
  const N = countCircles(m, k);
  if (N > 2 ** 31 - 1) throw new Error("N too large");
  const M = m; // x ∈ [0, m-1]

  // B0/B1: 点バケット計数
  const cnt = new Int32Array(4 * M);
  let nGen = 0;
  for (const c of circles(m, k)) {
    nGen++;
    for (let r = 0; r < 4; r++) {
      const w = TYPES[c.t].w[r];
      cnt[r * M + ((c.S - w) >> 1)]++;
      cnt[r * M + ((c.S + w) >> 1)]++;
    }
  }
  if (nGen !== N) throw new Error(`generation/formula N mismatch m=${m}: ${nGen} vs ${N}`);
  let S_total = 0;
  const T = [0, 0, 0, 0];
  for (let r = 0; r < 4; r++) {
    let tr = 0;
    const base = r * M;
    for (let x = 0; x < M; x++) { const s = cnt[base + x]; if (s > 1) tr += s * (s - 1) / 2; }
    T[r] = tr; S_total += tr;
  }

  // B2: 行対ごとの交差共有ペア数 X_{r1,r2}
  const X = {};
  const sorted = new Int32Array(2 * N); // 円コード = t*2m + S
  const pos = new Int32Array(M + 1);
  const B = new Int32Array(M);
  const touched = new Int32Array(2 * 64); // バケットあたり最大円数は 2*11=22 < 64 → 2 点ずつで 44…安全のため 64*2
  for (let r1 = 0; r1 < 4; r1++) {
    for (let r2 = r1 + 1; r2 < 4; r2++) {
      // 計数ソート: r1 の点で円コードを配置
      pos.fill(0);
      for (let x = 0; x < M; x++) pos[x + 1] = pos[x] + cnt[r1 * M + x];
      const cursor = new Int32Array(M);
      for (let x = 0; x < M; x++) cursor[x] = pos[x];
      for (const c of circles(m, k)) {
        const w1 = TYPES[c.t].w[r1];
        const code = c.t * (2 * m) + c.S;
        sorted[cursor[(c.S - w1) >> 1]++] = code;
        sorted[cursor[(c.S + w1) >> 1]++] = code;
      }
      // 配置完全性: 各バケットのカーソルが区間終端に一致（取りこぼし・溢れなし）
      for (let x = 0; x < M; x++) {
        if (cursor[x] !== pos[x + 1]) throw new Error(`placement incomplete r1=${r1} r2=${r2} x=${x}: ${cursor[x]} != ${pos[x+1]}`);
      }
      let Xr = 0;
      for (let x = 0; x < M; x++) {
        const lo = pos[x], hi = pos[x + 1];
        const s = hi - lo;
        if (s < 2) continue;
        let nTouched = 0;
        for (let p = lo; p < hi; p++) {
          const code = sorted[p];
          const t = (code / (2 * m)) | 0;
          const S = code - t * (2 * m);
          const w2 = TYPES[t].w[r2];
          const y1 = (S - w2) >> 1, y2 = (S + w2) >> 1;
          if (B[y1]++ === 0) touched[nTouched++] = y1;
          if (B[y2]++ === 0) touched[nTouched++] = y2;
        }
        for (let i = 0; i < nTouched; i++) {
          const b = B[touched[i]];
          if (b > 1) Xr += b * (b - 1) / 2;
          B[touched[i]] = 0;
        }
      }
      X[r1 + "" + r2] = Xr;
    }
  }

  // B3: 同行 2共有（同一 S グループ内の行ごと w 重複）
  // 弦 {x1,x2} ⟹ S = x1+x2, w = x2−x1。同行 2共有 ⟺ 同一 S・同一 w_r・異型。
  const posS = new Int32Array(2 * m + 1);
  for (const c of circles(m, k)) posS[c.S + 1]++;
  for (let s = 0; s < 2 * m; s++) posS[s + 1] += posS[s];
  const cursorS = new Int32Array(2 * m);
  for (let s = 0; s < 2 * m; s++) cursorS[s] = posS[s];
  const byS = new Int32Array(N);
  for (const c of circles(m, k)) byS[cursorS[c.S]++] = c.t;
  let sameRow = 0;
  const wbuf = new Int32Array(NT);
  for (let s = 0; s < 2 * m; s++) {
    const lo = posS[s], hi = posS[s + 1];
    const g = hi - lo;
    if (g < 2) continue;
    for (let r = 0; r < 4; r++) {
      for (let i = 0; i < g; i++) wbuf[i] = TYPES[byS[lo + i]].w[r];
      // 挿入ソートで重複検出
      for (let i = 1; i < g; i++) { const v = wbuf[i]; let j = i - 1; while (j >= 0 && wbuf[j] > v) { wbuf[j + 1] = wbuf[j]; j--; } wbuf[j + 1] = v; }
      let d = 0;
      for (let i = 1; i < g; i++) { if (wbuf[i] === wbuf[i - 1]) { d++; } }
      if (d > 0) sameRow += d; // 重複 1 = 1 ペア（同型は同一 S に 1 回しか現れない）
    }
  }

  const c14 = X["01"] + X["02"] + X["03"] + X["12"] + X["13"] + X["23"] + sameRow;
  const c15 = S_total - 2 * c14;
  if (c15 < 0) throw new Error(`negative c15 at m=${m}: S_total=${S_total} c14=${c14}`);
  const c16 = N * (N - 1) / 2 - c14 - c15;
  return { m, k, N, T, S_total, X, sameRow, c14, c15, c16 };
}

// ---------- 素朴全ペア列挙（フィルタなし・計数実装の自己検証用） ----------
function bruteForce(m, k) {
  const list = [];
  for (const c of circles(m, k)) list.push(c);
  const N = list.length;
  let c14 = 0, c15 = 0, bad3 = 0, sameRowPairs = 0, rowPairs = {};
  for (let u = 0; u < N; u++) {
    const a = list[u], wa = TYPES[a.t].w;
    const ax = [0, 1, 2, 3].map(r => [(a.S - wa[r]) >> 1, (a.S + wa[r]) >> 1]);
    for (let v = u + 1; v < N; v++) {
      const b = list[v], wb = TYPES[b.t].w;
      let sh = 0; const rows = [];
      for (let r = 0; r < 4; r++) {
        const bx = [(b.S - wb[r]) >> 1, (b.S + wb[r]) >> 1];
        let s = 0;
        if (ax[r][0] === bx[0] || ax[r][0] === bx[1]) s++;
        if (ax[r][1] === bx[0] || ax[r][1] === bx[1]) s++;
        sh += s;
        if (s > 0) rows.push(r);
        if (s === 2) sameRowPairs++;
      }
      if (sh >= 3) bad3++;
      else if (sh === 2) { c14++; const key = rows.join(""); rowPairs[key] = (rowPairs[key] || 0) + 1; }
      else if (sh === 1) c15++;
    }
  }
  return { N, c14, c15, c16: N * (N - 1) / 2 - c14 - c15 - bad3, bad3, sameRowPairs, rowPairs };
}

// ---------- 期待値（出版 aggWithin・線形形） ----------
function expected(summary, m, k) {
  const reg = summary.regimes[k - 1];
  let c14 = 0, c15 = 0;
  for (const t of reg.aggWithin) {
    const c = t.coeff * Math.max(0, m - t.a);
    if (t.cls === 14) c14 += c; else c15 += c;
  }
  const lf = reg.lfWithin;
  const lin = { c14: Number(lf.a14) * m + Number(lf.b14), c15: Number(lf.a15) * m + Number(lf.b15), applies: m >= Number(lf.maxA) };
  return { c14, c15, linear: lin, maxA: Number(lf.maxA) };
}

// ---------- 実行 ----------
function main() {
  const fs = require("fs");
  const summaryPath = process.argv[2] || "eps2_regime36_summary.json";
  const summary = JSON.parse(fs.readFileSync(summaryPath, "utf8"));
  const out = { date: new Date().toISOString(), method: "bucket-collision (offset-algebra-free)", selfTest: [], runs: [], wCheck: wDuplicateCheck() };
  console.log(`# bucket_verify — 4xm q=8 c14/c15/c16 third independent verification`);
  console.log(`date: ${out.date}`);
  console.log(`V-W w-duplicates: ${out.wCheck.length === 0 ? "none (all 44 values distinct per row)" : out.wCheck.join("; ")}`);
  if (out.wCheck.length > 0) { console.log("ABORT: w duplicates exist"); process.exit(1); }

  // V-S: 自己検証（素朴全ペア vs バケット）
  const selfMs = [[60, 1], [150, 2], [500, 2], [2774, 3]];
  for (const [m, k] of selfMs) {
    const bf = bruteForce(m, k);
    const bk = bucketCount(m, k);
    const exp = expected(summary, m, k);
    const ok = bf.c14 === bk.c14 && bf.c15 === bk.c15 && bf.c16 === bk.c16 && bf.bad3 === 0 && bk.sameRow === bf.sameRowPairs;
    const okExp = bk.c14 === exp.c14 && bk.c15 === exp.c15;
    console.log(`V-S m=${m} k=${k}: brute c14=${bf.c14} c15=${bf.c15} c16=${bf.c16} bad3=${bf.bad3} sameRow=${bf.sameRowPairs} | bucket c14=${bk.c14} c15=${bk.c15} c16=${bk.c16} sameRow=${bk.sameRow} | exp c14=${exp.c14} c15=${exp.c15} | ${ok ? "MATCH" : "MISMATCH"}${okExp ? "" : " EXPMISMATCH"}`);
    out.selfTest.push({ m, k, brute: bf, bucket: { c14: bk.c14, c15: bk.c15, c16: bk.c16, sameRow: bk.sameRow, X: bk.X }, expected: { c14: exp.c14, c15: exp.c15 }, ok, okExp });
    if (!ok || !okExp) { console.log("ABORT: self-test failed"); process.exit(1); }
  }

  // V-R: 全 regime 代表 m（境界値含む）
  const runsMs = [[60, 1], [73, 1], [2500, 2], [2773, 2], [2774, 3], [3002, 3], [3495, 3], [4937, 3], [5547, 3], [100000, 3], [105301, 3], [200000, 4], [1067653, 4], [1100000, 5], [1893727, 5], [1950000, 6], [2000000, 6]];
  for (const [m, k] of runsMs) {
    const t0 = Date.now();
    const bk = bucketCount(m, k);
    const exp = expected(summary, m, k);
    const nExp = countCircles(m, k);
    const okN = bk.N === nExp;
    const ok = bk.c14 === exp.c14 && bk.c15 === exp.c15 && okN;
    const linOk = exp.linear.applies ? (bk.c14 === exp.linear.c14 && bk.c15 === exp.linear.c15) : null;
    const structOk = bk.sameRow === 0 && bk.X["01"] === 0 && bk.X["02"] === 0 && bk.X["13"] === 0 && bk.X["23"] === 0 && (bk.X["03"] + bk.X["12"] === bk.c14);
    const c16Exp = bk.N * (bk.N - 1) / 2 - exp.c14 - exp.c15;
    const okC16 = bk.c16 === c16Exp;
    console.log(`V-R m=${m} k=${k} N=${bk.N}${okN ? "" : `(EXP ${nExp})`}: c14=${bk.c14}${bk.c14 === exp.c14 ? "" : ` (EXP ${exp.c14})`} c15=${bk.c15}${bk.c15 === exp.c15 ? "" : ` (EXP ${exp.c15})`} c16=${bk.c16} X={03:${bk.X["03"]},12:${bk.X["12"]},01:${bk.X["01"]},02:${bk.X["02"]},13:${bk.X["13"]},23:${bk.X["23"]}} sameRow=${bk.sameRow} S_total=${bk.S_total} | ${ok && structOk && okC16 ? "MATCH" : "MISMATCH"}${linOk === null ? "" : (linOk ? " LIN-OK" : " LIN-MISMATCH")} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
    out.runs.push({ m, k, N: bk.N, c14: bk.c14, c15: bk.c15, c16: bk.c16, X: bk.X, T: bk.T, S_total: bk.S_total, sameRow: bk.sameRow, expected: { c14: exp.c14, c15: exp.c15, maxA: exp.maxA }, linear: exp.linear, linOk, ok, structOk, okC16, seconds: (Date.now() - t0) / 1000 });
    if (!ok || !structOk || !okC16 || linOk === false) { console.log("FAIL"); process.exit(1); }
  }
  console.log("ALL MATCH");
  fs.writeFileSync("bucket_verify_summary.json", JSON.stringify(out, null, 1));
  console.log("wrote bucket_verify_summary.json");
}
main();
