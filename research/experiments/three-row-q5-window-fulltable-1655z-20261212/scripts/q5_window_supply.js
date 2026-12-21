#!/usr/bin/env node
// q5_window_supply.js — 3×m・q=5 (N₅ = 6·N₆ + 接線 + クリップ) の全点 O(X·polylog) 生成
//
// K2052（three-row-q5-clip-kappa）の per-m 機械（verify_clip_kappa.py・m=500..512000
// の11点）を全テーブル化:
//   N₅(m) = 6·N₆(m) + tangent(m) + clip(m)
//   N₆(m): K2208 と同じ (Y,d) 窓計数（hist → S → N₆・O(X·polylog)）
//   tangent(m): Pell 族 (U,V)=(8,6)→(3U+4V,2U+3V)・Σ 2(m−U)（U ≤ m−1）
//   clip(m): K2052 の unified clip_count を (U,V,δ) だけで表す分解
//     小領域 (U ≤ m−1): clip_count = 2·c₀ は m 非依存（鏡像対称性）
//       c₀ = #{z ∈ [V, U−1]: z ≡ U mod 2} = ⌊(U−V)/2⌋
//     大領域 (m ≤ U ≤ m' 条件 U+V+δ ≤ 2m−2): clip_count = 2·cL
//       cL = m − (U+V+δ)/2・δ = (U−V) mod 2
//     clip(m) = 4·( Σ_{U≤m−1} c₀ + Σ_active cL )
//       小領域項 = c₀ の U-bucket prefix（O(1)/m）
//       大領域項 = イベント駆動スイープ（各テンプレートは enter m_e =
//         ceil((U+V+2+δ)/2) で追加・m = U+1 で除去・集計は
//         cnt·m − (Σ(U+V+δ))/2 のみ）→ O(#templates) 全体
//   導出の根拠: unified clip_count（K2052 と同一式）の2つの区間は
//     それぞれ鏡像 (z → 2m−2−z・全 z 同一パリティ) で同じ計数に落ち、
//     小領域では [V, U−1]（m 非依存）・大領域では [V, 2m−2−U] になる。
//     本スクリプトは直接ループ版（K2052 stats の忠実移植）との全点一致で検証。
//
// 検証スタック:
//   1. K2052 出版値 11 点（m=500..512000・n6c/tangent/clip/n5 厳密一致・交叉言語）
//   2. 直接ループ参照実装（per-template unified clip_count・K2052 stats() の
//      忠実移植）との一致（n6c/tangent/clip/n5・代表 m）
//   3. K2208 N₆ 出版値 14 点
//   4. δ₁·m³ の2公式一致（N₅·C1²·C2·m³/C4³ vs 576·N₅/(m−1)²）
//
// usage: node q5_window_supply.js <X> <out.json> [directcheck_ms_csv]

"use strict";
const fs = require("fs");

const X = parseInt(process.argv[2] || "1000000", 10);
const OUT = process.argv[3] || "output/q5_window_1e6.json";
const DIRECT_MS = (process.argv[4] || "500,2000,8000,50000").split(",").map(Number);
const SQ2 = Math.sqrt(2);

// ---------- 数論機械（K2052/K2208 と同一） ----------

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

// ---------- K2052 の unified clip_count（直接ループ参照用・忠実移植） ----------

function clipCount(U, V, W, m) {
  const spans = [U, V, W].sort((a, b) => a - b);
  const mx = spans[2], s2 = spans[1];
  const par = U % 2;
  const M2 = 2 * (m - 1);
  let cnt = 0;
  let lo = Math.max(mx, M2 - mx + 1), hi = M2 - s2;
  if (hi >= lo) {
    lo += (par - lo % 2 + 2) % 2;
    if (hi >= lo) cnt += Math.floor((hi - lo) / 2) + 1;
  }
  let lo2 = s2, hi2 = Math.min(M2 - mx, mx - 1);
  if (hi2 >= lo2) {
    lo2 += (par - lo2 % 2 + 2) % 2;
    if (hi2 >= lo2) cnt += Math.floor((hi2 - lo2) / 2) + 1;
  }
  return cnt;
}

