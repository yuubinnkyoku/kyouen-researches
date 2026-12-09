#!/usr/bin/env node
'use strict';
// pell_ramp_33m.js — K1936 F成分ペル計数 N_C/N_D/N_F のランプ分解（全称定理）の機械検証
//
// 定理（本スクリプトが検証する有限部分+全称補題の機械較正）:
//   numC: N_C(m) = 2(m−2)⁺ + 4·Σ_{j≥1} (m − x'_j)⁺
//         (x'_j) = (1+√3)(2+√3)^j の x 座標: 5, 19, 71, 265, 989, 3691, ...
//         漸化式 x'_{j+2} = 4x'_{j+1} − x'_j
//   numD: N_D(m) = 4·Σ_{j≥1} (m − u_j)⁺
//         (u_j) = (2+√3)^j の x 座標: 2, 7, 26, 97, 362, 1351, ...
//   numF: N_F(m) = 2·Σ_{k≥0} (m − w_k)⁺ + 2·Σ_{j≥1} (m − u'_j)⁺
//         (u'_k, v'_k) = (5+2√6)^k の係数: w_k = 2u'_k + 4v'_k
//         w: 2, 18, 178, 1762, 17424, ... / u': 5, 49, 485, 4801, 47525, ...
//         厳密交互: w_k < u'_{k+1} < w_{k+1}
//   漸近: N_C ~ N_D ~ (4/ln(2+√3))·m·ln m ≈ 3.0359·m·ln m
//         N_F ~ (4/ln(5+2√6))·m·ln m ≈ 1.7449·m·ln m
//
// 検証経路（3重独立）:
//   A: (b,c) グリッド直接列挙（fmodel Norbit と同意味・独立実装）
//   B: ペル軌道生成（単数乗法・BigInt）から直接 span 計算 → 2Σ_{k∈ℤ}(m−span_k)⁺
//   C: 閉形式ランプ列（漸化式生成）→ 上記公式
//   加えて: 軌道完備性（|x|,|y|≤10^5 の全解が軌道に属するか）・
//   閉形式span主張（span_k = x'_j 等）の全軌道点検査・出版値(m=31..60)照合・
//   漸近定数の数値確認・啓動スケジュール出力。
//
// 実行: node pell_ramp_33m.js

const out = [];
const log = (s) => { out.push(s); console.log(s); };
let FAIL = 0;
const check = (cond, label) => { if (!cond) { FAIL++; log(`  !! FAIL: ${label}`); } };

// ---------- 共通: Q と span（fmodel_33m.js Norbit と同意味・独立実装） ----------
// 実高さ差: db = b, dc = c, dh = λb + μc / span = max(0,db,dc,dh) − min(0,db,dc,dh)
const ORBITS = {
  numC: { lam: 2, mu: 2, q: (b, c) => b*b + 4*b*c + c*c === -2 },
  numD: { lam: -3, mu: 2, q: (b, c) => c*c - 6*b*c + 6*b*b === 1 },
  numF: { lam: -4, mu: 2, q: (b, c) => 10*b*b - 8*b*c + c*c === 1 },
};
function spanOf(name, b, c) {
  const { lam, mu } = ORBITS[name];
  const db = b, dc = c, dh = lam*b + mu*c;
  return Math.max(0, db, dc, dh) - Math.min(0, db, dc, dh);
}
// BigInt 版 span（|k|≤25 の軌道点は ~10^25 まで届くため閉形式検査はこちらで厳密に）
function spanOfB(name, B, C) {
  const { lam, mu } = ORBITS[name];
  const dh = BigInt(lam)*B + BigInt(mu)*C;
  let hi = 0n, lo = 0n;
  for (const v of [B, C, dh]) { if (v > hi) hi = v; if (v < lo) lo = v; }
  return hi - lo;
}
// 経路A: グリッド直接計数（span < m ⟹ |b|,|c| < m）
function gridN(name, m) {
  let cnt = 0;
  for (let b = -(m-1); b <= m-1; b++) for (let c = -(m-1); c <= m-1; c++) {
    if (!ORBITS[name].q(b, c)) continue;
    const s = spanOf(name, b, c);
    if (s < m) cnt += m - s;
  }
  return cnt;
}

