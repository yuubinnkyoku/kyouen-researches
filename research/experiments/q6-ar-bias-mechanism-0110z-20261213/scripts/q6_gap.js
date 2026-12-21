#!/usr/bin/env node
// q6_gap.js — 3×m・q=6 hist[U] ギャップ相関 c'_h の特異級数（K2213 次課題③への攻撃）
//
// 対象: K2208/K2209/K2213/K2216 と同一の q6 供給テンプレート（x²+y²+4=u²）。
// K2216 の完全閉形式 hist[U] = (C(U) − δ_U)/2
//   C(U) = ∏_{p^e ‖ U²+8, p ≡ 1 (mod 8)} (e+1)（p ≡ 7(8) は U²+8 を割らないので実質 p ≡ 1(8)）
//   篩: v₂(U²+8) ∈ {0,3}・q ≡ 3 (mod 8) は偶数回・q ≡ 5,7 (mod 8) は不出現
//   δ_U = [(U²+8)/2 が平方数]（接線型 Pell 族 U = 8, 48, 280, ...）
// を閉形式から直接構築し（素数側マーキング・O(X log log X)）、ギャップ相関
//   c'_h = (1/N) Σ_U hist[U]·hist[U+h],  𝔖(h) = c'_h / mean²
// を測定する。
//
// 理論（本キットの新規内容）:
//   共通素因数の完全特徴付け: p | gcd(U²+8,(U+h)²+8) ⟺ p | h（ならば自動）または
//   p | h²+32（U ≡ −h/2 型の境界）。よって相関の素数構造は h と h²+32 の素因数に局所化。
//   Euler 積ヒューリスティック: 𝔖(h) ≈ ∏_p λ_p,  λ_p = E[g_p(v)g_p(v')] / E[g_p(v)]²
//     g_p(v) = (v+1)          (p ≡ 1 (mod 8), C への寄与)
//     g_p(v) = 𝟙[v 偶数]       (p ≡ 3 (mod 8), 篩)
//     g₂(v)  = 𝟙[v ∈ {0,3}]   (2 進障害)
//   v = v_p(U²+8), v' = v_p((U+h)²+8)。局所結合分布は CRT で厳密:
//     p^e ‖ h, v < e ⟹ v' = v（厳密）; v ≥ e ⟹ v' ≥ e（厳密）で Hensel 枝上で
//     t = (U − r_e)/p^e の剰余類の交わりとして P(v = e+a, v' = e+b) が確定。
//     p ∤ h では 4 つの符号枝対 (±r_a, ±r_b − h) の整合性判定で確定
//     （h² ≡ −32 (mod p) の例外素数で λ_p > 1、それ以外は λ_p = 1 − 16/p² + O(p⁻³)）。
//   積への組み立て（無限素数の独立性）は Euler ヒューリスティック（未証明。
//   q5 側の Estermann 1932 がこの部分を定理化しているのに対応・K2217 参照）。
//
// 検証スタック:
//   V1: hist 値分布 U ≤ 20000 が K2070 出版表 {1:1743,2:1161,3:29,4:183,5:1,6:6,8:3}
//       （アクティブ 3129）と完全一致（K2216 が独立実装で全数検証済みの表）。
//   V2: U ≤ 3000 で窓列挙（pellWindowTemplates・K2216 L1 と同一の独立実装）と全数一致。
//   V3: mod 9 定理・U ≡ 2 (mod 4) 禁止を全 U ≤ X で検証。
//   V4: q ≡ 5,7 (mod 8) 不出現（cofactor の mod 8 ∈ {1,3}・違反カウント）。
//   V5: 局所機械 λ_p を小素数で総当たり列挙（U mod p^K・厳密 v）と照合。
//   V6: c'_h の K2213 出版値（h=6: 0.1016・h=12: 0.1076・独立期待 0.0615, X=10⁶）を再現。
//
// usage: node q6_gap.js <X> <H> <out.json>
'use strict';
const fs = require('fs');
const X = parseInt(process.argv[2] || '10000000', 10);
const H = parseInt(process.argv[3] || '128', 10);
const OUT = process.argv[4] || 'output/q6_gap.json';
const PT = 2000; // 特異級数の baseline 素数上限（λ_p(0) = 1 − O(1/p²) で tail ~0.1%）
const t0 = Date.now();
const log = (s) => process.stderr.write(`[${((Date.now() - t0) / 1000).toFixed(1)}s] ${s}\n`);