// 直接ループ版 stats（K2052 verify_clip_kappa.py stats() の忠実移植・参照実装）
function statsDirect(m, spf, cache) {
  let n6cHalf = 0;
  for (let d = 1; d < m; d++) {
    const disc = 2 * d * (m - 1 + d) - 4;
    if (disc < 0) break;
    const A = Math.sqrt(disc) - d;
    const discB = d * (2 * (m - 1) - d) - 4;
    if (discB < 0) break;
    const B = Math.sqrt(discB);
    const lo = Math.ceil(Ld(d)), hi = Math.floor(Math.min(A, B));
    if (hi < lo) continue;
    const cls = validClasses(d, spf, cache);
    if (cls.length === 0) continue;
    for (const r of cls) {
      const first = r + 2 * d * Math.ceil((lo - r) / (2 * d));
      for (let Y = first; Y <= hi; Y += 2 * d) {
        const e = (Y * Y + 4) / d;
        const U = (e - d) / 2 + Y;
        n6cHalf += m - U;
      }
    }
  }
  const n6c = 2 * n6cHalf;
  let tang = 0;
  { let U = 8, V = 6;
    while (U <= m - 1) { tang += 2 * (m - U); const nU = 3 * U + 4 * V, nV = 2 * U + 3 * V; U = nU; V = nV; }
  }
  let clipHalf = 0, ntmpl = 0;
  for (let d = 1; d <= Math.floor(0.25 * m) + 10; d++) {
    const lo = Math.max(1, Math.ceil(Ld(d)));
    const disc2 = d * d + 4 * (2 * d * m - 2 * d - 4);
    const A2 = disc2 >= 0 ? (Math.sqrt(disc2) - d) / 2 : -1.0;
    const discA = 2 * d * (m - 1 + d) - 4;
    const A = discA >= 0 ? Math.sqrt(discA) - d : -1.0;
    const hi = Math.floor(Math.max(A2, A));
    if (hi < lo) continue;
    const cls = validClasses(d, spf, cache);
    if (cls.length === 0) continue;
    for (const r of cls) {
      const first = r + 2 * d * Math.ceil((lo - r) / (2 * d));
      for (let Y = first; Y <= hi; Y += 2 * d) {
        const e = (Y * Y + 4) / d;
        const Xc = (e - d) / 2, Vc = (e + d) / 2;
        const Uc = Xc + Y, Wc = Xc - Y;
        if (Wc < 1) continue;
        clipHalf += clipCount(Uc, Vc, Wc, m);
        ntmpl++;
      }
    }
  }
  const clip = 2 * clipHalf;
  const N5 = 6 * n6c + tang + clip;
  return { m, n6c, tangent: tang, clip, n5: N5, templates_y_side: ntmpl };
}

// ---------- 主計算: 全点 N₅ テーブル ----------

const t0 = Date.now();
const spf = spfSieve(2 * Math.floor(X / 2) + 8);
const sqrtCache = new Map();

// クリップ窓（U+V ≤ 2X−2）と供給窓（U ≤ X）の和集合列挙:
//   hi = max(A2, A)（A2 は大領域上端・A は U ≤ X 上端・A2 ≥ [U ≤ X−1 の範囲] を含むが
//   U = X, V = X−1 の縁帯は A のみ → hi = max(A2, A) で双方をカバー）
const hist = new Float64Array(X + 2);      // hist[U]（U ≤ X・供給）
const c0At = new Float64Array(X + 2);      // c0At[U] = Σ c₀（その U のテンプレート群）
let nClipWindow = 0, nSupply = 0, nLargeOnly = 0;

// イベント（counting sort 用のカウント）
const enterCnt = new Int32Array(X + 3);
const leaveCnt = new Int32Array(X + 3);
const tplEnterM = [], tplEnterW = [], tplLeaveM = [], tplLeaveW = [];

