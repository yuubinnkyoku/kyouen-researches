#!/usr/bin/env node
// q5_corr.js — K2049 特異級数 c_h = κ(v₂(h))·σ₋₁^odd(h) の還元定理の機械検証
//
// 対象: f(n) = Σ_{d|n} χ₄(d) = r₂(n)/4（Z[i] のノルム n のイデアル数）。
//   c_h(x) = (1/x) Σ_{n≤x} f(n) f(n+h)          （全格子上の相関）
//   c^{oo}_h(x) = (2/x) Σ_{n odd≤x} f(n) f(n+h)  （奇数部分格子上の相関）
//
// 還元定理（本キット README で紙証明）:
//   (i)  S := Σ_{gcd(a,b)=1} χ₄(a)χ₄(b)/(ab) = L(1,χ₄)²·Σ_{k odd} μ(k)/k² = 1/2（厳密）。
//   (ii) パリティ漸化式（厳密）: c_h = (1/2)c_{h/2} + (1/2)c^{oo}_h（h 偶数）。
//   (iii) h ≡ 2 (mod 4) ⟹ c^{oo}_h ≡ 0（恒等的）。
//   (iv) [A] 奇数 h: c_h = (1/2)σ₋₁(h)（ナイーブCRTが漸近的に正しい）
//        [B] h ≡ 0 (mod 4): c^{oo}_h = σ₋₁^odd(h)（普遍2×: ナイーブのちょうど2倍）
//   と仮定すると κ(v) = 1−3/2^{v+1} が帰納法で全 h に従う。
//
// 本スクリプトの検証:
//   R1: [A] 奇数 h ≤ 127 の c_h·2/σ₋₁(h) → 1
//   R2: [B] h = 4m ≤ 256（m 奇）の c^{oo}_h/σ₋₁^odd(h) → 1（普遍性・K2049はh=4,8,12,16のみ）
//   R3: h ≡ 2 (mod 4) の c^{oo}_h → 0（恒等的消滅の再確認）
//   R4: 全 h ≤ 128 で c_h/(κ(v₂(h))·σ₋₁^odd(h)) → 1（閉形式の全数確認）
//   R5: T₁ = c_1 定数 1/2・T₂ = (1/2)Σ_{n odd}f(n)f(n+4) 定数 1/2（K2049 供給定数）
//   R6: S 恒等式の数値確認（μ和 8/π² × (π/4)² = 1/2）
//   R7: 2-adic 局所密度: B_k(h)/A_k(1) → 1（h ≡ 0 mod 4・2×の局所化）
//       A_k(h) = #{(a,b,c,d) mod 2^k: c²+d² ≡ a²+b²+h}（無制約）
//       B_k(h) = 同・a²+b² 奇（n odd 制約）
//
// usage: node q5_corr.js <out.json>
'use strict';
const fs = require('fs');
const OUT = process.argv[2] || 'output/q5_corr.json';

const X = 10000000;
const HMAX = 256;
const N = X + HMAX + 1;
const SNAP = [2000000, 5000000, 10000000];
const t0 = Date.now();

// ---------- SPF sieve ----------
const spf = new Int32Array(N);
for (let i = 2; i < N; i++) {
  if (!spf[i]) for (let j = i; j < N; j += i) if (!spf[j]) spf[j] = i;
}

// ---------- f(n) = Σ_{d|n} χ₄(d) ----------
const f = new Int32Array(N);
f[1] = 1;
for (let n = 2; n < N; n++) {
  const p = spf[n];
  let m = n, e = 0;
  while (m % p === 0) { m /= p; e++; }
  let fp;
  if (p === 2) fp = 1;
  else if (p % 4 === 1) fp = e + 1;
  else fp = (e & 1) ? 0 : 1;
  f[n] = fp * f[m];
}
console.log('sieve+f done', Date.now() - t0, 'ms');

