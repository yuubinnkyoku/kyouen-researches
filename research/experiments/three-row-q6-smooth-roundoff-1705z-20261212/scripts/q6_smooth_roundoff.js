#!/usr/bin/env node
// q6_smooth_roundoff.js — 3×m・q=6 供給 S(x) の Smooth/Roundoff 厳密分解と揺れの定量モデル
//
// 分解（恒等式・定義）:
//   S_half(x) = #{テンプレート: U ≤ x}（Y 側・S(x) = 2·S_half(x)）
//   Smooth_half(x)  = Σ_{d: A(d,x) ≥ L(d)} ρ(2d)·(A(d,x)−L(d))/(2d)
//                     （A(d,x) = √(2d(x+d)−4)−d・L(d) = d+√(2d²+2d−4)・ρ(2d) = z²≡−4 mod 2d の根数）
//   Roundoff_half(x) = S_half(x) − Smooth_half(x)  （剰余類丸め誤差の総和・定義より恒等的）
//
// 紙主張（README に証明）: Smooth_half(x) = (c*/2)x + O(x·e^{−c√log x})（K2051 Ikehara + 部分積分）。
// よって等分布予想 S_half(x)/x → c*/2 ⟺ Roundoff_half(x) = o(x)。
//
// 定量モデル（quasi-random 仮定）: 各 (d,剰余類) の丸め偏差は
//   N ∈ {⌊μ⌋, ⌈μ⌉}・P(⌈μ⌉) = {μ}（μ = ℓ/(2d)・窓位置一様）なので
//   Var_model(x) = Σ_d ρ(2d)·φ(1−φ)・φ = {μ_d} → std(Roundoff) ≈ √Var_model。
//
// 数論機械（validClasses 等）は K2209 出版版 q6_window_supply_1e7.js から不改変移植。
//
// usage: node q6_smooth_roundoff.js <X> <out.json>

"use strict";
const fs = require("fs");

const X = parseInt(process.argv[2] || "1000000", 10);
const OUT = process.argv[3] || "output/q6_smooth_roundoff.json";
const SQ2 = Math.sqrt(2);
const RMAX = 2200000; // ρ(2d) 計算範囲（D(10⁷) ≈ 2.071e6 を被覆）

// ---------- 数論機械（K2209 出版版と同一） ----------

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

// ---------- パス 1: ρ(2d) と根の保存（d ≤ RMAX） ----------

const t0 = Date.now();
const spf = spfSieve(2 * RMAX + 8);
const sqrtCache = new Map();
const rho = new Int32Array(RMAX + 2);
const rootOff = new Int32Array(RMAX + 2);
let rootTotal = 0;
// 根の総数を先に数えるため 2 パス（または push を配列に）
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
const elapsedRho = Date.now() - t0;

// R(D) チェックポイント（K2051 R1 の延長）と根小数部モーメント
const RHO_MEAN = 5 / (2 * Math.PI);
const rCheckpoints = [1000, 10000, 100000, 500000, 1000000, 2000000, RMAX];
const rTable = [];
{
  let acc = 0, d = 1;
  const cps = new Set(rCheckpoints.filter(c => c <= RMAX));
  for (; d <= RMAX; d++) {
    acc += rho[d];
    if (cps.has(d)) rTable.push({ D: d, R: acc, ratio: acc / (RHO_MEAN * d) });
  }
}
const rootFrac = { count: 0, sum: 0, sumsq: 0, bins: new Array(16).fill(0) };
for (let d = 1; d <= RMAX; d++) {
  const m2 = 2 * d;
  for (let i = rootOff[d]; i < rootOff[d] + rho[d]; i++) {
    const f = ROOTS[i] / m2;
    rootFrac.count++; rootFrac.sum += f; rootFrac.sumsq += f * f;
    rootFrac.bins[Math.min(15, Math.floor(f * 16))]++;
  }
}
{
  const n = rootFrac.count, ex = rootFrac.sum / n;
  let chi = 0;
  for (const b of rootFrac.bins) chi += (b - n / 16) * (b - n / 16) / (n / 16);
  rootFrac.mean = ex;
  rootFrac.var = rootFrac.sumsq / n - ex * ex;
  rootFrac.chi2_16bins = chi;
  rootFrac.bins = rootFrac.bins;
}