// ---------- 経路B: ペル軌道生成（BigInt・単数乗法） ----------
// (x,y) → 単数乗法。numC/numD: 2+√3 (x'=2x+3y, y'=x+2y)、逆 2−√3。
// numF: 5+2√6 (x'=5x+12y, y'=2x+5y)、逆 5−2√6。
const UNIT = {
  s3:  { fwd: (x, y) => [2n*x + 3n*y, x + 2n*y],  bwd: (x, y) => [2n*x - 3n*y, -x + 2n*y] },
  s6:  { fwd: (x, y) => [5n*x + 12n*y, 2n*x + 5n*y], bwd: (x, y) => [5n*x - 12n*y, -2n*x + 5n*y] },
};
// (x,y) → (b,c): numC: x=b+2c, y=c / numD: x=c−3b, y=b / numF: x=c−4b, y=b
const TO_BC = {
  numC: (x, y) => [x - 2n*y, y],
  numD: (x, y) => [y, x + 3n*y],
  numF: (x, y) => [y, x + 4n*y],
};
// 各軌道の始点・単数（k=0 の点と、k=1 を与える fwd）
const FAM = {
  numC: { unit: 's3', start: [1n, 1n] },          // (1+√3)(2+√3)^0
  numD: { unit: 's3', start: [1n, 0n] },          // (2+√3)^0
  numF: { unit: 's6', start: [1n, 0n] },          // (5+2√6)^0
};
// k∈[−K..K] の軌道点（BigInt）。戻り: {k, x, y}
function orbitPoints(name, K) {
  const { unit, start } = FAM[name];
  const U = UNIT[unit];
  const pts = [];
  // k=0..K
  let p = start;
  for (let k = 0; k <= K; k++) { pts.push({ k, x: p[0], y: p[1] }); p = U.fwd(p[0], p[1]); }
  // k=−1..−K
  p = start;
  for (let k = 1; k <= K; k++) { p = U.bwd(p[0], p[1]); pts.push({ k: -k, x: p[0], y: p[1] }); }
  return pts;
}
// 経路B: 軌道から直接 span を計算して 2Σ_{k∈ℤ}(m−span)⁺
function orbitN(name, m, K) {
  const pts = orbitPoints(name, K);
  let sum = 0n;
  for (const { x, y } of pts) {
    const [B, C] = TO_BC[name](x, y);
    const db = B, dc = C, dh = BigInt(ORBITS[name].lam)*B + BigInt(ORBITS[name].mu)*C;
    const hi = B > dh ? (B > dc ? (B > 0n ? B : 0n) : (dc > dh ? (dc > 0n ? dc : 0n) : (dh > 0n ? dh : 0n))) : 0n; // 使用しない（下の汎用計算で）
    const mx = B > dh ? B : dh, mn = -dh > 0n ? -dh : 0n; // 使用しない
    // 汎用: 4値 max/min
    let a0 = 0n, a1 = B, a2 = C, a3 = dh;
    let hi2 = a0, lo2 = a0;
    for (const v of [a1, a2, a3]) { if (v > hi2) hi2 = v; if (v < lo2) lo2 = v; }
    const s = Number(hi2 - lo2);
    if (s < m) sum += BigInt(m - s);
  }
  return 2n * sum;
}