// ---------- 相関 ----------
const FULL_H = []; for (let h = 1; h <= 128; h++) FULL_H.push(h);
const ODD_H = []; for (let h = 4; h <= 256; h += 4) ODD_H.push(h);
for (let h = 2; h <= 34; h += 4) ODD_H.push(h);
const fhIdx = new Int32Array(129).fill(-1);
FULL_H.forEach((h, i) => fhIdx[h] = i);
const ohIdx = new Map();
ODD_H.forEach((h, i) => ohIdx.set(h, i));
const accF = new Float64Array(FULL_H.length);
const accO = new Float64Array(ODD_H.length);
const snapshots = SNAP.map(x => ({ x, accF: new Float64Array(FULL_H.length), accO: new Float64Array(ODD_H.length) }));
let si = 0;
const FL = FULL_H.length, OL = ODD_H.length;
for (let n = 1; n <= X; n++) {
  const fn = f[n];
  if (fn !== 0) {
    for (let i = 0; i < FL; i++) accF[i] += fn * f[n + FULL_H[i]];
    if (n & 1) for (let i = 0; i < OL; i++) accO[i] += fn * f[n + ODD_H[i]];
  }
  if (si < SNAP.length && n === SNAP[si]) {
    snapshots[si].accF.set(accF); snapshots[si].accO.set(accO); si++;
  }
}
console.log('corr done', Date.now() - t0, 'ms');

// ---------- 解析 ----------
function sigmaOdd(h) { // σ₋₁^odd(h) = Σ_{d|h, d odd} 1/d
  let s = 0;
  for (let d = 1; d <= h; d += 2) if (h % d === 0) s += 1 / d;
  return s;
}
function v2(h) { let v = 0; while ((h & 1) === 0) { h >>= 1; v++; } return v; }
function kappa(v) { return v === 0 ? 0.5 : 1 - 3 / Math.pow(2, v + 1); }

const R = { script: 'q5_corr.js', X, SNAP, elapsed_ms: 0 };
R.snaps = snapshots.map(s => {
  const c = {}, coo = {};
  FULL_H.forEach((h, i) => c[h] = s.accF[i] / s.x);
  ODD_H.forEach((h, i) => coo[h] = 2 * s.accO[i] / s.x);
  return { x: s.x, c_h: c, c_oo_h: coo };
});

// R1: 奇数 h
R.R1_odd_h = R.snaps.map(s => {
  const rows = [];
  let worst = 0, worstH = 0;
  for (let h = 1; h <= 127; h += 2) {
    const ratio = s.c_h[h] * 2 / sigmaOdd(h);
    rows.push({ h, ratio });
    if (Math.abs(ratio - 1) > worst) { worst = Math.abs(ratio - 1); worstH = h; }
  }
  return { x: s.x, worst_dev: worst, worst_h: worstH, sample: rows.filter(r => [1, 3, 15, 35, 63, 105, 127].includes(r.h)) };
});
// R2: h ≡ 0 mod 4 普遍性
R.R2_oo_universality = R.snaps.map(s => {
  const rows = [];
  let worst = 0, worstH = 0;
  for (let h = 4; h <= 256; h += 4) {
    const ratio = s.c_oo_h[h] / sigmaOdd(h);
    rows.push({ h, sigma_odd: sigmaOdd(h), ratio });
    if (Math.abs(ratio - 1) > worst) { worst = Math.abs(ratio - 1); worstH = h; }
  }
  return { x: s.x, worst_dev: worst, worst_h: worstH, sample: rows.filter(r => [4, 8, 12, 20, 28, 44, 60, 100, 180, 252].includes(r.h)) };
});
// R3: h ≡ 2 mod 4 消滅
R.R3_oo_vanishing = R.snaps.map(s => {
  const rows = [];
  for (let h = 2; h <= 34; h += 4) rows.push({ h, c_oo: s.c_oo_h[h] });
  return { x: s.x, max_abs: Math.max(...rows.map(r => Math.abs(r.c_oo))), rows };
});
// R4: 全 h ≤ 128 閉形式
R.R4_closed_form = R.snaps.map(s => {
  let worst = 0, worstH = 0;
  for (let h = 1; h <= 128; h++) {
    const pred = kappa(v2(h)) * sigmaOdd(h);
    const ratio = s.c_h[h] / pred;
    if (Math.abs(ratio - 1) > worst) { worst = Math.abs(ratio - 1); worstH = h; }
  }
  return { x: s.x, worst_dev: worst, worst_h: worstH };
});
// R5: T₁, T₂ 定数
R.R5_supply = R.snaps.map(s => {
  const T1 = s.c_h[1];                              // c_1 → 1/2
  const T2c = s.c_oo_h[4] / 2;                      // (1/x)Σ_{n odd} f(n)f(n+4) → 1/2
  return { x: s.x, c1: T1, T2_over_x: T2c, naive_T2: 0.25 };
});
// R6: S 恒等式
{
  let muSum = 0;
  for (let k = 1; k <= 1000000; k += 2) {
    // μ(k) from spf
    let m = k, mu;
    if (k === 1) mu = 1;
    else {
      let p = spf[k]; let e = 0;
      while (m % p === 0) { m /= p; e++; }
      mu = (e > 1) ? 0 : (m === 1 ? -1 : ((f[m] !== undefined) ? 0 : 0));
      // μ(k) = μ(p^e)·μ(m) — p^e with e≥2 gives 0
      if (e === 1 && m > 1) {
        // μ(m) via full factorization
        let mm = m, res = 1;
        let ok = true;
        while (mm > 1) {
          const pp = spf[mm]; let ee = 0;
          while (mm % pp === 0) { mm /= pp; ee++; }
          if (ee > 1) { ok = false; break; }
          res = -res;
        }
        mu = ok ? -res : 0;
      }
    }
    if (mu !== 0) muSum += mu / (k * k);
  }
  const eight_over_pi2 = 8 / (Math.PI * Math.PI);
  const L1 = Math.PI / 4;
  R.R6_S_identity = {
    mu_sum_odd_1e6: muSum,
    eight_over_pi2: eight_over_pi2,
    mu_sum_ratio: muSum / eight_over_pi2,
    L1_chi4: L1,
    S_numeric: L1 * L1 * muSum,
    S_exact: 0.5,
    S_dev: L1 * L1 * muSum - 0.5
  };
}