const dMax = Math.floor(0.25 * X) + 10;
for (let d = 1; d <= dMax; d++) {
  const lo = Math.max(1, Math.ceil(Ld(d)));
  const disc2 = d * d + 4 * (2 * d * X - 2 * d - 4);
  const A2 = disc2 >= 0 ? (Math.sqrt(disc2) - d) / 2 : -1.0;
  const discA = 2 * d * (X + d) - 4;
  const A = discA >= 0 ? Math.sqrt(discA) - d : -1.0;
  const hi = Math.floor(Math.max(A2, A));
  if (hi < lo) continue;
  const cls = validClasses(d, spf, sqrtCache);
  if (cls.length === 0) continue;
  for (const r of cls) {
    const first = r + 2 * d * Math.ceil((lo - r) / (2 * d));
    for (let Y = first; Y <= hi; Y += 2 * d) {
      const e = (Y * Y + 4) / d;
      const Xc = (e - d) / 2, V = (e + d) / 2;
      const U = Xc + Y, W = Xc - Y;
      if (W < 1) continue;
      nClipWindow++;
      const isSupply = U <= X;
      if (isSupply) { hist[U]++; nSupply++; } else nLargeOnly++;
      // 小領域 c₀（U ≤ X のテンプレートのみ小領域に入り得る）
      if (isSupply) c0At[U] += Math.floor((U - V) / 2);
      // 大領域イベント
      const delta = (U - V) % 2;
      const me = Math.ceil((U + V + 2 + delta) / 2);
      if (me <= U && me <= X) {
        const w = U + V + delta;
        tplEnterM.push(me); tplEnterW.push(w);
        enterCnt[me]++;
        if (U + 1 <= X) { tplLeaveM.push(U + 1); tplLeaveW.push(w); leaveCnt[U + 1]++; }
      }
    }
  }
}

// counting sort: m 別のイベントリスト
const enterStart = new Int32Array(X + 3);
for (let m = 1; m <= X; m++) enterStart[m + 1] = enterStart[m] + enterCnt[m];
const enterW = new Float64Array(tplEnterW.length);
{
  const pos = enterStart.slice();
  for (let i = 0; i < tplEnterM.length; i++) enterW[pos[tplEnterM[i]]++] = tplEnterW[i];
}
const leaveStart = new Int32Array(X + 3);
for (let m = 1; m <= X; m++) leaveStart[m + 1] = leaveStart[m] + leaveCnt[m];
const leaveW = new Float64Array(tplLeaveW.length);
{
  const pos = leaveStart.slice();
  for (let i = 0; i < tplLeaveM.length; i++) leaveW[pos[tplLeaveM[i]]++] = tplLeaveW[i];
}

// ---------- S・N₆ 全点（K2208 と同一） ----------
const S = new Float64Array(X + 2);
{
  let acc = 0;
  for (let x = 0; x <= X; x++) { acc += hist[x]; S[x] = 2 * acc; }
}
const N6 = new Float64Array(X + 3);
{
  let acc = 0;
  for (let m = 1; m <= X + 1; m++) { acc += S[m - 1]; N6[m] = acc; }
}

// c₀ prefix
const SP = new Float64Array(X + 2);
{
  let acc = 0;
  for (let u = 0; u <= X; u++) { acc += c0At[u]; SP[u] = acc; }
}

// Pell 族（接線）: U ≤ X−1 の族メンバー
const pellU = [];
{
  let U = 8, V = 6;
  while (U <= X - 1) { pellU.push(U); const nU = 3 * U + 4 * V, nV = 2 * U + 3 * V; U = nU; V = nV; }
}
const pellAt = new Int32Array(X + 2); // pellAt[m] = #{U_i = m}
for (const u of pellU) pellAt[u] = 1;

