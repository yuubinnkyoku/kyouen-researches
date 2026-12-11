// verify_q4_indep_naive.js — 独立検証器（walk 実装から完全に独立・v2）
//
// 3×m q=4 盤（行 y=0,1,2、列 x=0..m−1）において:
//   1. 4 点部分集合を 4×4 行列式 det[[x²+y²,x,y,1],...] = 0（共円 OR 共線）
//      で全面列挙し、「1 行あたり ≤2 点」（共円の必要条件、4 共線を除外）
//      を課して原子（concyclic 4 点集合）を得る。
//      ※ walk の「220=等和」「211=det4zero」の型分岐を使わない（独立実装）。
//      ※ マスクは行ごとに 1 本の 32 ビット語（列 x → ビット x、m ≤ 30 で安全。
//        v1 は全体ビットレイアウト y*m+x を使っており m ≥ 11 で 1<<32 ≡ 1<<0
//        のエイリアスが発生した。walk fast64 版が明示的に修正したのと同じ罠。
//   2. 原子の全ペア/トリプル (i<j<k) のうち union の行ごとの点数がすべて ≤3
//      のものを数え、union profile u=(|row0|,|row1|,|row2|) ごとに
//      comp[t] = 「t = トリプル内の 220 型（2+2 等和）原子の個数」
//      のヒストグラムを集計する（walk naive モードの計数規約の独立再実装。
//      walk 側の定義は W3[key*4 + (is220[i]+is220[j]+is220[k])] と確認済み）。
//   3. reg_4_12.log（walk の m=4..12 出力）が与えられれば全プロファイル
//      （triples / comp[4] / atoms / n220 / pairsP / uHisto）を照合する。
//   4. (2,2,2) の comp 列の閉形式を検証する（comp = 220 個数:
//      comp0 = 3×211、comp1 = 1×220、comp2 = 2×220、comp3 = 3×220）:
//        comp3(m) = Σ_{s=1}^{m−1}(m−s)(q(s)³−(q(s)−1)³)、q(s)=⌊(s+1)/2⌋
//          （周期 2 の QP: 偶数 (m⁴−2m³+4m²)/16・奇数 (m⁴−2m³+4m²−6m+3)/16）
//        comp0(m) = 196·C(m) + 2(m−2)
//        comp2(m) = 36·C(m)
//        comp1(m) = 162·C(m) + f′(m)（f′ は導出値として報告）
//      C(m) = 2·Σ_{k<m}s(k)(m−k)（テンプレート k 表、s(k)∈{0,1}）。
//      また (0,3,3) の comp3 = C(m,3)（3 点集合のペア和単射性による
//      構造証明: comp3(0,3,3) ⟺ 2 行の 3 点列の列集合が一致）を検証。
//
// 使い方: node verify_q4_indep_naive.js MMIN MMAX [REGLOG]
// 出力: JSON lines（1 行 = 1 個の m）+ stderr の ALL_OK。

'use strict';

const TMPL = new Set([3, 9, 15, 19, 21, 24, 33, 35, 37, 39, 45, 51, 57, 63, 69, 75, 81]);
function sK(k) { return TMPL.has(k) ? 1 : 0; }
function bigC(m) { let t = 0; for (let k = 1; k < m; k++) t += sK(k) * (m - k); return 2 * t; }
function qOf(s) { return Math.floor((s + 1) / 2); }
function comp3Sum(m) {
  let t = 0;
  for (let s = 1; s <= m - 1; s++) { const q = qOf(s); t += (m - s) * (q * q * q - (q - 1) * (q - 1) * (q - 1)); }
  return t;
}
function comp3QP(m) {
  const m2 = m * m;
  const num = m % 2 === 0
    ? (m2 * m2 - 2 * m * m2 + 4 * m2)
    : (m2 * m2 - 2 * m * m2 + 4 * m2 - 6 * m + 3);
  if (num % 16 !== 0) throw new Error('QP not integral m=' + m);
  return num / 16;
}
function nCk(n, k) { if (k < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return Math.round(r); }

function det4zero(pts) {
  const M = pts.map(([x, y]) => [x * x + y * y, x, y, 1]);
  let det = 0;
  for (let j = 0; j < 4; j++) {
    const sign = (j % 2 === 0) ? 1 : -1;
    const sub = [];
    for (let i = 1; i < 4; i++) {
      const row = [];
      for (let c = 0; c < 4; c++) if (c !== j) row.push(M[i][c]);
      sub.push(row);
    }
    det += sign * M[0][j] * (
      sub[0][0] * (sub[1][1] * sub[2][2] - sub[1][2] * sub[2][1]) -
      sub[0][1] * (sub[1][0] * sub[2][2] - sub[1][2] * sub[2][0]) +
      sub[0][2] * (sub[1][0] * sub[2][1] - sub[1][1] * sub[2][0])
    );
  }
  return det === 0;
}

function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }

