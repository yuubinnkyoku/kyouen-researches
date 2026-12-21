#!/usr/bin/env node
// q6_pell.js — 固定Uテンプレート解集合の Pell 軌道構造・不活性素数篩・類数公式の機械検証
//
// 対象: 3×m・q=6 供給テンプレート（K2208/K2209/K2213 と同一対象・方程式 x²+y²+4=u²）。
// q4 レーン（K2070/K2073）の s(k) = 本レーンの hist[k]（同一方程式・同一窓 y≥1, x>y）。
//
// 新理論（本キットで機械検証する有限部分と紙証明部分の区別は README 参照）:
//
//  [R1] reformulation（恒等式・紙証明可）:
//       hist[U] = #{(s,V) ∈ Z²: s² − 2V² = −(U²+8), 2−U ≤ s ≤ −1}
//       （s = Y−X = −W・V = (d+e)/2・s ≡ U (mod 2) は自動）
//  [R2] 不活性素数篩（定理・Z[√2] は UFD）: q ≡ 3 (mod 8) が U²+8 を奇数回割る ⟹ hist[U]=0。
//       また q ≡ 5 (mod 8) は U²+8 を一切割らない（(−8/q) = −1）。
//       帰結（mod 9 定理）: U ≡ ±2, ±4 (mod 9) ⟹ v₃(U²+8)=1 ⟹ hist[U]=0。
//  [R3] Pell 軌道分解: 固定U解集合（V>0 枝）は ε=3+2√2 の軌道の非交和。
//       軌道数 C(U) = ∏_{p | U²+8, p 奇, p ≡ ±1 (mod 8)} (e_p+1)（類数公式・Z[√2] UFD）。
//       hist[U] = Σ_軌道 (窓ヒット数)。
//  [R4] パリティ定理: U ≡ 2 (mod 4) ⟹ hist[U]=0（d の類構造からの全ケース証明）。
//
// usage: node q6_pell.js <out.json>
'use strict';
const fs = require('fs');
const OUT = process.argv[2] || 'output/q6_pell.json';

