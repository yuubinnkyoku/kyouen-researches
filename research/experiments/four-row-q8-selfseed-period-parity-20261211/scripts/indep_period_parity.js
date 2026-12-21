#!/usr/bin/env node
// indep_period_parity.js — 定理E（周期偶奇二分法）の独立検証（BigInt・依存なし）
//
// 出版データの m_p / T / kmin を使わず、(u,v,cs) から出発して:
//   D'' 公式 → √D'' の連分数（周期 T・BigInt）→ ε = 収束項 p_{T-1}/q_{T-1}
//   → T 奇: norm(ε) = -1 の直接検証（mod w）∧ η = ε²（mod w で ε² と一致）
//   → η² の各素数冪での位数 m_p を独立再計算
//   → 定理E 予測: T 奇 ∧ p ≡ 5 (mod 8) ⟹ m_p 奇 / T 奇可解 ⟹ α <= min v2(p-1) - 2
//   → 軌道歩行（可解: 初到達 = kmin / 不可解: 全周期 2*lcm(m_p) で hit なし）
// を検証する。環 ℤ[√D'']/n の演算はすべて BigInt。
//
// 入力: data/{solvable_todd_samples.json, unsolvable_todd_samples.json,
//   unsolvable_teven_ctl_samples.json}
// 出力: 結果 JSON（stdout）+ exit code（0 = ALL PASS）
'use strict';
const fs = require('fs');
const path = require('path');
const DATA_DIR = process.env.DATA_DIR || path.resolve(__dirname, '..', 'data');