function runOne(m) {
  const N = 3 * m;

  // --- 原子列挙: C(3m,4) 全列挙 + det4zero + 行内 ≤2 ---
  const pts = [];
  for (let y = 0; y < 3; y++) for (let x = 0; x < m; x++) pts.push([x, y]);
  const atoms = [];      // 行ごと 32 ビットマスク [rm0, rm1, rm2]
  const atomRc = [];     // 行ごとの点数 (最大2)
  const comb = [];
  function rec(start, depth) {
    if (depth === 4) {
      const rc = [0, 0, 0];
      for (const i of comb) rc[pts[i][1]]++;
      if (rc[0] > 2 || rc[1] > 2 || rc[2] > 2) return;
      if (!det4zero(comb.map(i => pts[i]))) return;
      const rm = [0, 0, 0];
      for (const i of comb) rm[pts[i][1]] |= 1 << pts[i][0];
      atoms.push(rm); atomRc.push(rc);
      return;
    }
    for (let i = start; i < N; i++) { comb.push(i); rec(i + 1, depth + 1); comb.pop(); }
  }
  rec(0, 0);

  let n220 = 0;
  for (const rc of atomRc) {
    if ((rc[0] === 2 && rc[1] === 2) || (rc[0] === 2 && rc[2] === 2) || (rc[1] === 2 && rc[2] === 2)) n220++;
  }
  const is220 = atomRc.map(rc =>
    ((rc[0] === 2 ? 1 : 0) + (rc[1] === 2 ? 1 : 0) + (rc[2] === 2 ? 1 : 0)) === 2 ? 1 : 0);

  // --- ペア（pairsP と uHisto の検証用）---
  const uHisto = new Array(13).fill(0);
  let pairsP = 0;
  const A = atoms, n = A.length;
  for (let i = 0; i < n; i++) {
    const a = A[i];
    for (let j = i + 1; j < n; j++) {
      const b = A[j];
      const u0 = a[0] | b[0], u1 = a[1] | b[1], u2 = a[2] | b[2];
      const c0 = popcount(u0), c1 = popcount(u1), c2 = popcount(u2);
      if (c0 > 3 || c1 > 3 || c2 > 3) continue;
      pairsP++; uHisto[c0 + c1 + c2]++;
    }
  }

  // --- トリプル ---
  const profMap = new Map(); // key "a,b,c" -> {u, triples, comp:[0,0,0,0]}
  function prof(a, b, c) {
    const k = a + ',' + b + ',' + c;
    let e = profMap.get(k);
    if (!e) { e = { u: [a, b, c], triples: 0, comp: [0, 0, 0, 0] }; profMap.set(k, e); }
    return e;
  }
  for (let i = 0; i < n; i++) {
    const a = A[i], ti = is220[i];
    for (let j = i + 1; j < n; j++) {
      const b = A[j];
      const p0 = a[0] | b[0], p1 = a[1] | b[1], p2 = a[2] | b[2];
      if (popcount(p0) > 3 || popcount(p1) > 3 || popcount(p2) > 3) continue;
      const tij = ti + is220[j];
      for (let k = j + 1; k < n; k++) {
        const c = A[k];
        const u0 = p0 | c[0], u1 = p1 | c[1], u2 = p2 | c[2];
        const r0 = popcount(u0), r1 = popcount(u1), r2 = popcount(u2);
        if (r0 > 3 || r1 > 3 || r2 > 3) continue;
        const e = prof(r0, r1, r2);
        e.triples++; e.comp[tij + is220[k]]++;
      }
    }
  }

  const perProfile = [...profMap.values()].sort((x, y) =>
    (x.u[0] - y.u[0]) || (x.u[1] - y.u[1]) || (x.u[2] - y.u[2]));

  // --- 閉形式検証 ---
  const C = bigC(m);
  const g222 = profMap.get('2,2,2');
  const g033 = profMap.get('0,3,3');
  const fComp3 = comp3Sum(m), fQP = comp3QP(m);
  if (fComp3 !== fQP) throw new Error('sum!=QP m=' + m);
  const checks = {
    C_m: C,
    comp3_222: g222 ? g222.comp[3] : 0,
    comp3_222_formula: fComp3,
    comp3_222_match: g222 ? (g222.comp[3] === fComp3) : (fComp3 === 0),
    comp0_222: g222 ? g222.comp[0] : 0,
    comp0_222_formula: 196 * C + 2 * (m - 2),
    comp1_222: g222 ? g222.comp[1] : 0,
    fprime_derived: g222 ? g222.comp[1] - 162 * C : undefined,
    comp2_222: g222 ? g222.comp[2] : 0,
    comp2_222_formula: 36 * C,
    comp3_033: g033 ? g033.comp[3] : 0,
    comp3_033_formula: nCk(m, 3),
    comp3_033_match: g033 ? (g033.comp[3] === nCk(m, 3)) : (nCk(m, 3) === 0),
  };
  checks.comp0_match = checks.comp0_222 === checks.comp0_222_formula;
  checks.comp2_match = checks.comp2_222 === checks.comp2_222_formula;

  return { m, atoms: atoms.length, n220, pairsP, uHisto: uHisto.slice(4, 9), perProfile, checks };
}

