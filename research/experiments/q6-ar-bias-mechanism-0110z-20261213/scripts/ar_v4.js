#!/usr/bin/env node
// ar_v4.js — κ_rest の実測プロファイル化: r_p(w) を p = 11, 19 でも実測して
// special-prime の κ_p と generic κ_rest の公式 r 近似を置き換える。
// ar_v3.js との差分:
//   1. v_p 配列と単一 R_p プロファイルを p = 3, 11, 19 で構築（r_p(w) 実測）。
//   2. rOf(p, w): p ∈ {3,11,19} は実測 r（n ≥ 200 の w のみ）、超える w は √ 公式。
//   3. special brute κ_p・generic κ_p とも rOf を使用（v3 は p>3 で公式固定）。
//   4. 出力に singleP（3 素数分のプロファイル）と rUsed フラグを追加。
// 検証対象: h ≤ 64（h = 43 は p = 11, 19 の両 special・v3 で最大偏差 +0.46%）。
//
// 確立された分解:
//   Arpred/Ar = (λ2act/Φ(h)) / (κ/4(h))     [κ/4 = rel/∏λ_p^{act}, rel = Ar/Φ]
//   Φ(h): 2進サイズ効果（クラス0密度超過×h依存クラス対パターン）→ ar_parity.js で実証済み
//   κ(h): 奇素数側。本スクリプトの仮説:
//     κ/4(h) = κ₃(h) · ∏_{p>3} κ_p(h)
//     κ_p(h) = [Σ P̂_h(v,v') g g' r_p(v) r_p(v')] / [Σ P̂_h(v,v') g g']
//              · (E_p[g] / E_p[g·r_p])²
//   ここで P̂_h は p における (v_p(U²+8), v_p((U+h)²+8)) の厳密同時分布、
//   r_p(w) = R_p(w)/R_p(0) は「v_p = w 条件付きの残り素数活動率」のサイズ効果:
//     r_p(w) ≈ √(log X² / log(X²/p^w))   [分子の残り cofactor が p^w 倍小さい]
//   g(w) = [w even]（活動の p 成分）。
//
//   機構: ナイーブモデルは局所構造(v_p)と残り素数のall-even確率を独立と仮定するが、
//   v_p = w は cofactor を p^w 倍縮め、all-even密度 ~ 1/√log(上限) が上がる。
//   ペア相関は (v,v') の h 依存同時構造（auto/collision/generic）を通じて
//   h 依存の系統偏差を受ける。p=3 は常に auto (3|h) か collision (3|h²+32) で
//   構造が h によって劇変するため支配的。
//
// 検証: r₃ プロファイルを実測し、κ₃(h) を厳密同時分布+実測 r で予測、全 h ≤ H で照合。
// さらに S 不偏の補償機構（活動超過分は C が小さい）を (v,v') クラス別 C 平均で実測。
//
// usage: node ar_v4.js <X> <H> <out.json>
'use strict';
const fs = require('fs');
const X = parseInt(process.argv[2] || '10000000', 10);
const H = parseInt(process.argv[3] || '32', 10);
const OUT = process.argv[4] || 'output/ar_v4.json';
const t0 = Date.now();
const log = (s) => process.stderr.write(`[${((Date.now() - t0) / 1000).toFixed(1)}s] ${s}\n`);