// ---------- パス 2: U-ヒストグラム（K2209 主計算と同一） ----------

const t1 = Date.now();
const hist = new Float64Array(X + 2);
let dWithClasses = 0, dNonEmpty = 0, templates = 0;
const dHi = Math.floor(X / 2) + 1;
for (let d = 1; d <= dHi; d++) {
  const disc = 2 * d * (X + d) - 4;
  if (disc < 0) continue;
  const lo = Math.ceil(Ld(d));
  const hi = Math.floor(Math.sqrt(disc) - d);
  if (hi < lo) continue;
  dNonEmpty++;
  let cls;
  if (d <= RMAX) {
    cls = [];
    for (let i = rootOff[d]; i < rootOff[d] + rho[d]; i++) cls.push(ROOTS[i]);
  } else {
    cls = validClasses(d, spf, sqrtCache);
  }
  if (cls.length === 0) continue;
  dWithClasses++;
  for (const r of cls) {
    let first = r + 2 * d * Math.ceil((lo - r) / (2 * d));
    for (let Y = first; Y <= hi; Y += 2 * d) {
      const e = (Y * Y + 4) / d;
      const U = (e - d) / 2 + Y;
      hist[U]++;
      templates++;
    }
  }
}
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
const elapsedMain = Date.now() - t1;

// ---------- 検証（出版値ピン） ----------

const S_PUB = { 100: 48, 500: 232, 1000: 494, 5000: 2456, 10000: 4960, 50000: 24776, 100000: 49616, 300000: 148694, 1000000: 495760 };
const N6_PUB = {
  100: 2220, 500: 60124, 1000: 244258, 2000: 981852, 4000: 3948060, 8000: 15825794,
  16000: 63422400, 32000: 253616064, 64000: 1015316390, 128000: 4061496984,
  256000: 16251382932, 300001: 22312833456, 512000: 64998254000, 1000001: 247969292706,
  10000001: 24797426738964,
};
const verification = { S: [], N6: [], identity: [], allOk: true };
for (const [k, v] of Object.entries(S_PUB)) {
  const x = parseInt(k, 10);
  if (x > X) continue;
  const ok = S[x] === v;
  verification.S.push({ x, expected: v, got: S[x], ok });
  if (!ok) verification.allOk = false;
}
for (const [k, v] of Object.entries(N6_PUB)) {
  const m = parseInt(k, 10);
  if (m > X + 1) continue;
  const ok = N6[m] === v;
  verification.N6.push({ m, expected: v, got: N6[m], ok });
  if (!ok) verification.allOk = false;
}
{
  const reps = [1000, 50000, Math.min(300001, X + 1), Math.min(512000, X + 1), Math.min(1000001, X + 1), X + 1];
  for (const m of reps) {
    if (m > X + 1) continue;
    let s2 = 0;
    for (let U = 3; U <= m - 1; U++) s2 += hist[U] * (m - U);
    const ok = 2 * s2 === N6[m];
    verification.identity.push({ m, direct: 2 * s2, prefix: N6[m], ok });
    if (!ok) verification.allOk = false;
  }
}

// ---------- Smooth / Roundoff 機械 ----------

const C_STAR = 5 * SQ2 / (4 * Math.PI) * Math.asinh(1);
const C6_CONJ = C_STAR / 2;

// x における Smooth_half と Var_model（d ≤ dTop・窓非空のみ）
// dTop(x): A(d,x) ≥ L(d) となる最大 d（走査で決定・非単調性に頑健）
function dTopOf(x) {
  let top = 0;
  for (let d = 1; d <= Math.min(RMAX, Math.floor(x / 2) + 1); d++) {
    const A = Math.sqrt(2 * d * (x + d) - 4) - d;
    if (A >= Ld(d)) top = d;
  }
  return top;
}
function smoothAt(x, dTop) {
  let smooth = 0, varModel = 0, mClasses = 0;
  for (let d = 1; d <= dTop; d++) {
    const r = rho[d];
    if (r === 0) continue;
    const A = Math.sqrt(2 * d * (x + d) - 4) - d;
    const L = Ld(d);
    if (A < L) continue;
    const mu = (A - L) / (2 * d);
    smooth += r * mu;
    const phi = mu - Math.floor(mu);
    varModel += r * phi * (1 - phi);
    mClasses += r;
  }
  return { smooth, varModel, mClasses };
}