// ---------- 数論機械（K2209出版版と同一・q6_smooth_roundoff.js から不改変） ----------
function spfSieve(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 0; i <= n; i++) spf[i] = i;
  for (let i = 2; i * i <= n; i++) {
    if (spf[i] === i) {
      for (let j = i * i; j <= n; j += i) if (spf[j] === j) spf[j] = i;
    }
  }
  return spf;
}
function factorWithSpf(n, spf) {
  const out = [];
  while (n > 1) {
    const p = spf[n];
    let a = 0;
    while (n % p === 0) { n /= p; a++; }
    out.push([p, a]);
  }
  return out;
}
function modpow(b, e, m) {
  let r = 1; b %= m;
  while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e = Math.floor(e / 2); }
  return r;
}
function invMod(a, m) {
  let [old_r, r] = [a % m, m];
  let [old_s, s] = [1, 0];
  while (r !== 0) {
    const q = Math.floor(old_r / r);
    [old_r, r] = [r, old_r - q * r];
    [old_s, s] = [s, old_s - q * s];
  }
  return ((old_s % m) + m) % m;
}
function sqrtModP(a, p) {
  a %= p;
  if (a === 0) return 0;
  if (modpow(a, (p - 1) / 2, p) !== 1) return null;
  if (p % 4 === 3) return modpow(a, (p + 1) / 4, p);
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (modpow(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = modpow(z, q, p);
  let t = modpow(a, q, p), r = modpow(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = t2 * t2 % p; i++; }
    const b = modpow(c, 1 << (m - i - 1), p);
    m = i; c = b * b % p;
    t = t * b % p * b % p;
    r = r * b % p;
  }
  return r;
}
function rootsPP(p, a, s1) {
  const r0 = 2 * s1 % p;
  let roots = [r0, p - r0];
  let pk = p;
  for (let k = 1; k < a; k++) {
    const pk1 = pk * p;
    const nw = [];
    for (const x of roots) {
      const f = Math.floor((x * x + 4) / pk);
      const t = ((-f * invMod(2 * x % p, p)) % p + p) % p;
      nw.push(((x + t * pk) % pk1 + pk1) % pk1);
    }
    roots = nw;
    pk = pk1;
  }
  return roots;
}
function validClasses(d, spf, cache) {
  if (d % 2 === 1) {
    const fac = factorWithSpf(d, spf);
    const parts = [];
    for (const [p, a] of fac) {
      if (p % 4 === 3) return [];
      let s1 = cache[p];
      if (s1 === undefined) { s1 = sqrtModP(p - 1, p); cache[p] = s1; }
      parts.push([Math.pow(p, a), rootsPP(p, a, s1)]);
    }
    let res = [0], mod = 1;
    for (const [pkm, roots] of parts) {
      const inv = invMod(mod, pkm);
      const nr = [];
      for (const r of res) for (const x of roots) nr.push(r + mod * ((((x - r) * inv) % pkm + pkm) % pkm));
      res = nr; mod *= pkm;
    }
    return res.map(x => (x % 2 === 1 ? x : x + d));
  }
  const m2 = 2 * d;
  const fac = factorWithSpf(m2, spf);
  const parts = [];
  for (const [p, a] of fac) {
    if (p === 2) {
      if (a >= 4) return [];
      parts.push([Math.pow(2, a), a === 1 ? [0] : (a === 2 ? [0, 2] : [2, 6])]);
    } else {
      if (p % 4 === 3) return [];
      let s1 = cache[p];
      if (s1 === undefined) { s1 = sqrtModP(p - 1, p); cache[p] = s1; }
      parts.push([Math.pow(p, a), rootsPP(p, a, s1)]);
    }
  }
  let res = [0], mod = 1;
  for (const [pkm, roots] of parts) {
    const inv = invMod(mod, pkm);
    const nr = [];
    for (const r of res) for (const x of roots) nr.push(r + mod * ((((x - r) * inv) % pkm + pkm) % pkm));
    res = nr; mod *= pkm;
  }
  return res.map(r => r % m2);
}
function Ld(d) { return d >= 2 ? d + Math.sqrt(2 * d * d + 2 * d - 4) : 1.0; }

// ---------- 設定 ----------
const X = 1000000;          // hist 計算上限
const UCHECK = 3000;        // R1 集合一致検証の上限
const UFACT = 20000;        // R2 篩検証の上限
const UCLASS = 3000;        // R3 類数公式検証の上限（アクティブU）
const SPFSZ = 20010;        // U²+8 (≤ 4e8+8) の試除上限 √

// ---------- パス 1: ρ(2d) と根の保存（キットと同一） ----------
const t0 = Date.now();
const RMAX = 2200000;
const spf = spfSieve(2 * RMAX + 8);
const sqrtCache = new Map();
const rho = new Int32Array(RMAX + 2);
const rootOff = new Int32Array(RMAX + 2);
let rootTotal = 0;
{
  const store = [];
  for (let d = 1; d <= RMAX; d++) {
    const cls = validClasses(d, spf, sqrtCache);
    rho[d] = cls.length;
    rootOff[d] = store.length;
    for (const c of cls) store.push(c);
  }
  rootTotal = store.length;
  globalThis.ROOTS = Int32Array.from(store);
}
const ROOTS = globalThis.ROOTS;

// ---------- パス 2: U-ヒストグラム（キット主計算と同一） ----------
const t1 = Date.now();
const hist = new Float64Array(X + 2);
{
  const dHi = Math.floor(X / 2) + 1;
  for (let d = 1; d <= dHi; d++) {
    const disc = 2 * d * (X + d) - 4;
    if (disc < 0) continue;
    const lo = Math.ceil(Ld(d));
    const hi = Math.floor(Math.sqrt(disc) - d);
    if (hi < lo) continue;
    if (d <= RMAX) {
      for (let i = rootOff[d]; i < rootOff[d] + rho[d]; i++) {
        const r = ROOTS[i];
        let first = r + 2 * d * Math.ceil((lo - r) / (2 * d));
        for (let Y = first; Y <= hi; Y += 2 * d) {
          const e = (Y * Y + 4) / d;
          const U = (e - d) / 2 + Y;
          hist[U]++;
        }
      }
    } else {
      const cls = validClasses(d, spf, sqrtCache);
      for (const r of cls) {
        let first = r + 2 * d * Math.ceil((lo - r) / (2 * d));
        for (let Y = first; Y <= hi; Y += 2 * d) {
          const e = (Y * Y + 4) / d;
          const U = (e - d) / 2 + Y;
          hist[U]++;
        }
      }
    }
  }
}
const t2 = Date.now();

// ---------- 整数平方根（float64 丸め補正つき） ----------
function isqrt(n) {
  if (n < 0) return -1;
  let r = Math.floor(Math.sqrt(n));
  while (r > 0 && r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}

// ---------- R1: reformulation の集合一致検証（U ≤ UCHECK） ----------
// エンジン側: d ループで (U, d, Y) を収集
const tmplByU = new Map(); // U -> Set("d,Y")
{
  const dHi = Math.floor(UCHECK / 2) + 1;
  for (let d = 1; d <= dHi; d++) {
    const disc = 2 * d * (UCHECK + d) - 4;
    if (disc < 0) continue;
    const lo = Math.ceil(Ld(d));
    const hi = Math.floor(Math.sqrt(disc) - d);
    if (hi < lo) continue;
    if (d <= RMAX) {
      for (let i = rootOff[d]; i < rootOff[d] + rho[d]; i++) {
        const r = ROOTS[i];
        let first = r + 2 * d * Math.ceil((lo - r) / (2 * d));
        for (let Y = first; Y <= hi; Y += 2 * d) {
          const e = (Y * Y + 4) / d;
          const U = (e - d) / 2 + Y;
          if (U <= UCHECK) {
            if (!tmplByU.has(U)) tmplByU.set(U, new Set());
            tmplByU.get(U).add(d + ',' + Y);
          }
        }
      }
    }
  }
}
// Pell 側: s ∈ [2−U, −1] の窓列挙 → (d,Y) に写像
function pellWindowTemplates(U) {
  const out = new Set();
  for (let s = 2 - U; s <= -1; s += 2) {
    const t = (s * s + U * U + 8) / 2;   // s ≡ U (mod 2) なので整数
    const V = isqrt(t);
    if (V * V !== t || V < 1) continue;
    const Y = (U + s) / 2, Xv = (U - s) / 2;
    const d = V - Xv, e = V + Xv;
    if (d < 1) continue;
    if (d * e !== Y * Y + 4) continue;   // 恒等式の直接検証
    out.add(d + ',' + Y);
  }
  return out;
}
let r1SetOk = true, r1CountOk = true, r1Checked = 0, r1Templates = 0;
const r1Mismatches = [];
{
  for (let U = 1; U <= UCHECK; U++) {
    const eng = tmplByU.get(U) || new Set();
    const pel = pellWindowTemplates(U);
    r1Checked++;
    r1Templates += eng.size;
    if (eng.size !== pel.size) r1CountOk = false;
    let eq = eng.size === pel.size;
    if (eq) for (const k of eng) if (!pel.has(k)) { eq = false; break; }
    if (!eq) {
      r1SetOk = false;
      if (r1Mismatches.length < 10) r1Mismatches.push(U);
    }
  }
}

// ---------- R2: 不活性素数篩の検証（U ≤ UFACT） ----------
// spf 篩（試除用・SPFSZ まで）
const spfS = spfSieve(SPFSZ);
const primesS = [];
for (let i = 2; i <= SPFSZ; i++) if (spfS[i] === i) primesS.push(i);
function factorBig(n) { // n ≤ 4e8+8: primesS で試除後の残りは 1 または素数
  const out = [];
  for (const p of primesS) {
    if (p * p > n) break;
    if (n % p === 0) { let a = 0; while (n % p === 0) { n /= p; a++; } out.push([p, a]); }
  }
  if (n > 1) out.push([n, 1]); // 残りは素数（SPFSZ² > 4e8+8）
  return out;
}
let r2NoQ5 = true;          // q ≡ 5 (mod 8) は U²+8 を割らない
let r2ActiveSieveOk = true; // アクティブ ⟹ q≡3(8) は偶数回
let r2Active = 0, r2Inactive = 0, r2InactiveExplained = 0, r2InactiveWindowMiss = 0;
const r2Violations = [];
{
  for (let U = 1; U <= UFACT; U++) {
    const m = U * U + 8;
    const fac = factorBig(m);
    let q5 = false, q3odd = false;
    for (const [p, a] of fac) {
      if (p % 8 === 5) q5 = true;
      if (p % 8 === 3 && a % 2 === 1) q3odd = true;
    }
    if (q5) { r2NoQ5 = false; if (r2Violations.length < 10) r2Violations.push(['q5', U]); }
    const act = hist[U] > 0;
    if (act) {
      r2Active++;
      if (q3odd) { r2ActiveSieveOk = false; if (r2Violations.length < 10) r2Violations.push(['act-oddq3', U]); }
    } else {
      r2Inactive++;
      if (q3odd) r2InactiveExplained++;
      else r2InactiveWindowMiss++;
    }
  }
}
// mod 9 定理（全 U ≤ X で直接検証）: U ≡ ±2, ±4 (mod 9) ⟹ hist=0
let r2Mod9Ok = true;
{
  for (let U = 1; U <= X; U++) {
    const r = U % 9;
    if ((r === 2 || r === 4 || r === 5 || r === 7) && hist[U] !== 0) { r2Mod9Ok = false; break; }
  }
}
// パリティ定理（全 U ≤ X）: U ≡ 2 (mod 4) ⟹ hist=0
let r4ParityOk = true;
{
  for (let U = 1; U <= X; U++) {
    if (U % 4 === 2 && hist[U] !== 0) { r4ParityOk = false; break; }
  }
}
// v₂(U²+8) ∈ {0,3} for U ≢ 2 (mod 4)（U ≤ UFACT で検証）
let r4V2Ok = true;
{
  for (let U = 1; U <= UFACT; U++) {
    if (U % 4 === 2) continue;
    let m = U * U + 8, a = 0;
    while (m % 2 === 0) { m /= 2; a++; }
    if (a !== 0 && a !== 3) { r4V2Ok = false; break; }
  }
}

// ---------- R3': 閉形式定理 hist[U] = (C(U) − δ_U)/2 の全数検証（U ≤ UFACT） ----------
// C(U) = ∏(e_p+1)（p 奇・p ≡ ±1 mod 8・p^e || U²+8）・篩不通過なら 0
// δ_U = [(U²+8)/2 が平方数]（s=0 クラス・U ≡ 0 mod 4 のみ）
// 証明の骨子（README）: 各 ε 軌道の非代表点は |s| ≥ √m > U−2（窓外）・
// 代表点は |s_rep| ≤ √m < U+1 と s ≡ U (mod 2) から |s_rep| ≤ U・
// |s_rep| = U は V² = U²+4 の不能性から排除 → |s_rep| ≤ U−2（窓内）。
// 共役対のうち負代表のクラスだけがヒット → hist = (C−δ)/2。
let r3TheoremOk = true, r3TheoremChecked = 0, r3IntegralOk = true;
let r3InactiveSievePass = 0, r3InactiveM8square = 0;
const r3TheoremViolations = [];
{
  for (let U = 2; U <= UFACT; U++) {
    const m = U * U + 8;
    const fac = factorBig(m);
    let v2 = 0;
    for (const [p, a] of fac) if (p === 2) v2 = a;
    let sievePass = (v2 === 0 || v2 === 3);
    if (sievePass) for (const [p, a] of fac) if (p % 8 === 3 && a % 2 === 1) { sievePass = false; break; }
    let C = 0;
    if (sievePass) { C = 1; for (const [p, a] of fac) if (p !== 2 && (p % 8 === 1 || p % 8 === 7)) C *= (a + 1); }
    let delta = 0;
    if (m % 2 === 0) { const h = m / 2, r = isqrt(h); if (r * r === h) delta = 1; }
    const act = hist[U] > 0;
    if (sievePass && !act) { r3InactiveSievePass++; if (C === 1 && delta === 1) r3InactiveM8square++; }
    if (!sievePass) { if (act) { r3TheoremOk = false; if (r3TheoremViolations.length < 10) r3TheoremViolations.push(['active-but-sieve-fail', U]); } continue; }
    if ((C - delta) % 2 !== 0) { r3IntegralOk = false; if (r3TheoremViolations.length < 10) r3TheoremViolations.push(['nonintegral', U, C, delta]); }
    const pred = (C - delta) / 2;
    r3TheoremChecked++;
    if (pred !== hist[U]) { r3TheoremOk = false; if (r3TheoremViolations.length < 20) r3TheoremViolations.push(['pred', U, pred, hist[U]]); }
  }
}

// ---------- R3: Pell 軌道分解と類数公式（アクティブ U ≤ UCLASS・構造検証） ----------
// ε 作用: (s,V) → (3s+4V, 2s+3V)・ε⁻¹: (s,V) → (3s−4V, −2s+3V)
function epsInv(s, V) { return [3 * s - 4 * V, -2 * s + 3 * V]; }
function eps(s, V) { return [3 * s + 4 * V, 2 * s + 3 * V]; }
function orbitRep(s, V) {
  // |s| 最小点まで還元（同点は s>0 を代表とする）
  let cur = [s, V];
  for (;;) {
    const nxt = epsInv(cur[0], cur[1]);
    if (Math.abs(nxt[0]) < Math.abs(cur[0]) || (Math.abs(nxt[0]) === Math.abs(cur[0]) && nxt[0] > cur[0])) { cur = nxt; continue; }
    break;
  }
  for (;;) {
    const nxt = eps(cur[0], cur[1]);
    if (Math.abs(nxt[0]) < Math.abs(cur[0]) || (Math.abs(nxt[0]) === Math.abs(cur[0]) && nxt[0] > cur[0])) { cur = nxt; continue; }
    break;
  }
  return cur[0] + ',' + cur[1];
}
let r3OrbitSumOk = true;     // hist[U] = Σ ヒット
let r3FormulaOk = true;      // C(U) = ∏(e_p+1)
let r3Classes = 0, r3ClassMismatch = 0, r3MaxRepS = 0, r3ZeroHit = 0;
const r3MismatchList = [];
const hitHist = new Map();   // (C, hits) の同時分布
{
  for (let U = 1; U <= UCLASS; U++) {
    if (hist[U] <= 0) continue;
    const m = U * U + 8;
    // 解列挙: |s| ≤ 2U（s ≡ U mod 2）・V > 0
    const sols = [];
    for (let s = -2 * U + (U & 1); s <= 2 * U; s += 2) {
      const t = (s * s + m) / 2;
      const V = isqrt(t);
      if (V * V === t && V >= 1) sols.push([s, V]);
    }
    // 軌道代表でグループ化・窓ヒット数集計（類は窓ヒット 0 のものも数える）
    const classHits = new Map(); // rep -> hits（0 も含む全類）
    for (const [s, V] of sols) {
      const rep = orbitRep(s, V);
      const rs = Math.abs(parseInt(rep.split(',')[0], 10));
      if (rs > r3MaxRepS) r3MaxRepS = rs;
      if (!classHits.has(rep)) classHits.set(rep, 0);
      if (s >= 2 - U && s <= -1) classHits.set(rep, classHits.get(rep) + 1);
    }
    const C = classHits.size;
    r3Classes += C;
    let zeroHitClasses = 0; for (const v of classHits.values()) if (v === 0) zeroHitClasses++;
    r3ZeroHit += zeroHitClasses;
    // 類数公式: ∏(e_p+1)（p 奇・p ≡ ±1 mod 8）・篩通過前提
    const fac = factorBig(m);
    let F = 1;
    for (const [p, a] of fac) if (p !== 2 && (p % 8 === 1 || p % 8 === 7)) F *= (a + 1);
    // 窓ヒット合計 = hist[U]？
    let hits = 0; for (const v of classHits.values()) hits += v;
    if (hits !== hist[U]) { r3OrbitSumOk = false; if (r3MismatchList.length < 10) r3MismatchList.push(['hits', U, hits, hist[U]]); }
    // C = F？（ボックス |s| ≤ 2U 内の完全類列挙を仮定・rep がボックス外なら不一致として検出）
    if (C !== F) { r3FormulaOk = false; r3ClassMismatch++; if (r3MismatchList.length < 20) r3MismatchList.push(['CvsF', U, C, F]); }
    const key = C + ',' + hits;
    hitHist.set(key, (hitHist.get(key) || 0) + 1);
  }
}

// ---------- R5: 活動プロファイル（P(active) の剰余類依存・U ∈ [1e5, 1e6]） ----------
const LO = 100000, HI = 1000000;
function activeProfile(mod) {
  const act = new Array(mod).fill(0), tot = new Array(mod).fill(0);
  for (let U = LO; U <= HI; U++) { const r = U % mod; tot[r]++; if (hist[U] > 0) act[r]++; }
  return act.map((a, r) => tot[r] ? a / tot[r] : null);
}
function weightedProfile(mod) { // テンプレート重み付き剰余類分布
  const w = new Array(mod).fill(0);
  for (let U = LO; U <= HI; U++) w[U % mod] += hist[U];
  const s = w.reduce((a, b) => a + b, 0);
  return w.map(x => x / s);
}
const prof9 = activeProfile(9);
const prof27 = activeProfile(27);
const prof18w = weightedProfile(18);
// 3-篩の理論予測（奇数U・mod 18 クラス別の相対活動率）
// {3,9,15}: 3 ∤ U²+8 → 常に通過（率 1）
// {1,17}: v₃ ≥ 2・奇数 v₃ の確率 = 1/3−1/9+1/27−… = 1/4 → 率 3/4
// {5,7,11,13}: v₃=1 → 禁止（率 0）
const pred18 = { 1: 0.75, 3: 1, 5: 0, 7: 0, 9: 1, 11: 0, 13: 0, 15: 1, 17: 0.75 };
// 実測: 奇数アクティブUの mod 6 内訳
let oddActive = 0, oddR1 = 0, oddR3 = 0, oddR5 = 0;
for (let U = LO; U <= HI; U++) {
  if (U % 2 === 1 && hist[U] > 0) {
    oddActive++;
    if (U % 6 === 1) oddR1++;
    if (U % 6 === 3) oddR3++;
    if (U % 6 === 5) oddR5++;
  }
}
// 活動密度のスケール則（(log U)^{−1/2} 予測との比較）
function activeDensity(lo, hi) {
  let a = 0;
  for (let U = lo; U <= hi; U++) if (hist[U] > 0) a++;
  return a / (hi - lo + 1);
}
function meanHist(lo, hi) {
  let a = 0, t = 0;
  for (let U = lo; U <= hi; U++) if (hist[U] > 0) { a++; t += hist[U]; }
  return a ? t / a : 0;
}
const dens = [
  [10000, 20000], [50000, 100000], [200000, 400000], [500000, 1000000]
].map(([lo, hi]) => ({ lo, hi, d: activeDensity(lo, hi), mean_hist: meanHist(lo, hi) }));

// ---------- R6: 2点活動相関 A(h) と K2213 c'_h との比較 ----------
// K2213 出版値（x=1e6・h=1..16）
const cprimes = { 1: 0.0270, 2: 0.0647, 3: 0.0498, 4: 0.0489, 5: 0.0259, 6: 0.1016, 7: 0.0360, 8: 0.0605, 9: 0.0653, 10: 0.0540, 11: 0.0416, 12: 0.1076, 13: 0.0243, 14: 0.0518, 15: 0.0485, 16: 0.0806 };
const Ah = {};
{
  for (let h = 1; h <= 16; h++) {
    let both = 0, n = 0;
    for (let U = LO; U + h <= HI; U++) { n++; if (hist[U] > 0 && hist[U + h] > 0) both++; }
    Ah[h] = both / n;
  }
}
// 3-篩だけによる 2 点予測（mod 9 一次近似）: A9 = {0,1,3,6,8}
{
  const A9 = [0, 1, 3, 6, 8];
  const pass9 = r => A9.includes(((r % 9) + 9) % 9);
  for (let h = 1; h <= 16; h++) {
    let cnt = 0;
    for (let r = 0; r < 9; r++) if (pass9(r) && pass9(r + h)) cnt++;
    Ah['pred3_' + h] = cnt / 9;
  }
}
// c'_h と A(h) の順位相関（Spearman）
function spearman(a, b) {
  const n = a.length;
  const ra = a.map((v, i) => [v, i]).sort((x, y) => x[0] - y[0]).map((_, j) => j);
  const rb = b.map((v, i) => [v, i]).sort((x, y) => x[0] - y[0]).map((_, j) => j);
  const ia = new Array(n), ib = new Array(n);
  a.map((v, i) => [v, i]).sort((x, y) => x[0] - y[0]).forEach((_, j) => ia[_[1]] = j);
  b.map((v, i) => [v, i]).sort((x, y) => x[0] - y[0]).forEach((_, j) => ib[_[1]] = j);
  let s = 0;
  for (let i = 0; i < n; i++) s += (ia[i] - ib[i]) ** 2;
  return 1 - 6 * s / (n * (n * n - 1));
}
const hs = []; for (let h = 1; h <= 16; h++) hs.push(h);
const rhoAh = spearman(hs.map(h => cprimes[h]), hs.map(h => Ah[h]));
const rhoPred3 = spearman(hs.map(h => cprimes[h]), hs.map(h => Ah['pred3_' + h]));

// ---------- hist 値分布（U ≤ 20000）と K2070 s(k) 出版表との照合 ----------
const valDist = new Map();
{
  for (let U = 1; U <= 20000; U++) {
    if (hist[U] > 0) valDist.set(hist[U], (valDist.get(hist[U]) || 0) + 1);
  }
}
const valDistObj = {}; for (const [k, v] of [...valDist.entries()].sort((a, b) => a[0] - b[0])) valDistObj[k] = v;
const k2070 = { 1: 1743, 2: 1161, 3: 29, 4: 183, 5: 1, 6: 6, 8: 3 };
let k2070match = true;
for (const k of Object.keys(k2070)) if ((valDist.get(parseInt(k, 10)) || 0) !== k2070[k]) k2070match = false;
for (const [k, v] of valDist) if (!(k in k2070)) k2070match = false;

// ---------- 出力 ----------
const t3 = Date.now();
const result = {
  script: 'q6_pell.js',
  X, UCHECK, UFACT, UCLASS,
  elapsed_ms: { hist: t2 - t1, total: t3 - t0 },
  rootTotal,
  R1_reformulation: {
    checked_U: r1Checked, templates: r1Templates,
    set_equal: r1SetOk, count_equal: r1CountOk, mismatches: r1Mismatches,
  },
  R2_sieve: {
    no_q5mod8_divides: r2NoQ5,
    active_implies_even_q3mod8: r2ActiveSieveOk,
    active_U: r2Active, inactive_U: r2Inactive,
    inactive_explained_by_sieve: r2InactiveExplained,
    inactive_window_miss: r2InactiveWindowMiss,
    mod9_theorem_holds: r2Mod9Ok,
    violations: r2Violations,
  },
  R4_parity: {
    u_eq_2mod4_zero: r4ParityOk,
    v2_u2plus8_in_0_3: r4V2Ok,
  },
  R3_orbits: {
    theorem_hist_equals_halfC: r3TheoremOk,
    theorem_checked_U: r3TheoremChecked,
    theorem_integral_ok: r3IntegralOk,
    theorem_violations: r3TheoremViolations,
    inactive_sieve_pass: r3InactiveSievePass,
    inactive_sieve_pass_m8square: r3InactiveM8square,
    orbit_sum_equals_hist: r3OrbitSumOk,
    class_formula_holds: r3FormulaOk,
    class_mismatch_count: r3ClassMismatch,
    max_rep_abs_s: r3MaxRepS, zero_hit_classes: r3ZeroHit,
    mismatch_list: r3MismatchList,
    class_hit_joint: Object.fromEntries([...hitHist.entries()].sort((a, b) => (a[0] < b[0] ? -1 : 1)).slice(0, 40)),
  },
  R5_activity: {
    P_active_by_U_mod9: prof9,
    P_active_by_U_mod27: prof27,
    weighted_U_mod18: prof18w,
    odd_active: oddActive,
    odd_share_r1mod6: oddR1 / oddActive,
    odd_share_r3mod6: oddR3 / oddActive,
    odd_share_r5mod6: oddR5 / oddActive,
    predicted_r3mod6_share: 3 / 4.5,
    density_scales: dens,
  },
  R6_twopoint: {
    A_h: Object.fromEntries(hs.map(h => [h, Ah[h]])),
    pred3_h: Object.fromEntries(hs.map(h => [h, Ah['pred3_' + h]])),
    spearman_cprime_vs_Ah: rhoAh,
    spearman_cprime_vs_pred3: rhoPred3,
  },
  crosscheck: {
    hist_value_dist_U20k: valDistObj,
    K2070_sk_table_match: k2070match,
  },
};
fs.writeFileSync(OUT, JSON.stringify(result, null, 1) + '\n');
console.log('allOk summary:', JSON.stringify({
  r1: r1SetOk && r1CountOk, r2: r2NoQ5 && r2ActiveSieveOk && r2Mod9Ok, r3: r3OrbitSumOk && r3FormulaOk,
  r4: r4ParityOk && r4V2Ok, k2070: k2070match,
}));
console.log('written:', OUT);