function isqrt(n) { if (n < 2n) return n; let x = n, y = (x + 1n) / 2n; while (y < x) { x = y; y = (y + n / x) / 2n; } return x; }
function cf(D) {
  const a0 = isqrt(D);
  let m = 0n, d = 1n, a = a0, T = 0;
  const as = [Number(a)];
  for (;;) {
    m = d * a - m; d = (D - m * m) / d; a = (a0 + m) / d; T++;
    as.push(Number(a));
    if (a === 2n * a0) break;
  }
  return { T, as };
}
function v2(n) { let c = 0; while (n % 2 === 0) { n /= 2; c++; } return c; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function verifyFamily(s, kind) {
  const u = s.u, v = s.v, cs = s.cs, w = u * v;
  const res = { u, v, cs, w, kind, T: null };
  const Dpp = cs === 1 ? (u * u + v * v) * (4 * u * u + v * v) : (u * u + v * v) * (u * u + 4 * v * v);
  res.okDpp = Dpp === s.Dpp;
  const W = BigInt(w), D = BigInt(Dpp);
  const { T, as } = cf(D);
  res.T = T; res.okT = T === s.T;
  res.tOdd = T % 2 === 1;
  // 収束項 p_{T-1}, q_{T-1} を mod w で
  let pm2 = 0n, pm1 = 1n, qm2 = 1n, qm1 = 0n, pT = 0n, qT = 0n;
  for (let k = 0; k <= T - 1; k++) {
    const ak = BigInt(as[k]);
    const p = (ak * pm1 + pm2) % W, q = (ak * qm1 + qm2) % W;
    pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
    if (k === T - 1) { pT = p; qT = q; }
  }
  const Dm = D % W;
  const mulR = (A, B) => [(A[0] * B[0] + Dm * A[1] * B[1]) % W, (A[0] * B[1] + A[1] * B[0]) % W];
  const eps = [pT, qT];
  const norm = (A) => (((A[0] * A[0] - Dm * A[1] * A[1]) % W) + W) % W;
  if (T % 2 === 1) {
    // 定理E の前提の直接検証: norm(ε) = -1 (mod w) ∧ η = ε²
    res.normEps = norm(eps) === (W - 1n) % W;
    res.etaIsEpsSq = true;
    var eta = mulR(eps, eps);
  } else {
    res.normEps = norm(eps) === 1n;
    var eta = eps;
  }
  res.normEta = norm(eta) === 1n % W;
  // 各素数冪で η² の位数 m_p を独立計算
  const entries = s.primes || s.ords;
  const mCalc = [], tArr = [], pArr = [];
  for (const o of entries) {
    const P = BigInt(o.pa);
    const Dn = D % P;
    const mulN = (A, B) => [(A[0] * B[0] + Dn * A[1] * B[1]) % P, (A[0] * B[1] + A[1] * B[0]) % P];
    const eN = [eta[0] % P, eta[1] % P];
    const rho = mulN(eN, eN);
    let k = 1, cur = rho;
    while (!(cur[0] === 1n && cur[1] === 0n)) { cur = mulN(cur, rho); k++; if (k > 5000000) break; }
    mCalc.push(k);
    // pa = p^a の根 p（最小素因子）と v2(p-1)
    let root = o.pa;
    for (let q2 = 2; q2 * q2 <= o.pa; q2++) { if (o.pa % q2 === 0) { root = q2; break; } }
    tArr.push(v2(root - 1)); pArr.push(root);
  }
  res.mCalc = mCalc;
  const pub = entries.map((o) => o.m);
  res.mMatch = mCalc.every((m, i) => m === pub[i]);
  // 定理E 予測（独立 m_p で）
  res.ePredict = { t2OddM: [] };
  for (let i = 0; i < mCalc.length; i++) {
    if (res.tOdd && tArr[i] === 2) res.ePredict.t2OddM.push(mCalc[i] % 2 === 0 ? 'EVEN-VIOL' : 'odd');
  }
  res.eOK = res.ePredict.t2OddM.every((x) => x === 'odd');
  if (kind === 'solvable') {
    const allEven = mCalc.every((m) => m % 2 === 0);
    const alpha = v2(mCalc[0]);
    const v2Const = new Set(mCalc.map(v2)).size === 1;
    res.allEven = allEven; res.v2Const = v2Const; res.alpha = alpha;
    if (res.tOdd) {
      res.alphaBound = Math.min(...tArr) - 2;
      res.d2OK = alpha <= res.alphaBound && tArr.every((t) => t >= 3);
    } else res.d2OK = true;
    let L = 1; for (const m of mCalc) L = L / gcd(L, m) * m;
    res.kminCalc = L / 2; res.okKmin = res.kminCalc === s.kmin;
    let st = eta.slice(), first = -1;
    const hits = [];
    for (let k = 1; k <= 5 * s.kmin; k++) {
      if (st[0] === 0n) { if (first < 0) first = k; hits.push(k); if (hits.length >= 3) break; }
      st = mulR(st, eta);
    }
    res.firstHit = first; res.okFirst = first === s.kmin;
    res.okPattern = hits.length >= 3 && hits[0] === s.kmin && hits[1] === 3 * s.kmin && hits[2] === 5 * s.kmin;
    res.pass = res.okDpp && res.okT && res.normEta && res.mMatch && res.eOK && allEven && v2Const && res.d2OK && res.okKmin && res.okFirst && res.okPattern && (res.tOdd ? res.normEps : true);
  } else {
    // 不可解: 全周期軌道歩行で hit なしの厳密否定 + 定理E 予測
    let L = 1; for (const m of mCalc) L = L / gcd(L, m) * m;
    let st = eta.slice(), hit = -1;
    for (let k = 1; k <= 2 * L; k++) {
      if (st[0] === 0n) { hit = k; break; }
      st = mulR(st, eta);
    }
    res.firstHit = hit; res.noHit = hit === -1;
    res.pass = res.okDpp && res.okT && res.normEta && res.mMatch && res.eOK && res.noHit && (res.tOdd ? res.normEps : true);
  }
  return res;
}

const groups = {
  solvableTodd: JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'solvable_todd_samples.json'), 'utf8')),
  unsolvableTodd: JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'unsolvable_todd_samples.json'), 'utf8')),
  ctlTeven: JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'unsolvable_teven_ctl_samples.json'), 'utf8'))
};
const results = { generated: new Date().toISOString(), groups: {} };
let allPass = true, nEviol = 0;
for (const [name, arr] of Object.entries(groups)) {
  const kind = name === 'solvableTodd' ? 'solvable' : 'unsolvable';
  const rs = arr.map((s) => verifyFamily(s, kind));
  const pass = rs.filter((r) => r.pass).length;
  const eOK = rs.filter((r) => r.eOK).length;
  const tOdd = rs.filter((r) => r.tOdd).length;
  results.groups[name] = { n: rs.length, pass, eOK, tOddN: tOdd, detail: rs };
  if (pass !== rs.length) allPass = false;
  nEviol += rs.length - eOK;
}
results.summary = { allPass, eViolations: nEviol };
console.log(JSON.stringify(results, null, 1));
process.exit(allPass ? 0 : 1);