// ---------- 経路C: 閉形式ランプ列 ----------
// numC: x'_j = (1+√3)(2+√3)^j の x 座標（j≥1: 5,19,71,...）
// numD: u_j = (2+√3)^j の x 座標（j≥1: 2,7,26,...）
// numF: w_k = 2u'_k+4v'_k（k≥0: 2,18,178,...）・u'_j（j≥1: 5,49,485,...）
function genSeq(first2, recur, n) { // recur(a,b) = 次項
  const s = [first2[0], first2[1]];
  while (s.length < n) s.push(recur(s[s.length-1], s[s.length-2]));
  return s;
}
function genSeqB(first2, recur, n) { // BigInt 版（閉形式 span 検査用・厳密）
  const s = [first2[0], first2[1]];
  while (s.length < n) s.push(recur(s[s.length-1], s[s.length-2]));
  return s;
}
const xCB = genSeqB([5n, 19n], (a, b) => 4n*a - b, 26);
const uDB = genSeqB([2n, 7n], (a, b) => 4n*a - b, 26);
const uFB = genSeqB([5n, 49n], (a, b) => 10n*a - b, 26);
const wFB = genSeqB([2n, 18n], (a, b) => 10n*a - b, 26);
const xC = genSeq([5, 19], (a, b) => 4*a - b, 40);          // numC ランプ点
const uD = genSeq([2, 7], (a, b) => 4*a - b, 40);           // numD ランプ点
const uF = genSeq([5, 49], (a, b) => 10*a - b, 40);         // numF u' 列
const wF = genSeq([2, 18], (a, b) => 10*a - b, 40);         // numF w 列
const rampN = {
  numC: (m) => (m > 2 ? 2*(m-2) : 0) + 4*xC.filter(s => s < m).reduce((t, s) => t + (m - s), 0),
  numD: (m) => 4*uD.filter(s => s < m).reduce((t, s) => t + (m - s), 0),
  numF: (m) => 2*wF.filter(s => s < m).reduce((t, s) => t + (m - s), 0) + 2*uF.filter(s => s < m).reduce((t, s) => t + (m - s), 0),
};

// ---------- 1. 閉形式 span 主張の全軌道点検査 ----------
log('=== 1. 閉形式 span 主張の検査（|k| ≤ 25・BigInt 直接 span と閉形式の一致） ===');
{
  const K = 25;
  // numC: span_k = x'_k (k≥1) / span_0 = 2 / span_{−j} = x'_j (j≥1)  【BigInt 厳密比較】
  let ok = 0, bad = 0;
  for (const { k, x, y } of orbitPoints('numC', K)) {
    const [B, C] = TO_BC.numC(x, y);
    const s = spanOfB('numC', B, C);
    const claim = k === 0 ? 2n : xCB[Math.abs(k) - 1];
    if (s === claim) ok++; else { bad++; log(`  numC k=${k} span=${s} claim=${claim}`); }
  }
  log(`  numC: ${ok} 点一致・${bad} 点不一致`);
  check(bad === 0, 'numC 閉形式span');
  // numD: span_k = u_{k+1} (k≥0) / span_{−j} = u_j (j≥1)
  ok = 0; bad = 0;
  for (const { k, x, y } of orbitPoints('numD', K)) {
    const [B, C] = TO_BC.numD(x, y);
    const s = spanOfB('numD', B, C);
    const claim = k >= 0 ? uDB[k] : uDB[-k - 1];
    if (s === claim) ok++; else { bad++; log(`  numD k=${k} span=${s} claim=${claim}`); }
  }
  log(`  numD: ${ok} 点一致・${bad} 点不一致`);
  check(bad === 0, 'numD 閉形式span');
  // numF: span_k = w_k (k≥0) / span_{−j} = u'_j (j≥1)
  ok = 0; bad = 0;
  for (const { k, x, y } of orbitPoints('numF', K)) {
    const [B, C] = TO_BC.numF(x, y);
    const s = spanOfB('numF', B, C);
    const claim = k >= 0 ? wFB[k] : uFB[-k - 1];
    if (s === claim) ok++; else { bad++; log(`  numF k=${k} span=${s} claim=${claim}`); }
  }
  log(`  numF: ${ok} 点一致・${bad} 点不一致`);
  check(bad === 0, 'numF 閉形式span');
  // numF 厳密交互 w_k < u'_{k+1} < w_{k+1}（BigInt・k≤24）
  let alt = true;
  for (let k = 0; k + 1 < 25; k++) if (!(wFB[k] < uFB[k] && uFB[k] < wFB[k+1])) alt = false;
  log(`  numF 厳密交互 w_k < u'_{k+1} < w_{k+1}（k≤24・BigInt）: ${alt ? 'OK' : 'NG'}`);
  check(alt, 'numF 交互');
}

