#!/usr/bin/env node
// q6_disc.js — hist[U] 点過程の剛性解析（K2216 帰結6）
//
// 目的: hist 支持集合（アクティブ U）の剛性を測る:
//   1) 剰余類密度プロファイル U mod m（U ∈ [8e5, 1e6]）
//   2) 中心化自己相関 c(h)（U ∈ [9e5, 1e6]）
//   3) 変分図（Poisson 横切りと飽和の判定）
//   4) ギャップ分布・hist 値分布
// 前半は q6_covar.js と同じ hist 計算機（K2209 出版版と同一の数論機械）を
// 組み込み、外部入力なしで単独実行できる。
//
// usage: node q6_disc.js <out.json>
'use strict';
const fs = require('fs');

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
const X = 1000000;
const RMAX = 2200000;

// ---------- パス 1: ρ(2d) と根の保存（キットと同一） ----------
const t0 = Date.now();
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

// ---------- パス 2: U-ヒストグラムと S 表（キット主計算と同一） ----------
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
const S = new Float64Array(X + 2);
{
  let acc = 0;
  for (let x = 0; x <= X; x++) { acc += hist[x]; S[x] = 2 * acc; }
}

// ---------- ここから: 点過程の剛性解析（q6_disc） ----------
const OUT2 = process.argv[2] || 'output/q6_disc.json';
const t0d = Date.now();

// 1) 剰余類密度プロファイル U mod m（U ∈ [8e5, 1e6]）
const mods = [2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30, 36, 48, 60, 84, 120, 210];
const residueProfiles = {};
{
  const lo = 800000, hi = 1000000;
  const nU = hi - lo + 1;
  for (const m of mods) {
    const cnt = new Array(m).fill(0);
    for (let U = lo; U <= hi; U++) cnt[U % m] += hist[U];
    const tot = cnt.reduce((a, b) => a + b, 0);
    residueProfiles[m] = cnt.map((c, r) => ({ r, count: c, density_ratio: (c / tot) * m }));
  }
}

// 2) 中心化自己相関 c(h)（U ∈ [9e5, 1e6]）
const acCentered = [];
{
  const lo = 900000, hi = 1000000;
  let lamSum = 0, n = hi - lo + 1;
  for (let U = lo; U <= hi; U++) lamSum += hist[U];
  const lam = lamSum / n;
  let varSum = 0;
  for (let U = lo; U <= hi; U++) varSum += (hist[U] - lam) * (hist[U] - lam);
  for (let h = 1; h <= 96; h++) {
    let s = 0;
    for (let U = lo; U + h <= hi; U++) s += (hist[U] - lam) * (hist[U + h] - lam);
    acCentered.push({ h, c_h: s / varSum });
  }
}

// 3) 変分図 V(w)（D = 累積偏差、窓内平均密度で引く）
const variogram = [];
{
  const lo = 850000, hi = 1000000;
  let lamSum = 0, n = hi - lo + 1;
  for (let U = lo; U <= hi; U++) lamSum += hist[U];
  const lam = lamSum / n;
  const D = new Float64Array(hi - lo + 2);
  for (let i = 1; i <= hi - lo + 1; i++) D[i] = D[i - 1] + (hist[lo + i - 1] - lam);
  const ws = [1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 40, 60, 80, 120, 200, 300, 500, 800, 1200, 2000, 3000, 5000, 8000, 12000, 20000, 30000, 50000, 80000];
  for (const w of ws) {
    let s = 0, c = 0;
    for (let i = 0; i + w <= hi - lo + 1; i += 7) { const v = D[i + w] - D[i]; s += v * v; c++; }
    variogram.push({ w, V: s / c, poisson_V: lam * w, ratio: (s / c) / (lam * w) });
  }
}

// 4) ギャップ分布（テンプレートあり U の間隔、[9e5, 1e6]）
const gapHist = {};
{
  const lo = 900000, hi = 1000000;
  let prev = -1;
  const dist = new Map();
  for (let U = lo; U <= hi; U++) {
    if (hist[U] > 0) {
      if (prev >= 0) { const g = U - prev; dist.set(g, (dist.get(g) || 0) + 1); }
      prev = U;
    }
  }
  const tot = [...dist.values()].reduce((a, b) => a + b, 0);
  const entries = [...dist.entries()].sort((a, b) => b[1] - a[1]);
  gapHist.total_gaps = tot;
  gapHist.top = entries.slice(0, 20).map(([g, c]) => ({ gap: g, count: c, frac: c / tot }));
  let cum = 0, med = 0;
  for (const [g, c] of entries.sort((a, b) => a[0] - b[0])) { cum += c; if (cum >= tot / 2) { med = g; break; } }
  gapHist.median_gap = med;
}

// 5) hist[U] 値の分布（[9e5,1e6]）
const histValueDist = {};
{
  const lo = 900000, hi = 1000000;
  const dist = new Map();
  for (let U = lo; U <= hi; U++) dist.set(hist[U], (dist.get(hist[U]) || 0) + 1);
  histValueDist.entries = [...dist.entries()].sort((a, b) => a[0] - b[0]).map(([v, c]) => ({ v, count: c }));
}

const results2 = {
  meta: { X, generated_by: 'q6_disc.js', note: 'テンプレート点過程 U の剛性解析: 剰余類密度・中心化自己相関・変分図・ギャップ分布', elapsed_ms: Date.now() - t0d },
  residue_profiles: Object.fromEntries(Object.entries(residueProfiles).map(([m, v]) => [m, v])),
  autocorr_centered: acCentered,
  variogram,
  gap_hist: gapHist,
  hist_value_dist: histValueDist,
};
fs.writeFileSync(OUT2, JSON.stringify(results2, null, 1));
// コンソール要約
console.log('\n--- residue density ratios (m=6):', JSON.stringify(residueProfiles[6].map(x => x.density_ratio.toFixed(3))));
console.log('--- residue density ratios (m=4):', JSON.stringify(residueProfiles[4].map(x => x.density_ratio.toFixed(3))));
console.log('--- residue density ratios (m=12):', JSON.stringify(residueProfiles[12].map(x => x.density_ratio.toFixed(3))));
console.log('--- residue density ratios (m=24):', JSON.stringify(residueProfiles[24].map(x => x.density_ratio.toFixed(3))));
console.log('--- residue density ratios (m=60):', JSON.stringify(residueProfiles[60].map(x => x.density_ratio.toFixed(3))));
console.log('--- residue density ratios (m=210):', JSON.stringify(residueProfiles[210].map(x => x.density_ratio.toFixed(2))));
console.log('\ncenterd autocorr h=1..24:', acCentered.slice(0, 24).map(a => `${a.h}:${a.c_h.toFixed(3)}`).join(' '));
console.log('centerd autocorr h=25..48:', acCentered.slice(24, 48).map(a => `${a.h}:${a.c_h.toFixed(3)}`).join(' '));
console.log('\nvariogram (w, V, poissonV, ratio):');
for (const v of variogram) console.log(`  w=${v.w} V=${v.V.toFixed(2)} pois=${v.poisson_V.toFixed(2)} ratio=${v.ratio.toFixed(4)}`);
console.log('\ngap dist: median=' + gapHist.median_gap, 'top:', JSON.stringify(gapHist.top.slice(0, 10)));
console.log('hist value dist:', JSON.stringify(histValueDist.entries.slice(0, 8)));
console.log('DISC DONE', Date.now() - t0d, 'ms');