// ---------- 窓解析: Roundoff の揺れ vs 定量モデル ----------

const winDefs = X >= 10000000
  ? [[9000, 10000, 2000], [90000, 100000, 2000], [900000, 1000000, 1200], [9000000, 10000000, 400]]
  : X >= 1000000
  ? [[9000, 10000, 2000], [90000, 100000, 2000], [900000, 1000000, 1200]]
  : [[9000, 10000, 2000], [90000, 100000, 2000]];
const windows = [];
for (const [w1, w2, nPts] of winDefs) {
  const dTop = dTopOf(w2);
  const step = Math.max(1, Math.floor((w2 - w1) / (nPts - 1)));
  const ro = [], sd = [], sx = [], vm = [];
  let mCls = 0;
  for (let x = w1; x <= w2; x += step) {
    const { smooth, varModel, mClasses } = smoothAt(x, dTop);
    const roundoff = S[x] / 2 - smooth;
    ro.push(roundoff);
    sd.push(smooth - (C6_CONJ) * x);
    sx.push(S[x] / x);
    vm.push(varModel);
    mCls = mClasses;
  }
  const n = ro.length;
  const mean = ro.reduce((a, b) => a + b, 0) / n;
  const std = Math.sqrt(ro.reduce((a, b) => a + (b - mean) * (b - mean), 0) / n);
  const meanVm = vm.reduce((a, b) => a + b, 0) / n;
  const predStd = Math.sqrt(meanVm);
  const sdMean = sd.reduce((a, b) => a + b, 0) / n;
  const sdStd = Math.sqrt(sd.reduce((a, b) => a + (b - sdMean) * (b - sdMean), 0) / n);
  const sxMean = sx.reduce((a, b) => a + b, 0) / n;
  const sxStd = Math.sqrt(sx.reduce((a, b) => a + (b - sxMean) * (b - sxMean), 0) / n);
  let signChanges = 0;
  for (let i = 1; i < n; i++) if ((ro[i - 1] < 0) !== (ro[i] < 0)) signChanges++;
  windows.push({
    w1, w2, samples: n, step, dTop,
    roundoff_mean: mean, roundoff_std: std,
    smoothdev_mean: sdMean, smoothdev_std: sdStd,
    s_over_x_mean: sxMean, s_over_x_std: sxStd,
    var_model_mean: meanVm, pred_std: predStd,
    obs_over_pred: std / predStd,
    mean_classes: mCls,
    roundoff_sign_changes: signChanges,
  });
}

// ---------- Smooth 点表（収束比較） ----------

const smoothPoints = [10000, 100000, 300000, 1000000, 2000000, 3000000, 5000000, 10000000]
  .filter(x => x <= X).map(x => {
    const dTop = dTopOf(x);
    const { smooth, varModel, mClasses } = smoothAt(x, dTop);
    const half = S[x] / 2;
    return {
      x, dTop,
      S: S[x], s_half: half,
      s_over_x: S[x] / x, s_gap: S[x] / x - C_STAR,
      smooth_half: smooth, smooth_over_x: smooth / x, smooth_gap: smooth / x - C6_CONJ,
      roundoff: half - smooth,
      var_model: varModel, pred_std: Math.sqrt(varModel), classes: mClasses,
      gap_ratio_abs_s_over_smooth: Math.abs(S[x] / x - C_STAR) / Math.max(1e-300, Math.abs(smooth / x - C6_CONJ)),
    };
  });

// ---------- 累積検証（m ≤ 10⁵）: SmoothAcc vs N₆ ----------