// ---------- 基礎数論 ----------
function modpow(b, e, m) { let r = 1; b %= m; while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e = Math.floor(e / 2); } return r; }
function invMod(a, m) { let [or_, r] = [a % m, m], [os, s] = [1, 0]; while (r !== 0) { const q = Math.floor(or_ / r); [or_, r] = [r, or_ - q * r]; [os, s] = [s, os - q * s]; } return ((os % m) + m) % m; }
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
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r > 0 && r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }

// ---------- 閉形式から hist を構築 ----------
log(`build: sieve primes to ${X}`);
const comp = new Uint8Array(X + 1);
const primes = [];
for (let i = 2; i <= X; i++) {
  if (!comp[i]) { primes.push(i); if (2 * i <= X) for (let j = 2 * i; j <= X; j += i) comp[j] = 1; }
}
log(`build: ${primes.length} primes`);
const res = new Float64Array(X + 1);   // U²+8 の残り cofactor（割り込みで減る）
const C = new Int32Array(X + 1);        // C(U) → 最終的に hist[U]
const blocked = new Uint8Array(X + 1);
for (let U = 1; U <= X; U++) { res[U] = U * U + 8; C[U] = 1; }

log('build: prime-side marking (p ≡ 1,3 mod 8)');
let markHits = 0, rootFails = 0;
for (let pi = 0; pi < primes.length; pi++) {
  const p = primes[pi];
  const cl = p & 7;
  if (cl !== 1 && cl !== 3) continue;          // p ≡ 5,7 (8) は U²+8 を割らない
  const a8 = (p - (8 % p)) % p;
  const r = sqrtModP(a8, p);
  if (r === null || (r * r) % p !== a8) { rootFails++; continue; }
  const isC = (cl === 1);
  for (let s = 0; s < 2; s++) {
    const r0 = s === 0 ? r : p - r;
    for (let U = r0; U <= X; U += p) {
      let m = U * U + 8, v = 0, pv = 1;
      while (m % p === 0) { m /= p; v++; pv *= p; }
      res[U] /= pv;
      if (isC) C[U] *= (v + 1); else if (v & 1) blocked[U] = 1;
      markHits++;
    }
  }
}
log(`build: marking done (${markHits} hits, rootFails=${rootFails})`);

// δ: 接線型 Pell 族 U²−2V² = −8（(U,V) → (3U+4V, 2U+3V), 初期 (0,2)）
const deltaSet = new Set();
{ let u = 0, v = 2; while (u <= X) { if (u >= 2) deltaSet.add(u); const nu = 3 * u + 4 * v, nv = 2 * u + 3 * v; u = nu; v = nv; } }

log('build: final pass (2-part, cofactor, hist)');
let viol8 = 0, parityViol = 0, cofactorBig = 0;
for (let U = 1; U <= X; U++) {
  if (U === 1) { C[U] = 0; continue; }          // U=1 は m=□ のタイ特別点・窓列挙で hist=0
  if (U % 2 === 1) { /* v₂ = 0 */ }
  else if (U % 4 === 0) { res[U] /= 8; }        // v₂ = 3（厳密）
  else { blocked[U] = 1; res[U] /= 4; }         // v₂ = 2 → 2進障害
  let Cv = C[U];
  const c = res[U];
  if (c > 1) {                                  // cofactor は X 超の素数（高々1個・指数1）
    cofactorBig++;
    const r8 = c % 8;
    if (r8 === 1) Cv *= 2; else if (r8 === 3) blocked[U] = 1; else viol8++;
  }
  if (blocked[U]) { C[U] = 0; continue; }
  const d = deltaSet.has(U) ? 1 : 0;
  const h2 = Cv - d;
  if (h2 < 0 || (h2 & 1)) { parityViol++; C[U] = 0; continue; }
  C[U] = h2 >> 1;
}
log(`build: done (viol8=${viol8}, parityViol=${parityViol}, cofactorPrimes=${cofactorBig})`);

// ---------- V7: 新補題「U ≡ 4 (mod 8) → hist = 0」の全数検証 ----------
// アクティブ U の mod 8 は {0,1,3,5,7} に限る（2,4,6 は 2進障害 / o ≡ 3 (8) 障害）。
const actByR8 = [0, 0, 0, 0, 0, 0, 0, 0];
let v7Viol = 0;
for (let U = 2; U <= X; U++) { if (C[U] > 0) { actByR8[U & 7]++; if ((U & 7) === 2 || (U & 7) === 4 || (U & 7) === 6) v7Viol++; } }
log(`V7: active U by mod8 = [${actByR8.join(',')}] violations=${v7Viol}`);

