#!/usr/bin/env node
// ar_parity.js — Ar 偏差の2因子分解の厳密検証
//
// 仮説（ar_diag.js の観測から導出）:
//   Arpred/Ar = (λ2act/Φ(h)) · (1 + Π(h))
//
//   Φ(h) = Σ_{elig クラス対} P(cp)·ρ_a·ρ_b / ρ²
//     （実測クラス密度の集約因子。ナイーブλ2act は ρ_a 一様を仮定するが、
//      U ≡ 0 (mod 8) クラスはサイズ効果で +3.5% 密度超過 → h mod 8 依存の偏差）
//   Π(h) = ∏_{p ≡ 3 (8)} φ_p(1,1)(h)
//     φ_p(1,1)(h) = E_U[(−1)^{[v_p(U²+8)] + [v_p((U+h)²+8)]}]（パリティビット対相関）
//     （活動の all-even は par（#odd 偶数）の部分事象で、par は適格類では定理。
//      ペア条件付けの補正は 1/P_ind(par∧par') = 4/(1+Π) で、単一の 2× と
//      比べると比 4/κ = 1+Π が残る）
//
//   generic p（p ∤ h(h²+32)）: φ_p = 1 − 4q_p = (p−7)/(p+1)
//     （v ≥ 1 と v' ≥ 1 が同時起こしなし ⟹ P(both odd)=0 ⟹ φ = 1−4q）
//   special p（p | h または p | h²+32）: 総当たりで厳密計算
//
// usage: node ar_parity.js <X> <H> <out.json>
'use strict';
const fs = require('fs');
const X = parseInt(process.argv[2] || '10000000', 10);
const H = parseInt(process.argv[3] || '32', 10);
const OUT = process.argv[4] || 'output/ar_parity.json';
const t0 = Date.now();
const log = (s) => process.stderr.write(`[${((Date.now() - t0) / 1000).toFixed(1)}s] ${s}\n`);

// ---------- 基礎数論 ----------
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

// ---------- hist 構築（q6_gap.js と同一） ----------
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

// ---------- 単一 U クラス密度・クラス別 C 平均 ----------
const eligR8 = [0, 1, 3, 5, 7];
const rhoR8 = {}, cntR8 = {}, csumR8 = {};
for (const a of eligR8) { rhoR8[a] = 0; cntR8[a] = 0; csumR8[a] = 0; }
let sumHist = 0, activeCnt = 0;
for (let U = 2; U <= X; U++) {
  const a8 = U & 7;
  cntR8[a8]++;
  sumHist += C[U];
  if (C[U] > 0) { activeCnt++; rhoR8[a8]++; csumR8[a8] += C[U]; }
}
const N = X - 1;
const mean = sumHist / N, rho = activeCnt / N;
const rhoA = {}, muCact = {};
for (const a of eligR8) { rhoA[a] = rhoR8[a] / cntR8[a]; muCact[a] = rhoR8[a] ? csumR8[a] / rhoR8[a] : null; }
// クラス別の活動条件付き C 平均（S 不偏の補償機構の検証用）

// ---------- ペア測定 + Φ(h) 直接測定 ----------
log(`measure: pairs h=1..${H}`);
const HS = [];
for (let h = 1; h <= H; h++) {
  const hi = X - h;
  let aTot = 0, nTot = 0, sTot = 0;
  let phiNum = 0, phiDen = 0; // Φ = Σ P(cp)ρaρb / ρ²（測定: Σ n_cp·ρaρb / (n_tot·ρ²)）
  const cls = {};
  for (const a of eligR8) for (const b of eligR8) cls[a + ',' + b] = { n: 0, act: 0, s: 0 };
  for (let U = 2; U <= hi; U++) {
    const v1 = C[U], v2 = C[U + h];
    const a8 = U & 7, b8 = (U + h) & 7;
    nTot++;
    const actPair = (v1 !== 0 && v2 !== 0) ? 1 : 0;
    if (actPair) { aTot++; sTot += v1 * v2; }
    const key = a8 + ',' + b8;
    if (cls[key]) { cls[key].n++; if (actPair) { cls[key].act++; cls[key].s += v1 * v2; } }
  }
  // Φ(h) の直接測定: elig クラス対に限定した P(cp)ρaρb/ρ²
  let phiSum = 0, nCls = 0;
  for (const a of eligR8) for (const b of eligR8) {
    const e = cls[a + ',' + b];
    phiSum += (e.n / nTot) * rhoA[a] * rhoA[b];
    nCls += e.n;
  }
  const Phi = phiSum / (rho * rho);
  HS.push({
    h, n: nTot, A: aTot / nTot, Ar: (aTot / nTot) / (rho * rho),
    cprime: sTot / nTot, S: (sTot / nTot) / (mean * mean),
    Phi,
    cls: Object.fromEntries(Object.entries(cls).filter(([k, v]) => v.n > 0).map(([k, v]) => [k, {
      n: v.n, act: v.act, rel: (v.act / v.n) / (rhoA[k.split(',')[0]] * rhoA[k.split(',')[1]]),
      srel: (v.s / v.n) / (mean * mean),
    }])),
  });
}