const accMs = X >= 1000000 ? [10000, 100000] : [10000, 30000];
const accumulated = accMs.map(m => {
  // SmoothAcc(m) = 2·Σ_{x=1}^{m−1} Smooth_half(x)（d ループ外側化）
  let sum = 0;
  for (let d = 1; d <= RMAX; d++) {
    const r = rho[d];
    if (r === 0) continue;
    const L = Ld(d);
    // 窓が開く x の下界 x_min(d): A(d,x) ≥ L(d) ⟺ 2d(x+d)−4 ≥ (L+d)²
    const rhs = (L + d) * (L + d) + 4;
    // 2d(x+d) ≥ rhs ⟺ x ≥ rhs/(2d) − d
    const xmin = Math.max(1, Math.ceil(rhs / (2 * d) - d));
    if (xmin > m - 1) continue;
    const w = r / (2 * d);
    let inner = 0;
    for (let x = xmin; x <= m - 1; x++) {
      const A = Math.sqrt(2 * d * (x + d) - 4) - d;
      if (A >= L) inner += A - L;
    }
    sum += w * inner;
  }
  const smoothAcc = 2 * sum;
  const mainTerm = C_STAR * m * (m - 1) / 2;
  return {
    m,
    N6: N6[m],
    smoothAcc,
    rndAcc: (N6[m] - smoothAcc) / 2,
    smooth_gap: smoothAcc - mainTerm,
    n6_gap: N6[m] - mainTerm,
    gap_ratio_abs: Math.abs(N6[m] - mainTerm) / Math.max(1e-300, Math.abs(smoothAcc - mainTerm)),
  };
});

// ---------- per-d 分解診断: δ_d(x) = Σ_{roots}(N(d,z₀,x) − μ_d) ----------
// Σ_d δ_d(x) = Roundoff(x) が 2 独立経路（S 表 vs 根列挙）で一致するかの検証でもある。
// sumsq/var_model ≈ 1 → d 内はモデル通り・d 間で相殺。≪ 1 → d 内で既に相殺。

function perDDecomp(x, topK) {
  const dTop = dTopOf(x);
  const { smooth, varModel } = smoothAt(x, dTop);
  let sum = 0, sumsq = 0, sumabs = 0;
  const top = [];
  for (let d = 1; d <= dTop; d++) {
    const r = rho[d];
    if (r === 0) continue;
    const A = Math.sqrt(2 * d * (x + d) - 4) - d;
    const L = Ld(d);
    if (A < L) continue;
    const lo = Math.ceil(L), hi = Math.floor(A);
    const mu = (A - L) / (2 * d);
    let delta = 0;
    if (hi >= lo) {
      for (let i = rootOff[d]; i < rootOff[d] + r; i++) {
        const z0 = ROOTS[i];
        const first = z0 + 2 * d * Math.ceil((lo - z0) / (2 * d));
        const N = first <= hi ? Math.floor((hi - first) / (2 * d)) + 1 : 0;
        delta += N - mu;
      }
    } else {
      delta = -r * mu;
    }
    sum += delta; sumsq += delta * delta; sumabs += Math.abs(delta);
    if (topK > 0) {
      top.push([Math.abs(delta), d, delta, r, mu]);
    }
  }
  const roundoff = S[x] / 2 - smooth;
  const res = {
    x, dTop,
    sum_delta: sum,
    roundoff_from_table: roundoff,
    identity_ok: Math.abs(sum - roundoff) < 1e-6,
    sumsq_delta: sumsq, sumabs_delta: sumabs,
    var_model: varModel,
    sumsq_over_varmodel: sumsq / varModel,
  };
  if (topK > 0) {
    top.sort((a, b) => b[0] - a[0]);
    res.top_deltas = top.slice(0, topK).map(t => ({ d: t[1], delta: t[2], rho: t[3], mu: t[4] }));
  }
  return res;
}
const perDDecomps = [...new Set([100000, 1000000, X].filter(v => v <= X))].sort((a, b) => a - b)
  .map((v, i) => perDDecomp(v, i === 0 ? 0 : 8));

// 窓内 sumsq 平均（E[Σδ_d²] の代表値・d間相関の切り分け用）
const winSumsq = (function () {
  const w = windows[windows.length - 1];
  const nPts = 10;
  const step = Math.max(1, Math.floor((w.w2 - w.w1) / (nPts - 1)));
  let sumsq = 0, vm = 0, cnt = 0;
  for (let x = w.w1; x <= w.w2; x += step) {
    const r = perDDecomp(x, 0);
    sumsq += r.sumsq_delta; vm += r.var_model; cnt++;
  }
  return { w1: w.w1, w2: w.w2, points: cnt, avg_sumsq: sumsq / cnt, avg_var_model: vm / cnt, ratio: (sumsq / cnt) / (vm / cnt) };
})();

