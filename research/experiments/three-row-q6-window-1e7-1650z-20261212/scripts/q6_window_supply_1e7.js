#!/usr/bin/env node
// q6_window_supply.js — 3×m・q=6 テンプレート供給の (Y,d) 窓計数による厳密計算
//
// K2043 完全パラメータ化: d·e = Y²+4・X=(e−d)/2・V=(e+d)/2・U=X+Y・W=X−Y
//   （Y 側ソート済み U ≥ V ≥ W ≥ 1・窓下限 L(d) = d+√(2d²+2d−4) が W ≥ 1 を保証）
// K2052 verify_clip_kappa.py の数論機械（valid_classes = z²≡−4 mod 2d の剰余類）
// を Node.js に忠実移植。U ≤ X の全テンプレートを列挙し U-ヒストグラムから
//   S(x) = 2·#{テンプレート: U ≤ x}（順序対換算・K2207 と同じ規約）
//   N₆(m) = Σ_{x ≤ m−1} S(x)（出納替え恒等式）
// を全点で構築。計算量 O(X·polylog)（境界帯なし・r₂ 法の課題を解決）。
//
// 検証: K2207 出版値（S 8点・N₆ 12点）+ K2052 出版値（N₆c 11点・m ≤ 512000）。
//
// usage: node q6_window_supply.js <X> <out.json>

"use strict";
const fs = require("fs");

const X = parseInt(process.argv[2] || "10000000", 10);
const OUT = process.argv[3] || "output/q6_window_supply.json";
const SQ2 = Math.sqrt(2);

// ---------- 数論機械（K2052 verify_clip_kappa.py の忠実移植） ----------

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

function invMod(a, m) { // 拡張ユークリッド（gcd(a,m)=1）
  let [old_r, r] = [a % m, m];
  let [old_s, s] = [1, 0];
  while (r !== 0) {
    const q = Math.floor(old_r / r);
    [old_r, r] = [r, old_r - q * r];
    [old_s, s] = [s, old_s - q * s];
  }
  return ((old_s % m) + m) % m;
}