// ---------- ナイーブモデル（q6_gap.js 機械・act 版と gp 版） ----------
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
  for (const s of [1, -1]) {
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

// ---------- φ_p(1,1) 機械 ----------
// φ_p(1,1)(h) = E_U[(−1)^{[v_p(U²+8)]+[v_p((U+h)²+8)]}]（U は mod p^K 一様）
// 総当たり: v は U²+8 を直接割って計算（U < p^K ≤ 5×10⁷ → U² < 2.5×10¹⁵ < 2⁵³ 厳密）
function phiBrute(p, h, K) {
  const M = pow(p, K);
  let s = 0;
  for (let U = 0; U < M; U++) {
    let a = U * U + 8, va = 0;
    while (a % p === 0) { a /= p; va++; }
    let b = (U + h) * (U + h) + 8, vb = 0;
    while (b % p === 0) { b /= p; vb++; }
    s += ((va + vb) & 1) ? -1 : 1;
  }
  return s / M;
}
// generic 公式の解析導出: p ∤ h(h²+32) では P(v≥1 ∧ v'≥1) = 0（4剰余類が互いに素）
//   φ_p = 1 − 4q_p = (p−7)/(p+1),  q_p = 2/(p+1)
const phiGeneric = (p) => (p - 7) / (p + 1);

// generic 公式の検証（複数 p・h で総当たりと照合）
log('model: verify generic phi formula');
const phiVerify = [];
{
  const cases = [[11, 1], [11, 5], [19, 1], [19, 7], [43, 1], [43, 5], [59, 1], [67, 1], [83, 1], [107, 1], [131, 1]];
  // 注意: h は p ∤ h(h²+32) を満たすよう選ぶ
  for (const [p, h] of cases) {
    if (h % p === 0 || (h * h + 32) % p === 0) { phiVerify.push({ p, h, skipped: true }); continue; }
    const K = p <= 11 ? 6 : p <= 19 ? 5 : p <= 67 ? 4 : 3;
    const bru = phiBrute(p, h, K);
    const gen = phiGeneric(p);
    phiVerify.push({ p, h, K, brute: bru, generic: gen, diff: bru - gen });
  }
}

// ---------- G(Y): generic 積の数値計算 ----------
log('model: generic product G');
// G(Y) = ∏_{p ≤ Y, p ≡ 3 (8), p ∤ h(h²+32)} (p−7)/(p+1)
// 数値: p ≤ 10⁷ は篩から直接積算。tail は Σ_{p≡3(8)} 8/p ≈ 2(loglog Y₂ − loglog Y₁) で解析延長。
// h ≤ 64 では specials はすべて ≤ 4128 < 10⁷ なので、generic 積は h 非依存。
const GNUM = 1e7;
let Gnum = 1;
{
  for (const p of primes) {
    if (p > GNUM) break;
    if (p % 8 !== 3) continue;
    Gnum *= (p - 7) / (p + 1);
  }
}
const loglog = (y) => Math.log(Math.log(y));
// tail factor from GNUM to X²: exp(−2(loglog(X²) − loglog(GNUM))) — Σ_{p≡3(8), p∈(a,b)} 8/p ≈ 2(loglog b − loglog a)
const tailFactor = Math.exp(-2 * (loglog(X * X) - loglog(GNUM)));
const Gfull = Gnum * tailFactor;
log(`Gnum(1e7)=${Gnum.toPrecision(6)} tail=${tailFactor.toPrecision(4)} G(X²)=${Gfull.toPrecision(4)}`);

// ---------- 各 h の Π(h) と予測 ----------
log('model: Pi(h) and predictions');
const SPECIALS_BRUTE = new Map(); // cache: p,h -> phi
for (const row of HS) {
  const h = row.h;
  // naive λ 積（act 版）
  let lamAct = 1;
  const used = new Set();
  const addP = (p) => {
    if (used.has(p) || p === 2) return; used.add(p);
    const cl = p % 8;
    if (cl === 5 || cl === 7) return;
    const e = vpOf(h, p);
    lamAct *= e >= 1 ? lambdaDiv(p, e, h, gap_act) : lambdaNonDiv(p, h, gap_act);
  };
  for (const [p] of factorize(h)) addP(p);
  for (const [p] of factorize(h * h + 32)) addP(p);
  for (const p of primes) { if (p > 2000) break; addP(p); }
  row.lam2act = lambda2(h);
  row.Arpred = row.lam2act * lamAct;
  row.ratioA = row.Arpred / row.Ar;
  row.ratioA_2part = row.lam2act / row.Phi; // 2進側のみの補正

  // Π(h) = φ₃ · ∏_{specials>3} φ_p · G(X²) / (generic 積から specials を除いた分の戻し)
  // 正確には: Π(h) = ∏_{p ≤ X², p≡3(8)} φ_p(h) = [∏_{specials} φ_p^{brute}] · [∏_{generic ≤ 1e7} (p−7)/(p+1)] · tail
  //   ただし specials は Gnum に既に generic 因子として含まれているので、それを割って brute 値を掛ける。
  let Pi = Gfull;
  const specialList = [];
  for (const [pf] of factorize(h)) if (pf % 8 === 3 && pf > 3) specialList.push(pf);
  for (const [pf] of factorize(h * h + 32)) if (pf % 8 === 3 && pf > 3 && !specialList.includes(pf)) specialList.push(pf);
  for (const p of specialList) {
    // generic 因子を除去して brute を掛ける
    Pi /= (p - 7) / (p + 1);
    const key = p + ':' + h;
    if (!SPECIALS_BRUTE.has(key)) {
      const K = p <= 11 ? 6 : p <= 19 ? 5 : p <= 67 ? 4 : p <= 500 ? 3 : 2;
      SPECIALS_BRUTE.set(key, phiBrute(p, h, K));
    }
    Pi *= SPECIALS_BRUTE.get(key);
    specialList.push(0); specialList.pop();
  }
  // p = 3（常に special: 3|h または 3|h²+32）
  {
    Pi /= (3 - 7) / (3 + 1); // generic 因子 (−1) を除去
    const key = '3:' + h;
    if (!SPECIALS_BRUTE.has(key)) {
      SPECIALS_BRUTE.set(key, phiBrute(3, h, 9));
    }
    const phi3 = SPECIALS_BRUTE.get(key);
    Pi *= phi3;
    row.phi3 = phi3;
  }
  row.Pi = Pi;
  row.specials = specialList;
  row.ratioA_pred = row.ratioA_2part * (1 + Pi);
}

// ---------- まとめ ----------
const result = {
  meta: { X, H, GNUM, elapsed_ms: Date.now() - t0, script: 'ar_parity.js', date: '2026-12-13' },
  mean: { measured: mean, rho },
  single: {
    rhoA, muCact,
    rho0_over_rhoOdd: rhoA[0] / ((rhoA[1] + rhoA[3] + rhoA[5] + rhoA[7]) / 4),
    sizeEffectPred: Math.sqrt(Math.log(X * X) / Math.log(X * X / 8)),
  },
  G: { Gnum, tailFactor, Gfull },
  phiVerify,
  pairs: HS.map(r => ({
    h: r.h, Ar: r.Ar, Arpred: r.Arpred, ratioA: r.ratioA,
    Phi: r.Phi, lam2act: r.lam2act, ratioA_2part: r.ratioA_2part,
    Pi: r.Pi, phi3: r.phi3, specials: r.specials,
    ratioA_pred: r.ratioA_pred,
    pred_err: r.ratioA_pred / r.ratioA - 1,
    cls: r.cls,
  })),
};
fs.writeFileSync(OUT, JSON.stringify(result));
log(`written ${OUT}`);
console.log(`X=${X} mean=${mean.toPrecision(8)} rho=${rho.toPrecision(6)}`);
console.log(`rho0/rhoOdd=${result.single.rho0_over_rhoOdd.toFixed(4)} (size-effect pred ${result.single.sizeEffectPred.toFixed(4)})`);
console.log(`G(1e7)=${Gnum.toPrecision(5)} tail=${tailFactor.toPrecision(4)} G(X²)=${Gfull.toPrecision(5)}`);
console.log('phiVerify: ' + phiVerify.map(v => v.skipped ? `${v.p}:skip` : `${v.p}(K${v.K}):${v.brute.toFixed(5)} vs gen ${v.generic.toFixed(5)} (d=${v.diff.toExponential(1)})`).join('  '));
console.log('h  ratioA   2part    Pi       pred    err');
for (const r of result.pairs) {
  console.log(`${String(r.h).padStart(2)} ${r.ratioA.toFixed(4)}  ${r.ratioA_2part.toFixed(4)}  ${r.Pi >= 0 ? '+' : ''}${r.Pi.toFixed(4)}  ${r.ratioA_pred.toFixed(4)}  ${(r.pred_err * 100).toFixed(2)}%`);
}