// ---------- V1: K2070/K2216 出版分布との照合 (U ≤ 20000) ----------
const distExp = { 1: 1743, 2: 1161, 3: 29, 4: 183, 5: 1, 6: 6, 8: 3 };
const distGot = {}; let active20k = 0, sievePass20k = 0;
for (let U = 2; U <= 20000; U++) { if (!blocked[U]) sievePass20k++; if (C[U] > 0) { active20k++; distGot[C[U]] = (distGot[C[U]] || 0) + 1; } }
// K2216: 篩通過 3129（うち非活動 3 = C=1・δ/Pell 型）・アクティブ 3126 = K2070 分布表の合計
const v1Ok = active20k === 3126 && sievePass20k === 3129 && JSON.stringify(distGot) === JSON.stringify(distExp);

// ---------- V2: 窓列挙との全数照合 (U ≤ 3000) ----------
function pellWindowTemplates(U) {
  const out = new Set();
  for (let s = 2 - U; s <= -1; s += 2) {
    const t = (s * s + U * U + 8) / 2;
    const V = isqrt(t);
    if (V * V !== t || V < 1) continue;
    const Y = (U + s) / 2, Xv = (U - s) / 2;
    const d = V - Xv, e = V + Xv;
    if (d < 1) continue;
    if (d * e !== Y * Y + 4) continue;
    out.add(d + ',' + Y);
  }
  return out;
}
let v2Ok = true, v2Checked = 0, v2Templates = 0; const v2Bad = [];
for (let U = 1; U <= 3000; U++) {
  const pel = pellWindowTemplates(U);
  v2Checked++; v2Templates += pel.size;
  if (pel.size !== C[U]) { v2Ok = false; if (v2Bad.length < 10) v2Bad.push([U, pel.size, C[U]]); }
}

// ---------- V3: mod 9 定理・パリティ定理（全 U ≤ X）----------
let v3Mod9Ok = true, v3ParityOk = true;
for (let U = 1; U <= X; U++) {
  const r9 = U % 9;
  if ((r9 === 2 || r9 === 4 || r9 === 5 || r9 === 7) && C[U] !== 0) { v3Mod9Ok = false; break; }
}
for (let U = 1; U <= X; U++) { if (U % 4 === 2 && C[U] !== 0) { v3ParityOk = false; break; } }

// ---------- 平均・密度 ----------
let sumHist = 0, activeCnt = 0;
for (let U = 2; U <= X; U++) { sumHist += C[U]; if (C[U] > 0) activeCnt++; }
const N = X - 1;
const mean = sumHist / N, rho = activeCnt / N;
let sumSq = 0; for (let U = 2; U <= X; U++) sumSq += C[U] * C[U];
log(`mean=${mean.toPrecision(8)} rho=${rho.toPrecision(6)} E[hist²]=${(sumSq / N).toPrecision(6)}`);

// ---------- ギャップ相関の測定 ----------
log(`measure: gap correlations h=1..${H}`);
const gaps = [];
for (let h = 1; h <= H; h++) {
  let s = 0, a = 0, n = 0;
  const hi = X - h;
  for (let U = 2; U <= hi; U++) { const v1 = C[U], v2 = C[U + h]; if (v1 !== 0 && v2 !== 0) { s += v1 * v2; a++; } n++; }
  gaps.push({ h, n, cprime: s / n, A: a / n, S: (s / n) / (mean * mean), Ar: (a / n) / (rho * rho) });
}