function sqrtModP(a, p) { // Tonelli–Shanks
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

function rootsPP(p, a, s1) { // z² ≡ −4 (mod p^a)・Hensel
  const r0 = 2 * s1 % p;
  let roots = [r0, p - r0];
  let pk = p;
  for (let k = 1; k < a; k++) {
    const pk1 = pk * p;
    const nw = [];
    for (const x of roots) {
      const f = Math.floor((x * x + 4) / pk);
      // JS の % は負になり得る（Python と異なる）→ 非負に正規化
      const t = ((-f * invMod(2 * x % p, p)) % p + p) % p;
      nw.push(((x + t * pk) % pk1 + pk1) % pk1);
    }
    roots = nw;
    pk = pk1;
  }
  return roots;
}

function validClasses(d, spf, cache) { // z²≡−4 mod 2d の剰余類（K2052 と同一）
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

// ---------- 主計算: U-ヒストグラム ----------

const t0 = Date.now();
const spf = spfSieve(2 * Math.floor(X / 2) + 8);
const sqrtCache = new Map();
const hist = new Float64Array(X + 2); // hist[U] = Y側テンプレート数（U ≤ X）
let dWithClasses = 0, dNonEmpty = 0, templates = 0;

const dHi = Math.floor(X / 2) + 1;
for (let d = 1; d <= dHi; d++) {
  const disc = 2 * d * (X + d) - 4;
  if (disc < 0) continue;
  const lo = Math.ceil(Ld(d));
  const hi = Math.floor(Math.sqrt(disc) - d);
  if (hi < lo) continue;
  dNonEmpty++;
  const cls = validClasses(d, spf, sqrtCache);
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

// ---------- S(x)・N₆(m) の全点構築 ----------

const S = new Float64Array(X + 2);   // S[x] = 順序対供給（×2）
{
  let acc = 0;
  for (let x = 0; x <= X; x++) { acc += hist[x]; S[x] = 2 * acc; }
}
const N6 = new Float64Array(X + 3);  // N6[m] = Σ_{x=1}^{m−1} S(x)
{
  let acc = 0;
  for (let m = 1; m <= X + 1; m++) { acc += S[m - 1]; N6[m] = acc; }
}
const elapsedMain = Date.now() - t0;

// ---------- 検証（出版値との一致） ----------

const S_PUB = { 100: 48, 500: 232, 1000: 494, 5000: 2456, 10000: 4960, 50000: 24776, 100000: 49616, 300000: 148694, 1000000: 495760 };
const N6_PUB = {
  100: 2220, 500: 60124, 1000: 244258, 2000: 981852, 4000: 3948060, 8000: 15825794,
  16000: 63422400, 32000: 253616064, 64000: 1015316390, 128000: 4061496984,
  256000: 16251382932, 300001: 22312833456, 512000: 64998254000, 1000001: 247969292706,
};
const verification = { S: [], N6: [], allOk: true };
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
// 内部整合: N6[m] = 2·Σ_{U≤m−1} hist[U]·(m−U)（出納替えの独立確認・代表点）
{
  const reps = [1000, 50000, 300001, Math.min(512000, X + 1), Math.min(1000001, X + 1), X + 1];
  verification.identity = [];
  for (const m of reps) {
    if (m > X + 1) continue;
    let s2 = 0;
    for (let U = 3; U <= m - 1; U++) s2 += hist[U] * (m - U);
    const ok = 2 * s2 === N6[m];
    verification.identity.push({ m, direct: 2 * s2, prefix: N6[m], ok });
    if (!ok) verification.allOk = false;
  }
}

// ---------- 解析 ----------

function fit3(xs, ys) { // c0 + c1/t + c2/t² 最小二乗（t = x or m）
  const n = xs.length;
  let S0 = 0, S1 = 0, S2 = 0, S3 = 0, S4 = 0, T0 = 0, T1 = 0, T2 = 0;
  for (let i = 0; i < n; i++) {
    const t = 1 / xs[i], y = ys[i];
    S0 += 1; S1 += t; S2 += t * t; S3 += t * t * t; S4 += t * t * t * t;
    T0 += y; T1 += y * t; T2 += y * t * t;
  }
  // 3x3 正規方程式（Cramer）
  const a = [[S0, S1, S2], [S1, S2, S3], [S2, S3, S4]];
  const b = [T0, T1, T2];
  function det3(m) { return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]); }
  const D = det3(a);
  const c = [];
  for (let j = 0; j < 3; j++) {
    const am = a.map((row, i) => row.map((v, k) => (k === j ? b[i] : v)));
    c.push(det3(am) / D);
  }
  return { c0: c[0], c1: c[1], c2: c[2] };
}

const C_STAR = 5 * SQ2 / (4 * Math.PI) * Math.asinh(1);   // K2052 閉形式予想
const C6_CONJ = C_STAR / 2;
const results = {
  X, elapsed_ms: elapsedMain,
  d_nonempty: dNonEmpty, d_with_classes: dWithClasses, templates_y_side: templates,
  verification,
  constants: { c_star_conj: C_STAR, c6_conj: C6_CONJ, delta1_m4_target: 4000 * C_STAR },
};

// S(x)/x の窓別揺れ（振幅減衰の測定）
const windows = [];
const winDefs = X >= 10000000
  ? [[1000000, 2000000], [2000000, 4000000], [4000000, 8000000], [8000000, 10000000],
     [90000, 100000], [900000, 1000000], [9000000, 10000000]]
  : X >= 1000000
  ? [[100000, 200000], [200000, 400000], [400000, 800000], [800000, 1000000],
     [90000, 100000], [900000, 1000000]]
  : [[Math.floor(X * 0.1), Math.floor(X * 0.2)], [Math.floor(X * 0.3), Math.floor(X * 0.4)]];
for (const [w1, w2] of winDefs) {
  let mn = Infinity, mx = -Infinity, sum = 0, n = 0;
  let hmx = 0, harg = -1;
  for (let x = w1; x <= w2; x++) {
    const v = S[x] / x;
    if (v < mn) mn = v;
    if (v > mx) mx = v;
    sum += v; n++;
    if (hist[x] > hmx) { hmx = hist[x]; harg = x; }
  }
  windows.push({ w1, w2, min: mn, max: mx, mean: sum / n, amp: mx - mn, hist_max: hmx, hist_argmax: harg });
}
results.windows = windows;
// 減衰指数: 同相対幅窓 [0.9·10⁵,10⁵] vs [0.9·10⁶,10⁶] → γ = -log10(amp2/amp1)
if (X >= 1000000) {
  const a1 = windows[4].amp, a2 = windows[5].amp;
  results.amp_decay = {
    amp_1e5: a1, amp_1e6: a2,
    ratio: a2 / a1,
    gamma_measured: -Math.log10(a2 / a1),
    gamma_half_predicted: 0.5,
  };
}
// 新デケード対: [0.9·10⁶,10⁶] vs [0.9·10⁷,10⁷]
if (X >= 10000000) {
  const a1 = windows[5].amp, a2 = windows[6].amp;
  results.amp_decay_1e6_to_1e7 = {
    amp_1e6: a1, amp_1e7: a2,
    ratio: a2 / a1,
    gamma_measured: -Math.log10(a2 / a1),
    gamma_half_predicted: 0.5,
  };
}

// N₆/m²・δ₁·m⁴ のサンプル表
const sampleM = [10000, 100000, 200000, 300001, 400000, 512000, 512001, 640000, 800000, 1000001,
  2000000, 3000000, 4000000, 5000000, 6400000, 8000000, 10000000, 10000001]
  .filter(m => m <= X + 1);
results.n6_table = sampleM.map(m => {
  const r = N6[m] / (m * m);
  const d1 = N6[m] * Math.pow(20 / (m * (m - 1)), 3);
  return { m, N6: N6[m], n6_over_m2: r, delta1_m4: d1 * m * m * m * m };
});

// フィット（m ≥ 3×10⁵）
{
  const xs = [], ys = [];
  for (let m = 300000; m <= X + 1; m += Math.max(1, Math.floor((X + 1 - 300000) / 40))) {
    xs.push(m); ys.push(N6[m] / (m * m));
  }
  const f = fit3(xs, ys);
  const sxs = [], sys = [];
  for (let x = 300000; x <= X; x += Math.max(1, Math.floor((X - 300000) / 40))) {
    sxs.push(x); sys.push(S[x] / x);
  }
  const fs = fit3(sxs, sys);
  results.fits = {
    C6_fit: f.c0, C6_fit_c1: f.c1, C6_fit_c2: f.c2,
    C6_gap: f.c0 - C6_CONJ,
    c_star_fit: fs.c0, c_star_gap: fs.c0 - C_STAR,
  };
}

// Cesàro 整合（補題 C の数値確認）
results.cesaro = sampleM.slice(-4).map(m => ({
  m,
  diff: N6[m] / (m * m) - S[m - 1] / (2 * (m - 1)),
}));

// dip 構造: N₆/m² の局所 min/max（10⁵..10⁶）
{
  let mn = Infinity, mnAt = -1, mx = -Infinity, mxAt = -1;
  for (let m = 100000; m <= X + 1; m++) {
    const v = N6[m] / (m * m);
    if (v < mn) { mn = v; mnAt = m; }
    if (v > mx) { mx = v; mxAt = m; }
  }
  results.n6_range_1e5_to_X = { min: mn, minAt: mnAt, max: mx, maxAt: mxAt };
}

// 揺れ減衰のRMS解析（ダイアディック窓・窓平均中心の対数フィット）
{
  const dyads = [];
  const edges = X >= 10000000
    ? [100000, 200000, 400000, 800000, 1000000, 2000000, 4000000, 8000000, 10000000]
    : [100000, 200000, 400000, 800000, 1000000];
  for (let i = 0; i < edges.length - 1; i++) {
    const [w1, w2] = [edges[i], edges[i + 1]];
    let sum = 0, n = 0;
    for (let x = w1; x <= w2; x++) { sum += S[x] / x; n++; }
    const mean = sum / n;
    let ss = 0;
    for (let x = w1; x <= w2; x++) { const d0 = S[x] / x - mean; ss += d0 * d0; }
    const ctr = Math.sqrt(w1 * w2);
    dyads.push({ w1, w2, center: ctr, std: Math.sqrt(ss / n) });
  }
  results.dyadic_std = dyads;
  // 減衰指数フィット: log(std) = a − γ·log(center)（真のダイアディック窓のみ・幅が異なる窓は除外）
  let sx = 0, sy = 0, sxx = 0, sxy = 0;
  const dyadIdx = X >= 10000000 ? [0, 1, 2, 4, 5, 6] : [0, 1, 2]; // [8e5,1e6]・[8e6,1e7] を除外
  const pts = dyadIdx.map(i => [Math.log(dyads[i].center), Math.log(dyads[i].std)]);
  for (const [lx, ly] of pts) { sx += lx; sy += ly; sxx += lx * lx; sxy += lx * ly; }
  const nP = pts.length;
  const slope = (nP * sxy - sx * sy) / (nP * sxx - sx * sx);
  results.std_decay_exponent = -slope; // std ~ center^{-γ}
}
// 大ジャンプ（Pell 族構造の手がかり）: [1e5, 1e6] の hist 上位10
{
  const jumps = [];
  for (let x = 100000; x <= X; x++) {
    if (hist[x] >= 16) jumps.push({ x, h: hist[x], s_over_x: S[x] / x });
  }
  jumps.sort((a, b) => b.h - a.h || b.x - a.x);
  results.top_jumps = jumps.slice(0, 12);
  results.top_jumps_count_ge16 = jumps.length;
}
// S(x)/x の正確な値
results.s_points = [100000, 200000, 300000, 500000, 512000, 640000, 800000, 1000000,
  2000000, 5000000, 10000000]
  .filter(x => x <= X).map(x => ({ x, S: S[x], s_over_x: S[x] / x }));

fs.writeFileSync(OUT, JSON.stringify(results, null, 1));
console.log("X =", X, "elapsed_ms =", elapsedMain);
console.log("templates(y-side) =", templates, " d_nonempty =", dNonEmpty, " d_with_classes =", dWithClasses);
console.log("verification allOk =", verification.allOk);
for (const v of verification.S) if (!v.ok) console.log("  S FAIL", v);
for (const v of verification.N6) if (!v.ok) console.log("  N6 FAIL", v);
for (const v of verification.identity) if (!v.ok) console.log("  ID FAIL", v);
if (X >= 1000000) {
  console.log("windows:");
  for (const w of windows) console.log("  [" + w.w1 + "," + w.w2 + "] min=" + w.min.toFixed(6) + " max=" + w.max.toFixed(6) + " mean=" + w.mean.toFixed(6) + " amp=" + w.amp.toExponential(4) + " histMax=" + w.hist_max + "@" + w.hist_argmax);
  console.log("amp decay:", JSON.stringify(results.amp_decay));
  if (results.amp_decay_1e6_to_1e7) console.log("amp decay 1e6->1e7:", JSON.stringify(results.amp_decay_1e6_to_1e7));
}
console.log("n6_table:");
for (const r of results.n6_table) console.log("  m=" + r.m, "N6=" + r.N6, "ratio=" + r.n6_over_m2.toFixed(6), "d1m4=" + r.delta1_m4.toFixed(2));
console.log("fits:", JSON.stringify(results.fits));
console.log("cesaro:", JSON.stringify(results.cesaro));
console.log("n6 range:", JSON.stringify(results.n6_range_1e5_to_X));
console.log("dyadic std:", JSON.stringify(results.dyadic_std));
console.log("std decay exponent:", results.std_decay_exponent);
console.log("s_points:", JSON.stringify(results.s_points));
console.log("top_jumps:", JSON.stringify(results.top_jumps));