// ---------- 2. 軌道完備性（|x|,|y| ≤ 10^5 の全ペル解が ±軌道に属する） ----------
log('=== 2. 軌道完備性（|x|,|y| ≤ 100000 の全解が単一軌道 ±(基点)(単数)^k に属する） ===');
{
  const isSq = (n) => { if (n < 0) return false; const r = Math.floor(Math.sqrt(Number(n))); return r*r === Number(n); };
  const sqrtI = (n) => { let r = Math.floor(Math.sqrt(Number(n))); while (r*r > Number(n)) r--; while ((r+1)*(r+1) <= Number(n)) r++; return r; };
  for (const [name, rhs, d] of [['x²−3y²=−2 (numC)', -2, 3], ['x²−3y²=1 (numD)', 1, 3], ['x²−6y²=1 (numF)', 1, 6]]) {
    const fam = name.includes('numC') ? 'numC' : name.includes('numD') ? 'numD' : 'numF';
    const pts = orbitPoints(fam, 60);
    const set = new Set();
    for (const { x, y } of pts) { set.add(`${x},${y}`); set.add(`${-x},${-y}`); }
    let total = 0, inOrbit = 0;
    const Y = 100000;
    for (let y = -Y; y <= Y; y++) {
      const x2 = d*y*y + rhs; // x² = d y² + rhs
      if (x2 < 0) continue;
      if (!isSq(x2)) continue;
      const x = sqrtI(x2);
      for (const sx of (x === 0 ? [0] : [x, -x])) {
        total++;
        if (set.has(`${sx},${y}`)) inOrbit++;
      }
    }
    log(`  ${name}: |y|≤10^5 で解 ${total} 個・軌道所属 ${inOrbit} 個 → ${total === inOrbit ? '完備OK' : '不完備!'}`);
    check(total === inOrbit, `軌道完備性 ${name}`);
  }
}

// ---------- 3. 3経路一致（m = 3..400） ----------
log('=== 3. 3経路一致: グリッド直接 vs 軌道直接 vs 閉形式ランプ（m=3..400） ===');
{
  const K = 25; // span ~ β^25 >> 400
  let bad = 0;
  for (let m = 3; m <= 400; m++) {
    for (const name of ['numC', 'numD', 'numF']) {
      const a = gridN(name, m);
      const b = Number(orbitN(name, m, K));
      const c = rampN[name](m);
      if (!(a === b && b === c)) { bad++; if (bad <= 5) log(`  m=${m} ${name}: grid=${a} orbit=${b} ramp=${c}`); }
    }
  }
  log(`  m=3..400 × 3軌道 × 3経路: 違反 ${bad} 件`);
  check(bad === 0, '3経路一致');
}

// ---------- 4. 出版値照合（fmodel_33m.js bigm・m=31..60） ----------
log('=== 4. 出版値照合（fmodel_bigm.log・m=31..60・N(numC)/N(numF)/N(numD)） ===');
{
  const pub = `31 210 136 232
32 220 142 244
33 230 148 256
34 240 154 268
35 250 160 280
36 260 166 292
37 270 172 304
38 280 178 316
39 290 184 328
40 300 190 340
41 310 196 352
42 320 202 364
43 330 208 376
44 340 214 388
45 350 220 400
46 360 226 412
47 370 232 424
48 380 238 436
49 390 244 448
50 400 252 460
51 410 260 472
52 420 268 484
53 430 276 496
54 440 284 508
55 450 292 520
56 460 300 532
57 470 308 544
58 480 316 556
59 490 324 568
60 500 332 580`.split('\n').map(l => l.split(' ').map(Number));
  let bad = 0;
  for (const [m, nc, nf, nd] of pub) {
    if (rampN.numC(m) !== nc || rampN.numF(m) !== nf || rampN.numD(m) !== nd) {
      bad++; log(`  m=${m}: ramp C=${rampN.numC(m)}/F=${rampN.numF(m)}/D=${rampN.numD(m)} vs pub ${nc}/${nf}/${nd}`);
    }
  }
  log(`  m=31..60: 違反 ${bad} 件（C/F/D 全一致ならランプ模型は出版確定値と完全整合）`);
  check(bad === 0, '出版値照合');
}