// ---------- スイープ: 全点 N₅ ----------
const N5 = new Float64Array(X + 3);
const CLIP = new Float64Array(X + 3);
const TANG = new Float64Array(X + 3);
{
  let cnt = 0, sumW = 0, tang = 0, k = 0;
  for (let m = 1; m <= X; m++) {
    // leaves（U = m−1 のテンプレートが大領域を離れる）
    for (let i = leaveStart[m]; i < leaveStart[m + 1]; i++) { cnt--; sumW -= leaveW[i]; }
    // enters
    for (let i = enterStart[m]; i < enterStart[m + 1]; i++) { cnt++; sumW += enterW[i]; }
    // tangent: tang(m) = tang(m−1) + 2·#{U_i ≤ m−1}
    k += pellAt[m - 1];
    tang += 2 * k;
    // clip
    const largeSum = cnt * m - sumW / 2;
    const clip = 4 * (SP[m - 1] + largeSum);
    TANG[m] = tang; CLIP[m] = clip;
    N5[m] = 6 * N6[m] + tang + clip;
  }
  // m = X+1（N₆ のみ +1 点・クリップは窓外のため本機械の対象外）
  // ※ 注意: clip(X+1) には U+V ≤ 2X のテンプレートが必要（窓は 2X−2 まで）
  //   → 本キットの N₅ は m ≤ X が全点保証範囲。m = X+1 は掲載しない。
}

const elapsedMain = Date.now() - t0;

// ---------- δ₁·m³ ----------

function d1m3(n5, m) {
  const C1 = (m - 2) * (m - 3) / 2;
  const C2 = (m - 1) * (m - 2) * (m - 3) / 6;
  const C4 = m * (m - 1) * (m - 2) * (m - 3) / 24;
  return n5 * C1 * C1 * C2 * m * m * m / (C4 * C4 * C4);
}
function d1m3Alt(n5, m) { return 576 * n5 / ((m - 1) * (m - 1)); }

// ---------- 積分（K2052 と同一・Simpson+Richardson） ----------

function simpson(f, a, b, n) {
  if (n % 2) n++;
  const h = (b - a) / n;
  let s = f(a) + f(b);
  for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + i * h);
  return s * h / 3;
}
function richardson(f, a, b, n1, n2) {
  const v1 = simpson(f, a, b, n1), v2 = simpson(f, a, b, n2);
  return v2 + (v2 - v1) / 15.0;
}
const TSTAR = (SQ2 - 1) / 2, T2 = 2 / (4 + 3 * SQ2);
function integrals() {
  const I = (SQ2 / 4) * Math.asinh(1); // K2052 簡約閉形式（WK8a）
  const I1 = I - 0.25;
  const f1 = t => 1 + 2 * t - 2 * Math.sqrt(2 * t * (1 + t));
  const I1num = richardson(s => 2 * s * f1(s * s), 0, Math.sqrt(TSTAR), 5000, 10000);
  const a = t => Math.sqrt(2 * t * (1 + t)) - t;
  const a2 = t => (Math.sqrt(t * t + 8 * t) - t) / 2;
  const F2 = (y, t) => 2 * y - y * y * y / (3 * t) - y * y / 2;
  const g2 = t => {
    if (t <= 0) return 0;
    const lo = Math.max(a(t), (1 + SQ2) * t), hi = a2(t);
    if (hi <= lo) return 0;
    return (F2(hi, t) - F2(lo, t)) / t;
  };
  const I2 = richardson(s => 2 * s * g2(s * s), 0, Math.sqrt(T2), 10000, 20000);
  return { I, I1, I1num, I2 };
}
const INT = integrals();
const C_STAR = (5 / Math.PI) * INT.I;
const KAPPA = (5 / (2 * Math.PI)) * (INT.I1 + INT.I2);
const N5_LIM = 3 * C_STAR + KAPPA;
const D1_LIM = 576 * N5_LIM;

// ---------- 検証 ----------