function modpow(b, e, m) { let r = 1; b %= m; while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e = Math.floor(e / 2); } return r; }
function sqrtModP(a, p) {
  a %= p; if (a === 0) return 0;
  if (modpow(a, (p - 1) / 2, p) !== 1) return null;
  if (p % 4 === 3) return modpow(a, (p + 1) / 4, p);
  let q = p - 1, s = 0; while (q % 2 === 0) { q /= 2; s++; }
  let z = 2; while (modpow(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = modpow(z, q, p), t = modpow(a, q, p), r = modpow(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t; while (t2 !== 1) { t2 = t2 * t2 % p; i++; }
    const b = modpow(c, 1 << (m - i - 1), p);
    m = i; c = b * b % p; t = t * b % p * b % p; r = r * b % p;
  }
  return r;
}

// ---------- hist 構築（ar_parity.js と同一） ----------
log(`build: sieve primes to ${X}`);
const comp = new Uint8Array(X + 1);
const primes = [];
for (let i = 2; i <= X; i++) {
  if (!comp[i]) { primes.push(i); if (2 * i <= X) for (let j = 2 * i; j <= X; j += i) comp[j] = 1; }
}
const res = new Float64Array(X + 1);
const C = new Int32Array(X + 1);
const blocked = new Uint8Array(X + 1);
for (let U = 1; U <= X; U++) { res[U] = U * U + 8; C[U] = 1; }
log('build: prime-side marking');
for (let pi = 0; pi < primes.length; pi++) {
  const p = primes[pi];
  const cl = p & 7;
  if (cl !== 1 && cl !== 3) continue;
  const a8 = (p - (8 % p)) % p;
  const r = sqrtModP(a8, p);
  if (r === null || (r * r) % p !== a8) continue;
  const isC = (cl === 1);
  for (let s = 0; s < 2; s++) {
    const r0 = s === 0 ? r : p - r;
    for (let U = r0; U <= X; U += p) {
      let m = U * U + 8, v = 0, pv = 1;
      while (m % p === 0) { m /= p; v++; pv *= p; }
      res[U] /= pv;
      if (isC) C[U] *= (v + 1); else if (v & 1) blocked[U] = 1;
    }
  }
}
const deltaSet = new Set();
{ let u = 0, v = 2; while (u <= X) { if (u >= 2) deltaSet.add(u); const nu = 3 * u + 4 * v, nv = 2 * u + 3 * v; u = nu; v = nv; } }
log('build: final pass');
for (let U = 1; U <= X; U++) {
  if (U === 1) { C[U] = 0; continue; }
  if (U % 2 === 1) { }
  else if (U % 4 === 0) { res[U] /= 8; }
  else { blocked[U] = 1; res[U] /= 4; }
  let Cv = C[U];
  const c = res[U];
  if (c > 1) {
    const r8 = c % 8;
    if (r8 === 1) Cv *= 2; else if (r8 === 3) blocked[U] = 1;
  }
  if (blocked[U]) { C[U] = 0; continue; }
  const d = deltaSet.has(U) ? 1 : 0;
  const h2 = Cv - d;
  if (h2 < 0 || (h2 & 1)) { C[U] = 0; continue; }
  C[U] = h2 >> 1;
}
log('build: done');

// ---------- v_p 配列（p = 3, 11, 19: 実測 r プロファイル用） ----------
const VCAP = 14;
const MEAS_P = [3, 11, 19];
const PCAP_P = { 3: 14, 11: 10, 19: 8 }; // 測定・記録する w の上限
const vArrs = {};
for (const p of MEAS_P) {
  const arr = new Uint8Array(X + 1);
  const cap = PCAP_P[p];
  for (let U = 1; U <= X; U++) {
    let m = U * U + 8, v = 0;
    while (v < cap && m % p === 0) { m /= p; v++; }
    arr[U] = v;
  }
  vArrs[p] = arr;
  log(`build: v_${p} array (cap ${cap})`);
}
const v3arr = vArrs[3];

// ---------- 単一 R_p プロファイル実測（p = 3, 11, 19） ----------
const singleP = {}, rMeasP = {};
for (const p of MEAS_P) {
  const cap = PCAP_P[p];
  const prof = [];
  for (let w = 0; w <= cap; w++) prof.push({ w, n: 0, act: 0, csum: 0 });
  const arr = vArrs[p];
  for (let U = 2; U <= X; U++) {
    const w = arr[U];
    prof[w].n++;
    if (C[U] > 0) { prof[w].act++; prof[w].csum += C[U]; }
  }
  const R0 = prof[0].act / prof[0].n;
  const rm = {};
  for (const s of prof) {
    s.R = s.act > 0 ? s.act / s.n : null;
    s.r = s.R !== null ? s.R / R0 : null;
    s.muC = s.act > 0 ? s.csum / s.act : null;
    // 実測 r を採用するのは統計量が十分な w のみ（n ≥ 200）。超える w は公式へ。
    if (s.n >= 200 && s.act > 0) rm[s.w] = s.r;
  }
  singleP[p] = prof;
  rMeasP[p] = rm;
  log(`profile: p=${p} measured r for w ∈ {${Object.keys(rm).join(',')}}`);
}
const rFormula = (p, w) => {
  const d = X * X / Math.pow(p, w);
  if (d <= 10) return null; // cofactor が小さすぎる（該当質量は無視できる程度）
  return Math.sqrt(Math.log(X * X) / Math.log(d));
};
// 実測 r を補間: p ∈ {3,11,19} は実測（n ≥ 200 の偶数 w）、それ以外・範囲外は公式
function rOf(p, w) {
  const m = rMeasP[p];
  if (m !== undefined && m[w] !== undefined) return m[w];
  return rFormula(p, w);
}

// ---------- ペア測定 ----------
log(`measure: pairs h=1..${H}`);
const eligR8 = [0, 1, 3, 5, 7];
const rhoR8 = {}, cntR8 = {};
for (const a of eligR8) { rhoR8[a] = 0; cntR8[a] = 0; }
let activeCnt = 0, sumHist = 0;
for (let U = 2; U <= X; U++) {
  const a8 = U & 7; cntR8[a8]++; sumHist += C[U];
  if (C[U] > 0) { activeCnt++; rhoR8[a8]++; }
}
const N = X - 1, mean = sumHist / N, rho = activeCnt / N;
const rhoA = {};
for (const a of eligR8) rhoA[a] = rhoR8[a] / cntR8[a];

const PCAP = 12;
const HS = [];
for (let h = 1; h <= H; h++) {
  const hi = X - h;
  let aTot = 0, nTot = 0, sTot = 0;
  // Φ 用クラス対
  const cls = {};
  for (const a of eligR8) for (const b of eligR8) cls[a + ',' + b] = { n: 0 };
  // p=3 (v,v') クラス
  const v3cls = [];
  for (let w = 0; w <= PCAP; w++) { v3cls.push([]); for (let w2 = 0; w2 <= PCAP; w2++) v3cls[w].push({ n: 0, act: 0, s: 0 }); }
  for (let U = 2; U <= hi; U++) {
    const v1 = C[U], v2 = C[U + h];
    nTot++;
    const ap = (v1 !== 0 && v2 !== 0) ? 1 : 0;
    if (ap) { aTot++; sTot += v1 * v2; }
    const k = (U & 7) + ',' + ((U + h) & 7);
    if (cls[k]) cls[k].n++;
    const w = v3arr[U] > PCAP ? PCAP : v3arr[U], w2 = v3arr[U + h] > PCAP ? PCAP : v3arr[U + h];
    const e3 = v3cls[w][w2];
    e3.n++;
    if (ap) { e3.act++; e3.s += v1 * v2; }
  }
  let phiSum = 0;
  for (const a of eligR8) for (const b of eligR8) {
    const e = cls[a + ',' + b];
    phiSum += (e.n / nTot) * rhoA[a] * rhoA[b];
  }
  const Phi = phiSum / (rho * rho);
  HS.push({
    h, n: nTot, Ar: (aTot / nTot) / (rho * rho), S: (sTot / nTot) / (mean * mean),
    Phi,
    v3cls: v3cls.map((row, w) => row.map((e, w2) => ({ w, w2, n: e.n, act: e.act, s: e.s }))),
  });
}

// ---------- ナイーブ機械（ar_parity.js と同一） ----------
log('model: naive machinery');
function invMod(a, m) { let [or_, r] = [a % m, m], [os, s] = [1, 0]; while (r !== 0) { const q = Math.floor(or_ / r); [or_, r] = [r, or_ - q * r]; [os, s] = [s, os - q * s]; } return ((os % m) + m) % m; }
const gp = (p, v) => (p % 8 === 1 ? v + 1 : (v % 2 === 0 ? 1 : 0));
const gap_act = (p, v) => (p % 8 === 1 ? 1 : (v % 2 === 0 ? 1 : 0));
function Eg(p, g) {
  if (p % 8 === 1) return g === gp ? (p + 1) / (p - 1) : 1;
  return (p - 1) / (p + 1);
}
function henselChain(p, J) {
  const r = [0];
  const a8 = (p - (8 % p)) % p;
  let rj = sqrtModP(a8, p), qj = (rj * rj + 8) / p;
  r[1] = rj;
  for (let j = 1; j < J; j++) {
    const t = (((-qj) % p + p) % p) * invMod((2 * rj) % p, p) % p;
    const pj = Math.pow(p, j);
    const nr = rj + t * pj;
    const nq = (qj + 2 * rj * t + t * t * pj) / p;
    rj = nr; qj = nq; r[j + 1] = rj;
  }
  return r;
}
const pow = Math.pow;
function depthFor(p, e) {
  const cap = Math.max(2, Math.floor(15.5 / Math.log10(p)) - e - 1);
  const want = p <= 7 ? 14 : p <= 31 ? 8 : p <= 331 ? 6 : p <= 3000 ? 4 : 3;
  return Math.min(want, cap);
}
function lambdaDiv(p, e, h, g) {
  const D = depthFor(p, e);
  const r = henselChain(p, e + D);
  const pe = pow(p, e);
  let num = 0;
  for (let w = 0; w < e; w++) {
    const Pw = w === 0 ? 1 - 2 / p : 2 / pow(p, w) - 2 / pow(p, w + 1);
    num += g(p, w) * g(p, w) * Pw;
  }
  for (let s of [1, -1]) {
    const re = s === 1 ? r[e] : pe - r[e];
    const alpha = [0], beta = [0];
    for (let a = 1; a <= D; a++) {
      const pa = pow(p, a);
      const raj = s === 1 ? r[e + a] : pow(p, e + a) - r[e + a];
      alpha.push((((raj - re) / pe) % pa + pa) % pa);
    }
    for (let b = 1; b <= D; b++) {
      const pb = pow(p, b);
      const rbj = s === 1 ? r[e + b] : pow(p, e + b) - r[e + b];
      beta.push(((((rbj - h - re) / pe) % pb) + pb) % pb);
    }
    const PAB = (a, b) => {
      if (a > D || b > D) return 0;
      if (a === 0 && b === 0) return 1;
      const mn = Math.min(a, b), mx = Math.max(a, b);
      const cons = ((alpha[a] - beta[b]) % pow(p, mn) === 0);
      return cons ? pow(p, -mx) : 0;
    };
    for (let a = 0; a <= D; a++) for (let b = 0; b <= D; b++) {
      const Pab = PAB(a, b) - PAB(a + 1, b) - PAB(a, b + 1) + PAB(a + 1, b + 1);
      if (Pab !== 0) num += (1 / pe) * g(p, e + a) * g(p, e + b) * Pab;
    }
  }
  return num / (Eg(p, g) * Eg(p, g));
}
function lambdaNonDiv(p, h, g) {
  const D = depthFor(p, 0);
  const r = henselChain(p, D);
  const S = (a, b) => {
    if (a > D || b > D) return 0;
    if (a === 0 && b === 0) return 1;
    if (b === 0) return 2 / pow(p, a);
    if (a === 0) return 2 / pow(p, b);
    let s = 0;
    for (const s1 of [1, -1]) for (const s2 of [1, -1]) {
      const ra = s1 === 1 ? r[a] : pow(p, a) - r[a];
      const rb = s2 === 1 ? r[b] : pow(p, b) - r[b];
      if (((ra - (rb - h)) % pow(p, Math.min(a, b))) === 0) s += pow(p, -Math.max(a, b));
    }
    return s;
  };
  let num = 0;
  for (let a = 0; a <= D; a++) for (let b = 0; b <= D; b++) {
    const Pab = S(a, b) - S(a + 1, b) - S(a, b + 1) + S(a + 1, b + 1);
    if (Pab !== 0) num += g(p, a) * g(p, b) * Pab;
  }
  return num / (Eg(p, g) * Eg(p, g));
}
function lambda2(h) {
  const elig = (u) => { const m = ((u % 8) + 8) % 8; return (m === 0 || m === 1 || m === 3 || m === 5 || m === 7) ? 1 : 0; };
  let num = 0;
  for (let U = 0; U < 8; U++) num += elig(U) * elig(U + h);
  return (num / 8) / (0.625 * 0.625);
}
function vpOf(n, p) { let v = 0; while (n % p === 0) { n /= p; v++; } return v; }
function factorize(n) { const out = []; let m = n; for (const p of primes) { if (p * p > m) break; if (m % p === 0) { let a = 0; while (m % p === 0) { m /= p; a++; } out.push([p, a]); } } if (m > 1) out.push([m, 1]); return out; }

// ---------- p=3 厳密同時分布（brute, U mod 3^J） ----------
function joint3(h, J) {
  const M = pow(3, J);
  const P = [];
  for (let w = 0; w <= PCAP; w++) { P.push(new Float64Array(PCAP + 1)); }
  for (let U = 0; U < M; U++) {
    let a = U * U + 8, va = 0;
    while (va < 40 && a % 3 === 0) { a /= 3; va++; }
    let b = (U + h) * (U + h) + 8, vb = 0;
    while (vb < 40 && b % 3 === 0) { b /= 3; vb++; }
    const wa = va > PCAP ? PCAP : va, wb = vb > PCAP ? PCAP : vb;
    P[wa][wb] += 1 / M;
  }
  return P;
}

// ---------- κ_p 計算 ----------
// κ_p(h) = [Σ P̂ gg' r(v) r(v')] / [Σ P̂ gg'] · (E[g]/E[g·r])²
// g(w) = [w even]（p≡3(8)）; generic p の同時分布は解析値、special は brute。
function kappaFromJoint(p, P, rOf_p) {
  let num = 0, den = 0;
  for (let a = 0; a < P.length; a++) for (let b = 0; b < P[a].length; b++) {
    const Pab = P[a][b];
    if (Pab < 1e-14) continue;
    const g = (a % 2 === 0 ? 1 : 0) * (b % 2 === 0 ? 1 : 0);
    if (g === 0) continue;
    const ra = a === 0 ? 1 : rOf_p(a);
    const rb = b === 0 ? 1 : rOf_p(b);
    den += Pab;
    // r 未定義の深い w（cofactor が小）は質量無視できるので r=1 扱い
    num += Pab * (ra === null ? 1 : ra) * (rb === null ? 1 : rb);
  }
  // 単一: E[g] = (p−1)/(p+1); E[g·r] = P(0) + Σ_{w even} P(w) r(w)
  let Eg_ = (p - 1) / (p + 1);
  let Egr = 1 - 2 / p;
  const Pw = (w) => 2 * (p - 1) / pow(p, w + 1);
  for (let w = 2; w <= 12; w += 2) Egr += Pw(w) * rOf_p(w);
  return (num / den) * (Eg_ / Egr) * (Eg_ / Egr);
}
function jointGeneric(p) {
  // (0,0): 1−4/p; (w,0),(0,w): P(v=w)=2(p−1)/p^{w+1}
  const P = [];
  for (let w = 0; w <= PCAP; w++) P.push(new Float64Array(PCAP + 1));
  P[0][0] = 1 - 4 / p;
  for (let w = 1; w <= PCAP; w++) {
    const pw = 2 * (p - 1) / pow(p, w + 1);
    P[w][0] += pw; P[0][w] += pw;
  }
  return P;
}
function jointBrute(p, h, K) {
  const M = pow(p, K);
  const P = [];
  for (let w = 0; w <= PCAP; w++) P.push(new Float64Array(PCAP + 1));
  for (let U = 0; U < M; U++) {
    let a = U * U + 8, va = 0;
    while (va < 40 && a % p === 0) { a /= p; va++; }
    let b = (U + h) * (U + h) + 8, vb = 0;
    while (vb < 40 && b % p === 0) { b /= p; vb++; }
    const wa = va > PCAP ? PCAP : va, wb = vb > PCAP ? PCAP : vb;
    P[wa][wb] += 1 / M;
  }
  return P;
}

log('model: kappa predictions');
const J3 = 12;
for (const row of HS) {
  const h = row.h;
  // naive Arpred
  let lamAct = 1;
  const used = new Set();
  const addP = (p) => {
    if (used.has(p) || p === 2) return; used.add(p);
    if (p % 8 === 5 || p % 8 === 7) return;
    const e = vpOf(h, p);
    lamAct *= e >= 1 ? lambdaDiv(p, e, h, gap_act) : lambdaNonDiv(p, h, gap_act);
  };
  for (const [p] of factorize(h)) addP(p);
  for (const [p] of factorize(h * h + 32)) addP(p);
  for (const p of primes) { if (p > 2000) break; addP(p); }
  row.lam2act = lambda2(h);
  row.Arpred = row.lam2act * lamAct;
  row.ratioA = row.Arpred / row.Ar;
  row.ratioA_2part = row.lam2act / row.Phi;
  row.kappa4_meas = row.ratioA_2part / row.ratioA; // = rel/∏λ

  // κ₃: p=3 厳密同時分布 + 実測 r₃
  const P3 = joint3(h, J3);
  const r3 = (w) => rOf(3, w);
  row.kappa3 = kappaFromJoint(3, P3, r3);

  // κ_p for p>3: generic 解析 + special brute — r ポリシー3変種で同時記録
  //   full: special・generic とも実測 r（p ∈ {11,19}）
  //   sf  : special のみ実測・generic は公式
  //   v3  : ともに公式（v3 の再現・ベースライン）
  let kappaRest = 1, kappaRest_sf = 1, kappaRest_v3 = 1;
  const specials = new Set();
  for (const [p] of factorize(h)) if (p % 8 === 3 && p > 3) specials.add(p);
  for (const [p] of factorize(h * h + 32)) if (p % 8 === 3 && p > 3) specials.add(p);
  const specInfo = [];
  for (const p of specials) {
    const K = p <= 11 ? 6 : p <= 19 ? 5 : p <= 67 ? 4 : p <= 500 ? 3 : 2;
    const P = jointBrute(p, h, K);
    const kpM = kappaFromJoint(p, P, (w) => rOf(p, w));
    const kpF = kappaFromJoint(p, P, (w) => rFormula(p, w));
    kappaRest *= kpM; kappaRest_sf *= kpM; kappaRest_v3 *= kpF;
    specInfo.push({ p, K, kappa: kpM, kappaF: kpF, rSrc: MEAS_P.includes(p) ? 'meas' : 'formula' });
  }
  for (const p of primes) {
    if (p <= 3 || p > 2000) continue;
    if (p % 8 !== 3) continue;
    if (h % p === 0 || (h * h + 32) % p === 0) continue; // special は上で処理
    const P = jointGeneric(p);
    kappaRest *= kappaFromJoint(p, P, (w) => rOf(p, w));
    const kpF = kappaFromJoint(p, P, (w) => rFormula(p, w));
    kappaRest_sf *= kpF; kappaRest_v3 *= kpF;
  }
  row.kappaRest = kappaRest;
  row.kappaRest_sf = kappaRest_sf;
  row.kappaRest_v3 = kappaRest_v3;
  row.specInfo = specInfo;
  row.kappa4_pred = row.kappa3 * kappaRest;
  row.ratioA_pred = row.ratioA_2part / row.kappa4_pred;
  row.pred_err = row.ratioA_pred / row.ratioA - 1;
  row.kappa4_pred_sf = row.kappa3 * kappaRest_sf;
  row.pred_err_sf = (row.ratioA_2part / row.kappa4_pred_sf) / row.ratioA - 1;
  row.kappa4_pred_v3 = row.kappa3 * kappaRest_v3;
  row.pred_err_v3 = (row.ratioA_2part / row.kappa4_pred_v3) / row.ratioA - 1;
}

// ---------- まとめ ----------
const result = {
  meta: { X, H, J3, VCAP, PCAP, measP: MEAS_P, pcapP: PCAP_P, elapsed_ms: Date.now() - t0, script: 'ar_v4.js', date: '2026-12-13' },
  mean: { measured: mean, rho },
  singleP: Object.fromEntries(MEAS_P.map(p => [p, singleP[p].map(s => ({
    w: s.w, n: s.n, R: s.R, r: s.r,
    rFormula: s.w % 2 === 0 ? rFormula(p, s.w) : null,
    muC: s.muC, rUsed: rMeasP[p][s.w] !== undefined,
  }))])),
  pairs: HS.map(r => ({
    h: r.h, Ar: r.Ar, S: r.S, Arpred: r.Arpred, ratioA: r.ratioA,
    Phi: r.Phi, lam2act: r.lam2act, ratioA_2part: r.ratioA_2part,
    kappa4_meas: r.kappa4_meas, kappa3: r.kappa3, kappaRest: r.kappaRest,
    kappaRest_sf: r.kappaRest_sf, kappaRest_v3: r.kappaRest_v3,
    specInfo: r.specInfo, kappa4_pred: r.kappa4_pred, ratioA_pred: r.ratioA_pred,
    pred_err: r.pred_err, pred_err_sf: r.pred_err_sf, pred_err_v3: r.pred_err_v3,
    v3cls: r.v3cls,
  })),
};
fs.writeFileSync(OUT, JSON.stringify(result));
log(`written ${OUT}`);

console.log(`X=${X} mean=${mean.toPrecision(8)} rho=${rho.toPrecision(6)}`);
for (const p of MEAS_P) {
  console.log(`--- p=${p} profile: w  n/1e6   R(w)     r_meas   r_formula  muC  rUsed`);
  for (const s of result.singleP[p]) {
    if (s.n < 100) continue;
    console.log(`${s.w}  ${(s.n / 1e6).toFixed(3)}  ${s.R !== null ? s.R.toFixed(6) : '-'}  ${s.r !== null ? s.r.toFixed(4) : '-'}  ${s.rFormula !== null ? s.rFormula.toFixed(4) : '-'}  ${s.muC !== null ? s.muC.toFixed(4) : '-'}  ${s.rUsed ? 'Y' : '-'}`);
  }
}
console.log('h  ratioA  2part    k4meas   k3       kRest    k4pred   pred_err');
for (const r of result.pairs) {
  console.log(`${String(r.h).padStart(2)} ${r.ratioA.toFixed(4)}  ${r.ratioA_2part.toFixed(4)}  ${r.kappa4_meas.toFixed(4)}  ${r.kappa3.toFixed(4)}  ${r.kappaRest.toFixed(4)}  ${r.kappa4_pred.toFixed(4)}  ${(r.pred_err * 100).toFixed(2)}%`);
}