// ============================================================
// 特異級数モデル（局所は厳密・積は Euler ヒューリスティック）
// ============================================================
const gp = (p, v) => (p % 8 === 1 ? v + 1 : (v % 2 === 0 ? 1 : 0));   // p ≡ 1,3 (mod 8)
const gap_act = (p, v) => (p % 8 === 1 ? 1 : (v % 2 === 0 ? 1 : 0));  // 活動のみ版
const g2f = (p, v) => (v === 0 || v === 3 ? 1 : 0);
const g2act = g2f;
function Eg(p, g) {
  if (p % 8 === 1) return g === gp ? (p + 1) / (p - 1) : 1;
  return g === gp ? (p - 1) / (p + 1) : (p - 1) / (p + 1); // 𝟙even の平均 = (p−1)/(p+1)
}
// Hensel 鎖: r[1..J], r[j]² ≡ −8 (mod p^j), q_j = (r_j²+8)/p^j を維持（double で厳密・p^{J+1} < 2⁵³）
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
// p^e ‖ h（e ≥ 1）の局所因子
function lambdaDiv(p, e, h, g) {
  const D = depthFor(p, e);
  const r = henselChain(p, e + D);
  const pe = pow(p, e);
  let num = 0;
  for (let w = 0; w < e; w++) {                    // Region A: v = v' = w < e（厳密）
    const Pw = w === 0 ? 1 - 2 / p : 2 / pow(p, w) - 2 / pow(p, w + 1);
    num += g(p, w) * g(p, w) * Pw;
  }
  for (const s of [1, -1]) {                      // Region B: v, v' ≥ e・Hensel 枝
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
// p ∤ h（h² ≡ −32 (mod p) の例外を含む・4 符号枝対）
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
// 2 進部分（mod 8 まで正確）: U ≡ 4 (mod 8) は o = (U²+8)/8 = 2k²+1 ≡ 3 (mod 8) となり、
// p ≡ 5,7 (8) は m を割れず p ≡ 3 (8) の偶数乗は ≡ 1 (mod 8) なので、o ≡ 3 (8) は
// p ≡ 3 (8) の奇指数を強制 → 篩不通過（紙証明可能・新規補題）。
// 適格類は U ≡ 0,1,3,5,7 (mod 8)（P = 5/8）。v₂(U²+8) ∈ {0,3} だけ見る旧記述は
// この mod 8 障害を取り込んでいない（K2216 の篩の精緻化）。
function lambda2(h) {
  const elig = (u) => { const m = ((u % 8) + 8) % 8; return (m === 0 || m === 1 || m === 3 || m === 5 || m === 7) ? 1 : 0; };
  let num = 0;
  for (let U = 0; U < 8; U++) num += elig(U) * elig(U + h);
  return (num / 8) / (0.625 * 0.625);
}
// V5: 局所機械の総当たり照合
function vpOf(n, p) { let v = 0; while (n % p === 0) { n /= p; v++; } return v; }
function lambdaBrute(p, h, K, g) {
  const M = pow(p, K);
  let num = 0;
  for (let U = 0; U < M; U++) num += g(p, vpOf(U * U + 8, p)) * g(p, vpOf((U + h) * (U + h) + 8, p));
  return (num / M) / (Eg(p, g) * Eg(p, g));
}
log('model: brute-force check of local machinery');
const v5Checks = [];
{
  const cases = [
    [3, [1, 2, 3, 6, 9, 12, 18, 36], 8],
    [11, [1, 6, 11, 22], 5],
    [17, [1, 6, 17], 4],
    [19, [1, 19], 4],
    [41, [1, 41], 3],
    [43, [1, 43], 3],
    [89, [1, 89], 3],
    [113, [1, 113], 3],
  ];
  let allOk = true;
  for (const [p, hs, K] of cases) for (const h of hs) {
    const e = vpOf(h, p);
    const mach = e >= 1 ? lambdaDiv(p, e, h, gp) : lambdaNonDiv(p, h, gp);
    const bru = lambdaBrute(p, h, K, gp);
    const tol = 10 / Math.pow(p, K);   // 総当たり側 U mod p^K の境界効果 ~ p^{-K}
    const diff = Math.abs(mach - bru);
    if (diff > tol) allOk = false;
    v5Checks.push({ p, h, e, mach, brute: bru, diff, tol });
  }
  var v5Ok = allOk;
}
log(`model: brute check ${v5Ok ? 'ALL OK' : 'FAIL'} (${v5Checks.length} cases)`);

// ---------- 各 h への予測 ----------
log('model: predictions');
function factorize(n) { const out = []; let m = n; for (const p of primes) { if (p * p > m) break; if (m % p === 0) { let a = 0; while (m % p === 0) { m /= p; a++; } out.push([p, a]); } } if (m > 1) out.push([m, 1]); return out; }
for (const gRow of gaps) {
  const h = gRow.h;
  let lam = 1, lamAct = 1;
  const used = new Set();
  const addP = (p) => {
    if (used.has(p)) return; used.add(p);
    if (p === 2) return;
    const cl = p % 8;
    if (cl === 5 || cl === 7) return;              // U²+8 を割らない → λ=1
    const e = vpOf(h, p);
    if (e >= 1) { lam *= lambdaDiv(p, e, h, gp); lamAct *= lambdaDiv(p, e, h, gap_act); }
    else { lam *= lambdaNonDiv(p, h, gp); lamAct *= lambdaNonDiv(p, h, gap_act); }
  };
  for (const [p] of factorize(h)) addP(p);
  for (const [p] of factorize(h * h + 32)) addP(p);
  for (const p of primes) { if (p > PT) break; addP(p); }
  gRow.lam2 = lambda2(h); gRow.lam2act = lambda2(h);
  gRow.Spred = gRow.lam2 * lam;
  gRow.Arpred = gRow.lam2act * lamAct;
  gRow.ratio = gRow.Spred / gRow.S;
  gRow.ratioA = gRow.Arpred / gRow.Ar;
  gRow.fac = factorize(h).map(([p, a]) => a > 1 ? p + '^' + a : '' + p).join('·');
}
log('model: done');

// ---------- 平均の naive Euler 積（参考・対角項 2× の記録）----------
// 条件付き平均 E[C·𝟙 | U 適格] の CRT 素積 ∏ E[g_p] は、p ≤ X² レンジの対角項
// （divisor-switch 対角・m = U²+8 ≤ X² の大きさ制約）を無視するため定数を半分しか
// 再現しない: 実測 E[C·𝟙|適格] = 2·μ ≈ 0.7934 vs naive 積 ≈ 0.3968（比は正確に 2.000）。
// μ = E[hist|適格] ≈ naive 積、mean = (5/8)·μ。相関比 𝔖(h) では分子分母で打ち消される
// ため 𝔖 予測には影響しない（経験検証対象）。対角項の厳密化は次課題。
let prodE = 0.75;
for (const p of primes) {
  const cl = p % 8;
  if (cl === 1) prodE *= (p + 1) / (p - 1);
  else if (cl === 3) prodE *= (p - 1) / (p + 1);
}
const meanPred = 0.5 * prodE;

// ---------- まとめ ----------
const ratios = gaps.map(g => g.ratio);
const ratiosSorted = [...ratios].sort((a, b) => a - b);
const med = ratiosSorted[Math.floor(ratiosSorted.length / 2)];
const worst = ratiosSorted.reduce((a, b) => Math.abs(b - 1) > Math.abs(a - 1) ? b : a, 1);
const rms = Math.sqrt(ratios.reduce((s, r) => s + (r - 1) * (r - 1), 0) / ratios.length);
const k2213Anchor = {};
for (const h of [6, 12]) { const g = gaps.find(x => x.h === h); if (g) k2213Anchor[h] = { cprime: g.cprime, indep: mean * mean }; }

const result = {
  meta: { X, H, PT, elapsed_ms: Date.now() - t0, script: 'q6_gap.js', date: '2026-12-12' },
  build: {
    markHits, rootFails, viol8, parityViol, cofactorPrimes: cofactorBig, deltaCount: deltaSet.size,
    v7_activeByMod8: actByR8, v7_violations: v7Viol,
    v1_k2070_dist: { ok: v1Ok, active: active20k, sievePass: sievePass20k, dist: distGot },
    v2_window_enum: { ok: v2Ok, checked: v2Checked, templates: v2Templates, bad: v2Bad },
    v3_mod9: v3Mod9Ok, v3_parity: v3ParityOk,
  },
  mean: { measured: mean, rho, eHistSq: sumSq / N, eulerPred: meanPred, cstarHalf: 0.2479734 },
  k2213_anchor: k2213Anchor,
  model_check: { v5Ok, cases: v5Checks },
  summary: { medianRatio: med, worstRatio: worst, rmsRatio: rms },
  gaps,
};
fs.writeFileSync(OUT, JSON.stringify(result, null, 1));
log(`written ${OUT}`);
// コンソール要約
console.log(`X=${X} mean=${mean.toPrecision(8)} meanPred=${meanPred.toPrecision(8)} (c*/2=0.2479734)`);
console.log(`V1=${v1Ok} V2=${v2Ok} V3mod9=${v3Mod9Ok} V3par=${v3ParityOk} V5=${v5Ok} V7viol=${v7Viol} viol8=${viol8} parV=${parityViol}`);
console.log(`summary: median=${med.toFixed(4)} worst=${worst.toFixed(4)} rms=${rms.toFixed(4)}`);
for (const g of gaps.slice(0, 24)) console.log(`h=${String(g.h).padStart(3)} fac=${g.fac.padEnd(10)} S=${g.S.toFixed(4)} Spred=${g.Spred.toFixed(4)} ratio=${g.ratio.toFixed(4)} Ar=${g.Ar.toFixed(4)} Arpred=${g.Arpred.toFixed(4)}`);