const K2052_PINS = {
  500: [60124, 2328, 14024, 377096],
  1000: [244258, 5328, 55848, 1526724],
  2000: [981852, 12064, 226668, 6129844],
  4000: [3948060, 28064, 895240, 24611664],
  8000: [15825794, 60064, 3571428, 98586256],
  16000: [63422400, 137040, 14141760, 394813200],
  32000: [253616064, 297040, 57314464, 1579307888],
  64000: [1015316390, 634160, 227648896, 6320181396],
  128000: [4061496984, 1402160, 913256000, 25283640064],
  256000: [16251382932, 2938160, 3640008096, 101151243848],
  512000: [64998254000, 6387904, 14592191812, 404588103716],
};
const N6_PUB = {
  100: 2220, 500: 60124, 1000: 244258, 2000: 981852, 4000: 3948060, 8000: 15825794,
  16000: 63422400, 32000: 253616064, 64000: 1015316390, 128000: 4061496984,
  256000: 16251382932, 300001: 22312833456, 512000: 64998254000, 1000001: 247969292706,
};

const verification = { k2052: [], direct: [], n6: [], d1_formula: [], allOk: true };

// 1. K2052 厳密ピン（n6c, tangent, clip, n5）
for (const [k, [n6c, tang, clip, n5]] of Object.entries(K2052_PINS)) {
  const m = parseInt(k, 10);
  if (m > X) continue;
  const ok = N6[m] === n6c && TANG[m] === tang && CLIP[m] === clip && N5[m] === n5;
  verification.k2052.push({ m, n6c: N6[m], tangent: TANG[m], clip: CLIP[m], n5: N5[m],
    expect: { n6c, tangent: tang, clip, n5 }, ok });
  if (!ok) verification.allOk = false;
}
// 2. 直接ループ参照（K2052 stats() 忠実移植）との一致
{
  const cache = new Map();
  for (const m of DIRECT_MS) {
    if (m > X) continue;
    const r = statsDirect(m, spf, cache);
    const ok = r.n6c === N6[m] && r.tangent === TANG[m] && r.clip === CLIP[m] && r.n5 === N5[m];
    verification.direct.push({ m, direct: r, sweep: { n6c: N6[m], tangent: TANG[m], clip: CLIP[m], n5: N5[m] }, ok });
    if (!ok) verification.allOk = false;
  }
}
// 3. K2208 N₆ 出版値
for (const [k, v] of Object.entries(N6_PUB)) {
  const m = parseInt(k, 10);
  if (m > X + 1) continue;
  const ok = N6[m] === v;
  verification.n6.push({ m, expected: v, got: N6[m], ok });
  if (!ok) verification.allOk = false;
}
// 4. δ₁ 2公式
for (const m of [500, 8000, 128000, 512000, Math.min(1000000, X)].filter(m => m >= 4 && m <= X)) {
  const a = d1m3(N5[m], m), b = d1m3Alt(N5[m], m);
  const ok = Math.abs(a - b) <= 1e-6 * Math.abs(a);
  verification.d1_formula.push({ m, formula: a, alt: b, ok });
  if (!ok) verification.allOk = false;
}

// ---------- 系列・解析 ----------

const seriesM = [500, 1000, 2000, 4000, 8000, 16000, 32000, 64000, 128000, 256000, 512000,
  300001, 640000, 800000, 1000000, 1000001, 2000000, 4000000, 8000000, 10000000]
  .filter(m => m <= X) // N₅ は m ≤ X が全点保証範囲
  .sort((a, b) => a - b);
const series = seriesM.map(m => {
  const clip = CLIP[m], n5 = N5[m];
  return {
    m, n6c: N6[m], tangent: TANG[m], clip, n5,
    clip_over_m2: clip / (m * m), clip_dev: clip / (m * m) - KAPPA,
    n5_over_m2: n5 / (m * m), n5_gap: n5 / (m * m) - N5_LIM,
    tangent_over_m2: TANG[m] / (m * m),
    d1m3: d1m3Alt(n5, m), d1_gap: d1m3Alt(n5, m) - D1_LIM,
  };
});