// ---------- hist[U] ギャップ相関（K2049 c_h の q=6 対応・測定） ----------

const gapScan = [];
if (X >= 1000000) {
  const xg = 1000000;
  for (let h = 1; h <= 16; h++) {
    let s = 0;
    for (let U = 1; U + h <= xg; U++) s += hist[U] * hist[U + h];
    gapScan.push({ h, c_h_raw: s / xg });
  }
}

// ---------- 出力 ----------

const results = {
  X, elapsed_ms: { rho: elapsedRho, main: elapsedMain, total: Date.now() - t0 },
  RMAX, rootTotal,
  constants: { c_star_conj: C_STAR, c6_conj: C6_CONJ, rho_mean_ikehara: RHO_MEAN, delta1_m4_target: 4000 * C_STAR },
  verification,
  r_table: rTable,
  root_fractions: rootFrac,
  windows,
  smooth_points: smoothPoints,
  per_d_decomp: perDDecomps,
  window_sumsq: winSumsq,
  accumulated,
  hist_gap_scan_1e6: gapScan,
};
fs.writeFileSync(OUT, JSON.stringify(results, null, 1));
console.log("X =", X, "elapsed_ms =", JSON.stringify(results.elapsed_ms));
console.log("templates(y-side) =", templates, " d_nonempty =", dNonEmpty, " d_with_classes =", dWithClasses, " rootTotal =", rootTotal);
console.log("verification allOk =", verification.allOk);
console.log("r_table:", JSON.stringify(rTable));
console.log("root_fractions: count =", rootFrac.count, "mean =", rootFrac.mean.toFixed(6), "var =", rootFrac.var.toFixed(6), "chi2 =", rootFrac.chi2_16bins.toFixed(1));
for (const w of windows) {
  console.log(`win [${w.w1},${w.w2}] n=${w.samples} dTop=${w.dTop}`);
  console.log(`  roundoff: mean=${w.roundoff_mean.toFixed(2)} std=${w.roundoff_std.toFixed(2)} signChanges=${w.roundoff_sign_changes}`);
  console.log(`  pred_std=${w.pred_std.toFixed(2)} obs/pred=${w.obs_over_pred.toFixed(3)} meanClasses=${w.mean_classes}`);
  console.log(`  smoothdev: mean=${w.smoothdev_mean.toFixed(2)} std=${w.smoothdev_std.toFixed(2)}`);
  console.log(`  s/x: mean=${w.s_over_x_mean.toFixed(6)} std=${w.s_over_x_std.toExponential(4)}`);
}
console.log("smooth_points:");
for (const p of smoothPoints) {
  console.log(`  x=${p.x} S/x=${p.s_over_x.toFixed(6)} gap=${p.s_gap.toExponential(3)} | smooth/x=${p.smooth_over_x.toFixed(6)} gap=${p.smooth_gap.toExponential(3)} | ratio=${p.gap_ratio_abs_s_over_smooth.toFixed(1)} | roundoff=${p.roundoff.toFixed(1)} predStd=${p.pred_std.toFixed(1)}`);
}
console.log("per_d_decomp:");
for (const p of perDDecomps) {
  console.log(`  x=${p.x} identity_ok=${p.identity_ok} sum=${p.sum_delta.toFixed(2)} sumsq=${p.sumsq_delta.toFixed(1)} varModel=${p.var_model.toFixed(1)} sumsq/vm=${p.sumsq_over_varmodel.toFixed(4)} sumabs=${p.sumabs_delta.toFixed(1)}`);
  if (p.top_deltas) console.log("    top_deltas:", JSON.stringify(p.top_deltas));
}
console.log("window_sumsq:", JSON.stringify(winSumsq));
console.log("accumulated:");
for (const a of accumulated) {
  console.log(`  m=${a.m} N6=${a.N6} smoothAcc=${a.smoothAcc} smoothGap=${a.smooth_gap.toFixed(1)} n6Gap=${a.n6_gap.toFixed(1)} ratio=${a.gap_ratio_abs.toFixed(1)}`);
}
if (gapScan.length) console.log("hist_gap_scan:", JSON.stringify(gapScan));