function main() {
  const args = process.argv.slice(2);
  const MMIN = parseInt(args[0] || '4', 10);
  const MMAX = parseInt(args[1] || '12', 10);
  const regPath = args[2] || null;
  let reg = null;
  if (regPath) {
    const fs = require('fs');
    const lines = fs.readFileSync(regPath, 'utf8').split('\n').filter(l => l.startsWith('{'));
    reg = new Map();
    for (const l of lines) {
      const j = JSON.parse(l);
      const key = {};
      for (const p of j.perProfile) key[p.u.join(',')] = p;
      reg.set(j.m, { atoms: j.atoms, n220: j.n220, pairsP: j.pairsP, uHisto: j.uHisto, perProfile: key });
    }
  }
  let allOk = true;
  for (let m = MMIN; m <= MMAX; m++) {
    const r = runOne(m);
    let match = null;
    if (reg && reg.has(m)) {
      const g = reg.get(m);
      const diffs = [];
      if (g.atoms !== r.atoms) diffs.push('atoms ' + g.atoms + '!=' + r.atoms);
      if (g.n220 !== r.n220) diffs.push('n220 ' + g.n220 + '!=' + r.n220);
      if (g.pairsP !== r.pairsP) diffs.push('pairsP ' + g.pairsP + '!=' + r.pairsP);
      for (let i = 0; i < 5; i++) if (g.uHisto[i + 4] !== r.uHisto[i]) diffs.push('uHisto[' + (i + 4) + '] ' + g.uHisto[i + 4] + '!=' + r.uHisto[i]);
      const keys = new Set([...Object.keys(g.perProfile), ...r.perProfile.map(p => p.u.join(','))]);
      for (const k of keys) {
        const a = g.perProfile[k];
        const b = r.perProfile.find(p => p.u.join(',') === k);
        if (!a || !b) { diffs.push('profile ' + k + ' missing'); continue; }
        if (Number(a.triples) !== b.triples) diffs.push(k + ' triples ' + a.triples + '!=' + b.triples);
        for (let c = 0; c < 4; c++) if (Number(a.comp[c]) !== b.comp[c]) diffs.push(k + ' comp' + c + ' ' + a.comp[c] + '!=' + b.comp[c]);
      }
      match = diffs.length === 0;
      if (!match) allOk = false;
      r.reg_match = match;
      if (!match) r.reg_diffs = diffs;
    }
    const c = r.checks;
    if (!c.comp3_222_match || !c.comp0_match || !c.comp2_match || !c.comp3_033_match) allOk = false;
    console.log(JSON.stringify(r));
  }
  console.error('ALL_OK=' + allOk);
}
main();
