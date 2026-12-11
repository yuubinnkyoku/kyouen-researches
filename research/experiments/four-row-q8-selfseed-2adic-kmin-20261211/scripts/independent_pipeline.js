#!/usr/bin/env node
// independent_pipeline.js — K2148 アメンド 1 の独立検証パイプライン（BigInt・依存なし）
//
// 出版データの m_p / kmin を使わず、(u,v,case) から出発して:
//   D'' 公式 → √D'' の連分数（周期 T・収束項）→ η mod w（norm+1 基本単元・T 奇なら ε²）
//   → 各素数冪で η² の位数 m_p を独立再計算 → T1（全偶数・v2 一定）→ T2（kmin = lcm/2）
//   → 軌道歩行（可解: 初到達 = kmin・解集合 {kmin(2j+1)} / 不可解: 全周期で hit なし）
// を検証する。環 ℤ[√D'']/n の演算はすべて BigInt（3因子積の Number オーバーフロー
// （w^3 > 2^53・K2148 実装教訓）を構造的に排除）。
//
// 入力: data/solvable_samples.json（68 族・T <= 3000・kmin <= 30000 を軌道歩行可能な範囲で選択）
//       data/unsolvable_samples.json（50 族・crt 25 + odd-order 25）
// 出力: 結果 JSON（stdout）+ exit code（0 = ALL PASS）
//
// 不可解側の「全周期で hit なし」は有限歩行による厳密判定である:
// η は norm 1 で環 ℤ[√D'']/w の単元なので η^k mod w は純周期的で、
// 周期は lcm(n_p)（n_p = ord(η mod p^a) ∈ {m_p, 2m_p}）で 2*lcm(m_p) を割る。
// よって k = 1..2*lcm(m_p) に x_k ≡ 0 (mod w) がなければ可解性は厳密に否定される。

'use strict';
const fs = require('fs');
const path = require('path');

const DATA_DIR = process.env.DATA_DIR || path.resolve(__dirname, '..', 'data');