// N₅/m²・clip/m² の範囲（[1e5, X]）と減衰
const analysis = {};
{
  let mn = Infinity, mnAt = -1, mx = -Infinity, mxAt = -1;
  let cmn = Infinity, cmnAt = -1, cmx = -Infinity, cmxAt = -1;
  for (let m = 100000; m <= X; m++) {
    const v = N5[m] / (m * m);
    if (v < mn) { mn = v; mnAt = m; }
    if (v > mx) { mx = v; mxAt = m; }
    const c = CLIP[m] / (m * m);
    if (c < cmn) { cmn = c; cmnAt = m; }
    if (c > cmx) { cmx = c; cmxAt = m; }
  }
  analysis.n5_range_1e5_to_X = { min: mn, minAt: mnAt, max: mx, maxAt: mxAt };
  analysis.clip_range_1e5_to_X = { min: cmn, minAt: cmnAt, max: cmx, maxAt: cmxAt };
}
// gap 減衰（ダイアディック点列）
{
  const pts = [];
  for (let m = 125000; m <= X; m *= 2) {
    pts.push({ m, n5_gap: N5[m] / (m * m) - N5_LIM, clip_dev: CLIP[m] / (m * m) - KAPPA,
      d1: d1m3Alt(N5[m], m) });
  }
  analysis.gap_dyadic = pts;
  // |n5_gap| の減衰指数（対数フィット）
  const lg = pts.map(p => [Math.log(p.m), Math.log(Math.abs(p.n5_gap))]);
  let sx = 0, sy = 0, sxx = 0, sxy = 0;
  for (const [lx, ly] of lg) { sx += lx; sy += ly; sxx += lx * lx; sxy += lx * ly; }
  const n = lg.length;
  analysis.n5_gap_decay_exponent = -(n * sxy - sx * sy) / (n * sxx - sx * sx);
}

const results = {
  X, elapsed_ms: elapsedMain,
  templates: { clip_window_y_side: nClipWindow, supply_y_side: nSupply, large_only_y_side: nLargeOnly,
    large_events: tplEnterW.length, pell_family: pellU },
  constants: {
    c_star: C_STAR, kappa_star: KAPPA, n5_over_m2_limit: N5_LIM, delta1_m3_limit: D1_LIM,
    I: INT.I, I1: INT.I1, I1_numerical: INT.I1num, I2: INT.I2,
    k2052_published: { kappa_star: 0.05564211218604572, n5_limit: 1.543482776605314, d1_limit: 889.0460793246609 },
  },
  verification,
  series,
  analysis,
  note: "N₅ の全点保証範囲は m ≤ X（クリップ窓は U+V ≤ 2X−2 まで列挙）。m = X+1 は N₆ のみ。",
};

fs.writeFileSync(OUT, JSON.stringify(results, null, 1));
console.log("X =", X, "elapsed_ms =", elapsedMain);
console.log("templates: clipWindow =", nClipWindow, " supply =", nSupply, " largeOnly =", nLargeOnly, " events =", tplEnterW.length);
console.log("verification allOk =", verification.allOk);
for (const v of verification.k2052) if (!v.ok) console.log("  K2052 PIN FAIL", v.m, JSON.stringify(v));
for (const v of verification.direct) if (!v.ok) console.log("  DIRECT FAIL", v.m, JSON.stringify(v));
for (const v of verification.n6) if (!v.ok) console.log("  N6 FAIL", v.m);
for (const v of verification.d1_formula) if (!v.ok) console.log("  D1 FAIL", v.m);
console.log("constants: kappa* =", KAPPA.toPrecision(12), "(K2052:", "0.05564211218604572)",
  " n5lim =", N5_LIM.toPrecision(12), " d1lim =", D1_LIM.toFixed(6));
console.log("series:");
for (const r of series) console.log("  m=" + r.m, "clip/m2=" + r.clip_over_m2.toFixed(7),
  "dev=" + r.clip_dev.toExponential(2), "n5/m2=" + r.n5_over_m2.toFixed(7),
  "gap=" + r.n5_gap.toExponential(2), "d1m3=" + r.d1m3.toFixed(3), "tang/m2=" + r.tangent_over_m2.toExponential(2));
console.log("analysis:", JSON.stringify(analysis));