// R7: 2-adic 局所密度
R.R7_2adic = [];
for (let k = 1; k <= 12; k++) {
  const M = 1 << k;
  const cnt = new Float64Array(M);
  for (let a = 0; a < M; a++) {
    const a2 = (a * a) % M;
    for (let b = 0; b < M; b++) {
      cnt[(a2 + (b * b) % M) % M]++;
    }
  }
  const row = { k, M };
  const hs = [1, 5, 9, 2, 4, 8, 12, 20, 28, 60, 252];
  for (const h of hs) {
    let A = 0, B = 0;
    for (let s = 0; s < M; s++) {
      const c2 = cnt[(s + h) % M];
      A += cnt[s] * c2;
      if (s & 1) B += cnt[s] * c2;
    }
    row['A_' + h] = A / Math.pow(M, 3);
    row['B_' + h] = B / Math.pow(M, 3);
  }
  // 主要比: h≡0(4) の B/A_1（→1 なら 2×は2-adic）と h奇の A_h/A_1（→1）
  row['B4_over_A1'] = row['B_4'] / row['A_1'];
  row['B20_over_A1'] = row['B_20'] / row['A_1'];
  row['B252_over_A1'] = row['B_252'] / row['A_1'];
  row['A5_over_A1'] = row['A_5'] / row['A_1'];
  row['A9_over_A1'] = row['A_9'] / row['A_1'];
  row['B4_over_halfA4'] = row['B_4'] / (row['A_4'] / 2);
  R.R7_2adic.push(row);
}

// R8: パリティ漸化式の残差チェック（恒等式・c_oo 測定済みの h のみ）
R.R8_recursion = R.snaps.map(s => {
  let worst = 0, worstH = 0;
  for (const h of ODD_H) {
    if (h > 128) continue;
    const resid = s.c_h[h] - 0.5 * s.c_h[h / 2] - 0.5 * s.c_oo_h[h];
    if (Math.abs(resid) > worst) { worst = Math.abs(resid); worstH = h; }
  }
  return { x: s.x, worst_resid: worst, worst_h: worstH };
});

R.elapsed_ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(R, null, 1));
console.log('R1 worst:', R.R1_odd_h.map(r => r.worst_dev.toFixed(4)));
console.log('R2 worst:', R.R2_oo_universality.map(r => r.worst_dev.toFixed(4)));
console.log('R3 max:', R.R3_oo_vanishing.map(r => r.max_abs));
console.log('R4 worst:', R.R4_closed_form.map(r => r.worst_dev.toFixed(4)));
console.log('R5:', JSON.stringify(R.R5_supply));
console.log('R6 S:', R.R6_S_identity.S_numeric, 'dev', R.R6_S_identity.S_dev);
console.log('R7 B4/A1 by k:', R.R7_2adic.map(r => r.B4_over_A1.toFixed(4)).join(' '));
console.log('R7 B20/A1:', R.R7_2adic.map(r => r.B20_over_A1.toFixed(4)).join(' '));
console.log('R7 A5/A1:', R.R7_2adic.map(r => r.A5_over_A1.toFixed(4)).join(' '));
console.log('R7 B4/(A4/2):', R.R7_2adic.map(r => r.B4_over_halfA4.toFixed(4)).join(' '));
console.log("R8 worst resid:", R.R8_recursion.map(r => r.worst_resid));
console.log("DONE", R.elapsed_ms, "ms");