function isqrt(n) { if (n < 2n) return n; let x = n, y = (x + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }

// √D の連分数: as = [a_0, ..., a_T]（a_T = 2*a_0）を返す
function cf(D) {
  const a0 = isqrt(D);
  let m = 0n, d = 1n, a = a0;
  let T = 0;
  const as = [Number(a)];
  for (;;) {
    m = d * a - m;
    d = (D - m * m) / d;
    a = (a0 + m) / d;
    T++;
    as.push(Number(a));
    if (a === 2n * a0) break;
  }
  return { T, as };
}

function v2(n) { let c = 0; while (n % 2 === 0) { n /= 2; c++; } return c; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// 1族の独立検証
function verifyFamily(s, expectSolvable) {
  const u = s.u, v = s.v, cs = s.cs, w = u * v;
  const res = { u, v, cs, w, obs: s.obs || null };
  const Dpp = cs === 1 ? (u * u + v * v) * (4 * u * u + v * v) : (u * u + v * v) * (u * u + 4 * v * v);
  res.okDpp = Dpp === s.Dpp;
  if (w === 1) { res.trivialW1 = true; return res; } // (1,1,2) = 9/1 傾き: 全 k で可解
  const W = BigInt(w);
  const D = BigInt(Dpp);
  const { T, as } = cf(D);
  res.okT = T === s.T;
  // 収束項 p_{T-1}, q_{T-1} を mod w で（BigInt）
  let pm2 = 0n, pm1 = 1n, qm2 = 1n, qm1 = 0n, pT = 0n, qT = 0n;
  for (let k = 0; k <= T - 1; k++) {
    const ak = BigInt(as[k]);
    const p = (ak * pm1 + pm2) % W;
    const q = (ak * qm1 + qm2) % W;
    pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
    if (k === T - 1) { pT = p; qT = q; }
  }
  const Dm = D % W;
  const mulR = (A, B) => [(A[0] * B[0] + Dm * A[1] * B[1]) % W, (A[0] * B[1] + A[1] * B[0]) % W];
  let eta;
  if (T % 2 === 0) eta = [pT, qT]; else eta = mulR([pT, qT], [pT, qT]); // T 奇: η = ε²
  res.normEta = (((eta[0] * eta[0] - Dm * eta[1] * eta[1]) % W) + W) % W === 1n;
  // 各素数冪で η² の位数 m_p を独立計算
  const mCalc = [];
  for (const o of s.primes || s.ords) {
    const P = BigInt(o.pa !== undefined ? o.pa : o[1]);
    const Dn = D % P;
    const mulN = (A, B) => [(A[0] * B[0] + Dn * A[1] * B[1]) % P, (A[0] * B[1] + A[1] * B[0]) % P];
    const eN = [eta[0] % P, eta[1] % P];
    const rho = mulN(eN, eN);
    let k = 1, cur = rho;
    while (!(cur[0] === 1n && cur[1] === 0n)) { cur = mulN(cur, rho); k++; if (k > 5000000) break; }
    mCalc.push(k);
  }
  res.mCalc = mCalc;
  const pub = (s.primes || s.ords).map((o) => (o.m !== undefined ? o.m : o[2]));
  res.mMatch = mCalc.every((m, i) => m === pub[i]);
  const allEven = mCalc.every((m) => m % 2 === 0);
  const hasOdd = mCalc.some((m) => m % 2 === 1);
  const v2Const = new Set(mCalc.map(v2)).size === 1;
  res.allEven = allEven; res.hasOdd = hasOdd; res.v2Const = v2Const;
  let L = 1; for (const m of mCalc) L = L / gcd(L, m) * m;
  res.lcmM = L;
  if (expectSolvable) {
    res.kminCalc = L / 2;
    res.okKmin = res.kminCalc === s.kmin;
    // 軌道歩行: 初到達と解集合 {kmin(2j+1)}
    let st = eta.slice(), first = -1;
    const hits = [];
    for (let k = 1; k <= 5 * s.kmin; k++) {
      if (st[0] === 0n) { if (first < 0) first = k; hits.push(k); if (hits.length >= 3) break; }
      st = mulR(st, eta);
    }
    res.firstHit = first;
    res.okFirst = first === s.kmin;
    res.okPattern = hits.length >= 3 && hits[0] === s.kmin && hits[1] === 3 * s.kmin && hits[2] === 5 * s.kmin;
    res.pass = res.okDpp && res.okT && res.normEta && res.mMatch && allEven && v2Const && res.okKmin && res.okFirst && res.okPattern;
  } else {
    // T1 による障害予測
    res.t1Predict = s.obs === 'crt' ? (allEven && !v2Const) : hasOdd;
    // 全周期軌道歩行（周期 lcm(n_p) | 2*lcm(m_p)）: hit なければ可解性の厳密否定
    let st = eta.slice(), hit = -1;
    for (let k = 1; k <= 2 * L; k++) {
      if (st[0] === 0n) { hit = k; break; }
      st = mulR(st, eta);
    }
    res.firstHit = hit;
    res.noHitConfirmed = hit === -1;
    res.pass = res.okDpp && res.okT && res.normEta && res.mMatch && res.t1Predict && res.noHitConfirmed;
  }
  return res;
}

const solvable = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'solvable_samples.json'), 'utf8'));
const unsolvable = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'unsolvable_samples.json'), 'utf8'));
const results = {
  generated: new Date().toISOString(),
  solvable: solvable.map((s) => verifyFamily(s, true)),
  unsolvable: unsolvable.map((s) => verifyFamily(s, false))
};
const cnt = (arr, f) => arr.filter(f).length;
results.summary = {
  solvable: {
    n: results.solvable.length,
    nReal: cnt(results.solvable, (x) => !x.trivialW1),
    pass: cnt(results.solvable, (x) => x.pass),
    trivialW1: cnt(results.solvable, (x) => x.trivialW1)
  },
  unsolvable: {
    n: results.unsolvable.length,
    pass: cnt(results.unsolvable, (x) => x.pass),
    crt: cnt(results.unsolvable, (x) => x.obs === 'crt'),
    oddOrder: cnt(results.unsolvable, (x) => x.obs === 'odd-order')
  }
};
results.allPass =
  results.summary.solvable.pass === results.summary.solvable.nReal &&
  results.summary.solvable.trivialW1 === 1 &&
  results.summary.unsolvable.pass === results.summary.unsolvable.n;
console.log(JSON.stringify(results, null, 1));
process.exit(results.allPass ? 0 : 1);