// ---------- 5. 啓動スケジュール ----------
log('=== 5. 啓動スケジュール（ΔN の段差: m = span+1 で跳ぶ） ===');
{
  log('  N_C: 初項 2 (m≥3)・各 x\'_j+1 で +4:');
  log(`    spans: 2, ${xC.slice(0, 10).join(', ')}, ...`);
  log(`    ΔN_C(m) = 2 + 4·#{j: x\'_j < m} → 段差位置 m = ${xC.slice(0, 8).map(s => s+1).join(', ')}, ...`);
  log('  N_D: 各 u_j+1 で +4:');
  log(`    spans: ${uD.slice(0, 10).join(', ')}, ...`);
  log(`    ΔN_D(m) = 4·#{j: u_j < m} → 段差位置 m = ${uD.slice(0, 8).map(s => s+1).join(', ')}, ...`);
  log('  N_F: w/u 厳密交互・各 +2:');
  const inter = [];
  for (let k = 0; k < 8; k++) { inter.push(wF[k]); inter.push(uF[k]); }
  log(`    spans(交互): ${inter.join(', ')}, ...`);
  log(`    ΔN_F(m) = 2·#{k: w_k<m} + 2·#{j: u'_j<m}`);
}

// ---------- 6. 漸近定数の数値確認 ----------
log('=== 6. 漸近定数（N(m)/(m·ln m) → 4/ln β） ===');
{
  const LN_B3 = Math.log(2 + Math.sqrt(3)), LN_B6 = Math.log(5 + 2*Math.sqrt(6));
  log(`  理論値: 4/ln(2+√3) = ${(4/LN_B3).toFixed(6)} (numC/numD)・4/ln(5+2√6) = ${(4/LN_B6).toFixed(6)} (numF)`);
  for (const m of [1000, 10**6, 10**9, 10**12, 10**15]) {
    const nc = rampN.numC(m), nd = rampN.numD(m), nf = rampN.numF(m);
    const lml = m * Math.log(m);
    log(`  m=${m.toExponential(0)}: C=${(nc/lml).toFixed(6)} D=${(nd/lml).toFixed(6)} F=${(nf/lml).toFixed(6)} | 4NC+8ND+8NF = ${((4*nc+8*nd+8*nf)/lml).toFixed(6)} (理論 ${(48/LN_B3 + 32/LN_B6).toFixed(6)})`);
  }
}

// ---------- 7. 大規模グリッドサンプル照合（経路A vs C・m=1000/2000） ----------
log('=== 7. 大規模サンプル（グリッド vs 閉形式・m=1000, 2000） ===');
{
  for (const m of [1000, 2000]) {
    for (const name of ['numC', 'numD', 'numF']) {
      const a = gridN(name, m), c = rampN[name](m);
      check(a === c, `大規模 m=${m} ${name}`);
      log(`  m=${m} ${name}: grid=${a} ramp=${c} ${a === c ? 'OK' : 'NG'}`);
    }
  }
}

log(FAIL === 0 ? '\nALL_CHECKS_PASS' : `\nFAILURES: ${FAIL}`);
if (FAIL !== 0) process.exitCode = 1;
require('fs').writeFileSync(__dirname + '/../output/pell_ramp_33m.log', out.join('\n') + '\n');
