#!/usr/bin/env node
// q6_covar.js — K2213次課題①: Roundoff d間共分散の機構解明
//
// 目的: K2213の観測「E[Σδ_d²] ≈ 0.7·Var_model なのに Var(Σδ_d) ≈ 0.06-0.10·Var_model」
// （一見 d間負相関 ≈ −0.6·Var_model）の正体を、δ_d の厳密構造で切り分ける。
//
// 構造補題（紙証明・READMEに記載）: 各 d について
//   δ_d(x) = G_d(⌊A(d,x)⌋) + c_d − ρ(2d)·{A(d,x)}/(2d),
//   G_d(h) = Σ_{z₀∈roots(2d)} [⌊(h−z₀)/(2d)⌋ − h/(2d)]  （hについて周期 2d・有界）
//   A(d,x) = √(2d(x+d)−4) − d,  c_d は x 非依存。
// よって δ_d の x 方向の局所周期は P_d(x) = 2d/A'(d,x) = 2√(2d(x+d)−4)。
// 窓幅 W のとき P_d ≫ W の成分は窓内で凍結（窓平均には寄与するが窓分散にはほぼ寄与しない）。
//
// この帰結として「d間負相関」のかなりの部分が 凍結成分の(平均²)と 窓分散 の分離で説明される可能性を
// 検証する: per-d 窓分散・バンド共分散行列・関連ペア(d,2d)/(d,3d)/(d,d+1)共分散・ジャンプ数を測定する。
//
// usage: node q6_covar.js <out.json>
'use strict';
const fs = require('fs');
const OUT = process.argv[2] || 'output/q6_covar.json';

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
const S_PUB = { 100: 48, 500: 232, 1000: 494, 5000: 2456, 10000: 4960, 50000: 24776, 100000: 49616, 300000: 148694, 1000000: 495760 };
let pinsOk = true;
const pinResults = [];
for (const [k, v] of Object.entries(S_PUB)) {
  const x = parseInt(k, 10);
  const ok = S[x] === v;
  pinResults.push({ x, expected: v, got: S[x], ok });
  if (!ok) pinsOk = false;
}
console.log('S pins allOk =', pinsOk, JSON.stringify(pinResults.filter(p => !p.ok)));
const t2 = Date.now();

// ---------- per-d 機械 ----------
const LO = new Int32Array(RMAX + 2);
for (let d = 1; d <= Math.floor(X / 2) + 1; d++) LO[d] = Math.ceil(Ld(d));

function dTopOf(x) {
  let top = 0;
  for (let d = 1; d <= Math.min(RMAX, Math.floor(x / 2) + 1); d++) {
    const A = Math.sqrt(2 * d * (x + d) - 4) - d;
    if (A >= Ld(d)) top = d;
  }
  return top;
}

// δ_d ベクトルと smooth を同時計算。out[d] = δ_d(x)。戻り値: {sum, smooth}
function deltaVec(x, dTop, out) {
  let sum = 0, smooth = 0, varModel = 0;
  for (let d = 1; d <= dTop; d++) {
    const r = rho[d];
    if (r === 0) { out[d] = 0; continue; }
    const disc = 2 * d * (x + d) - 4;
    if (disc < 0) { out[d] = 0; continue; }
    const A = Math.sqrt(disc) - d;
    const L = Ld(d);
    if (A < L) { out[d] = 0; continue; }
    const hi = Math.floor(A);
    const lo = LO[d];
    const mu = (A - L) / (2 * d);
    let delta = -r * mu;
    if (hi >= lo) {
      for (let i = rootOff[d]; i < rootOff[d] + r; i++) {
        const z0 = ROOTS[i];
        const first = z0 + 2 * d * Math.ceil((lo - z0) / (2 * d));
        if (first <= hi) delta += Math.floor((hi - first) / (2 * d)) + 1;
      }
    }
    out[d] = delta;
    sum += delta;
    smooth += r * mu;
    const phi = mu - Math.floor(mu);
    varModel += r * phi * (1 - phi);
  }
  return { sum, smooth, varModel };
}

// ---------- バンド定義（√2 刻みの幾何バンド） ----------
const bandEdges = [];
for (let k = 0; k <= 36; k++) {
  const e = Math.round(Math.pow(2, k / 2));
  if (bandEdges.length === 0 || e > bandEdges[bandEdges.length - 1]) bandEdges.push(e);
}
const NB = bandEdges.length - 1; // band k: (bandEdges[k], bandEdges[k+1]]
function bandOf(d) {
  // binary search
  let lo = 0, hi = bandEdges.length - 1;
  while (lo < hi - 1) { const mid = (lo + hi) >> 1; if (d > bandEdges[mid]) lo = mid; else hi = mid; }
  return lo;
}

// ---------- 窓解析 ----------
function analyzeWindow(w1, w2, step, opts) {
  const doFine = opts && opts.fine;
  const fineD = doFine ? 1024 : 0;
  const fineEvery = doFine ? 4 : 1;
  const dTop = dTopOf(w2);
  const nD = dTop;
  const sum1 = new Float64Array(nD + 1);
  const sum2 = new Float64Array(nD + 1);
  const bandS = new Float64Array(NB);
  const bandSumAcc = new Float64Array(NB); // Σ_x B_k（平均用）
  const bandAcc = []; for (let k = 0; k < NB; k++) bandAcc.push(new Float64Array(NB));
  // 関連ペア共分散: (d,2d),(d,3d),(d,4d),(d,d+1)
  const pairAcc = { x2: [0, 0, 0, 0], x3: [0, 0, 0, 0], x4: [0, 0, 0, 0], adj: [0, 0, 0, 0] }; // Σδδ', Σδ, Σδ', n
  const fineAcc = doFine ? new Float64Array((fineD + 1) * (fineD + 1)) : null;
  const fineSum1 = doFine ? new Float64Array(fineD + 1) : null;
  let fineTotAcc = 0, fineTotSqAcc = 0;
  const ro = [];
  const vmSeries = [];
  const out = new Float64Array(nD + 1);
  let n = 0, nFine = 0, identityMaxErr = 0;
  for (let x = w1; x <= w2; x += step) {
    const { sum, smooth, varModel } = deltaVec(x, dTop, out);
    const roTable = S[x] / 2 - smooth;
    const err = Math.abs(sum - roTable);
    if (err > identityMaxErr) identityMaxErr = err;
    ro.push(sum);
    vmSeries.push(varModel);
    for (let d = 1; d <= nD; d++) { const v = out[d]; sum1[d] += v; sum2[d] += v * v; }
    bandS.fill(0);
    for (let d = 1; d <= nD; d++) { if (out[d] !== 0) bandS[bandOf(d)] += out[d]; }
    for (let k = 0; k < NB; k++) {
      bandSumAcc[k] += bandS[k];
      if (bandS[k] === 0) continue;
      const row = bandAcc[k];
      for (let l = 0; l < NB; l++) row[l] += bandS[k] * bandS[l];
    }
    // 関連ペア（d ≤ nD/4 で 2d,3d,4d が活性帯内）
    for (const [key, mult] of [['x2', 2], ['x3', 3], ['x4', 4]]) {
      let sdd = 0, sd = 0, sd2 = 0, cnt = 0;
      const lim = Math.floor(nD / mult);
      for (let d = 1; d <= lim; d++) {
        const a = out[d], b = out[d * mult];
        if (a === 0 && b === 0) continue;
        sdd += a * b; sd += a; sd2 += b; cnt++;
      }
      pairAcc[key][0] += sdd; pairAcc[key][1] += sd; pairAcc[key][2] += sd2; pairAcc[key][3] += cnt;
    }
    {
      let sdd = 0, sd = 0, sd2 = 0, cnt = 0;
      for (let d = 1; d < nD; d++) {
        const a = out[d], b = out[d + 1];
        if (a === 0 && b === 0) continue;
        sdd += a * b; sd += a; sd2 += b; cnt++;
      }
      pairAcc.adj[0] += sdd; pairAcc.adj[1] += sd; pairAcc.adj[2] += sd2; pairAcc.adj[3] += cnt;
    }
    if (doFine && (n % fineEvery === 0)) {
      const fd = Math.min(fineD, nD);
      let fs = 0;
      for (let i = 1; i <= fd; i++) {
        const vi = out[i];
        fineSum1[i] += vi;
        fs += vi;
        if (vi === 0) continue;
        const base = i * (fineD + 1);
        for (let j = 1; j <= fd; j++) fineAcc[base + j] += vi * out[j];
      }
      fineTotAcc += fs; fineTotSqAcc += fs * fs;
      nFine++;
    }
    n++;
  }
  // per-d 統計
  const perDVar = new Float64Array(nD + 1);
  const perDMean = new Float64Array(nD + 1);
  let sumVarD = 0, sumE2D = 0;
  for (let d = 1; d <= nD; d++) {
    const m = sum1[d] / n;
    perDMean[d] = m;
    const v = sum2[d] / n - m * m;
    perDVar[d] = v;
    sumVarD += v;
    sumE2D += sum2[d] / n;
  }
  // Roundoff 統計
  const roMean = ro.reduce((a, b) => a + b, 0) / n;
  let roVar = 0; for (const v of ro) roVar += (v - roMean) * (v - roMean);
  roVar /= n;
  // 自己相関
  const ac = [];
  for (let lag = 1; lag <= Math.min(60, Math.floor(n / 4)); lag++) {
    let s = 0;
    for (let i = lag; i < n; i++) s += (ro[i] - roMean) * (ro[i - lag] - roMean);
    ac.push({ lag_steps: lag, lag_x: lag * step, autocorr: s / (n * roVar) });
  }
  // バンド共分散: cov[k][l] = E[B_k B_l] − E[B_k]E[B_l]
  const bandMean = new Float64Array(NB);
  const cov = []; for (let k = 0; k < NB; k++) cov.push(new Float64Array(NB));
  for (let k = 0; k < NB; k++) bandMean[k] = bandSumAcc[k] / n;
  for (let k = 0; k < NB; k++) for (let l = 0; l < NB; l++) cov[k][l] = bandAcc[k][l] / n - bandMean[k] * bandMean[l];
  // 関連ペア共分散
  const pairCov = {};
  for (const key of ['x2', 'x3', 'x4', 'adj']) {
    const [sdd, sd, sd2, cnt] = pairAcc[key];
    const np = cnt / n; // 1試行あたりのペア数
    pairCov[key] = {
      pairs_per_sample: np,
      cov_mean_per_pair: sdd / cnt - (sd / cnt) * (sd2 / cnt),
    };
  }
  return { ro, roMean, roVar, ac, perDMean, perDVar, sumVarD, sumE2D, n, dTop, identityMaxErr, cov, bandMean, pairCov, fineAcc, fineSum1, nFine, vmSeries, nD, bandSumAcc, fineTotAcc, fineTotSqAcc };
}

// ---------- ジャンプ数とバンド集計 ----------
function bandTable(w1, w2, aw) {
  const xc = Math.floor((w1 + w2) / 2);
  const W = w2 - w1;
  const dTop = aw.dTop;
  const n = aw.n;
  const bands = [];
  for (let k = 0; k < NB; k++) {
    const d1 = bandEdges[k], d2 = bandEdges[k + 1];
    let sumRho = 0, sumModel = 0, sumE2 = 0, sumVar = 0, sumJ = 0, sumMeanSq = 0, nFrozen = 0, nAct = 0, sumPInv2 = 0;
    for (let d = Math.max(1, d1); d <= Math.min(d2, dTop); d++) {
      const r = rho[d];
      if (r === 0) continue;
      const disc = 2 * d * (xc + d) - 4;
      if (disc < 0) continue;
      const A = Math.sqrt(disc) - d;
      const L = Ld(d);
      if (A < L) continue;
      nAct++;
      const mu = (A - L) / (2 * d);
      const phi = mu - Math.floor(mu);
      sumRho += r;
      sumModel += r * phi * (1 - phi);
      sumE2 += aw.perDMean[d] * aw.perDMean[d] + aw.perDVar[d]; // E[δ²] = mean² + var
      sumVar += aw.perDVar[d];
      sumMeanSq += aw.perDMean[d] * aw.perDMean[d];
      // ジャンプ数: N(w2) − N(w1)
      const hi1 = Math.floor(Math.sqrt(2 * d * (w1 + d) - 4) - d);
      const hi2 = Math.floor(Math.sqrt(2 * d * (w2 + d) - 4) - d);
      const lo = LO[d];
      let J = 0;
      if (hi2 >= lo) {
        for (let i = rootOff[d]; i < rootOff[d] + r; i++) {
          const z0 = ROOTS[i];
          const first = z0 + 2 * d * Math.ceil((lo - z0) / (2 * d));
          let N2 = first <= hi2 ? Math.floor((hi2 - first) / (2 * d)) + 1 : 0;
          let N1 = first <= hi1 ? Math.floor((hi1 - first) / (2 * d)) + 1 : 0;
          J += N2 - N1;
        }
      }
      sumJ += J;
      const P = 2 * Math.sqrt(Math.max(1, 2 * d * (xc + d) - 4));
      if (P > W) nFrozen++;
      sumPInv2 += (W / P) * (W / P);
    }
    bands.push({ d_lo: d1, d_hi: d2, n_active: nAct, sum_rho: sumRho, sum_model: sumModel, sum_rho_over_12: sumRho / 12, sum_E2: sumE2, sum_mean_sq: sumMeanSq, sum_var_window: sumVar, sum_J: sumJ, n_frozen_P_gt_W: nFrozen, sum_W_over_P_sq: sumPInv2 });
  }
  return bands;
}

// ---------- メイン実行 ----------
console.log('rho pass done', Date.now() - t0, 'ms; hist pass', Date.now() - t1, 'ms');
const t3 = Date.now();
const winMain = analyzeWindow(900000, 1000000, 83, { fine: true });
console.log('main window done', Date.now() - t3, 'ms; n =', winMain.n, 'identityMaxErr =', winMain.identityMaxErr);
const t4 = Date.now();
const winB = analyzeWindow(90000, 100000, 5, { fine: false });
console.log('window B done', Date.now() - t4, 'ms; n =', winB.n, 'identityMaxErr =', winB.identityMaxErr);

// fine 行列の事後処理（メイン窓のみ）
const fineD = 1024;
const fineStats = (function () {
  const nF = winMain.nFine;
  const D1 = fineD + 1;
  const covIJ = [];
  let diagSum = 0;
  const meanI = new Float64Array(D1);
  for (let i = 1; i <= fineD; i++) meanI[i] = winMain.fineSum1[i] / nF;
  for (let i = 1; i <= fineD; i++) diagSum += winMain.fineAcc[i * D1 + i] / nF - meanI[i] * meanI[i];
  // 上位ペア
  const pairs = [];
  for (let i = 1; i <= fineD; i++) {
    for (let j = i + 1; j <= fineD; j++) {
      const c = winMain.fineAcc[i * D1 + j] / nF - meanI[i] * meanI[j];
      if (c !== 0) pairs.push({ i, j, cov: c });
    }
  }
  pairs.sort((a, b) => Math.abs(b.cov) - Math.abs(a.cov));
  // cross 総和（i≠j、両方向）
  let crossSum = 0;
  for (let i = 1; i <= fineD; i++) {
    let rowSum = 0;
    for (let j = 1; j <= fineD; j++) {
      if (j !== i) rowSum += winMain.fineAcc[i * D1 + j] / nF - meanI[i] * meanI[j];
    }
    crossSum += rowSum;
  }
  const totMean = winMain.fineTotAcc / nF;
  const totVar = winMain.fineTotSqAcc / nF - totMean * totMean;
  return { n_fine_samples: nF, diag_sum_var: diagSum, cross_sum_cov: crossSum, var_of_fine_total: totVar, top_pairs: pairs.slice(0, 40) };
})();

// バンド共分散の集計
function bandCovSummary(aw) {
  let diag = 0, cross = 0, total = 0;
  for (let k = 0; k < NB; k++) {
    diag += aw.cov[k][k];
    for (let l = 0; l < NB; l++) { total += aw.cov[k][l]; if (l !== k) cross += aw.cov[k][l]; }
  }
  return { diag, cross, total };
}
const bcMain = bandCovSummary(winMain);
const bcB = bandCovSummary(winB);

const bandsMain = bandTable(900000, 1000000, winMain);
const bandsB = bandTable(90000, 100000, winB);

// vm 平均
function meanVm(aw) { let s = 0; for (const v of aw.vmSeries) s += v; return s / aw.vmSeries.length; }

const results = {
  meta: { X, generated_by: 'q6_covar.js', note: 'K2213次課題①: d間共分散の機構解明。構造補題: δ_d(x)=G_d(⌊A(d,x)⌋)+c_d−ρ{A}/(2d), P_d=2√(2d(x+d)−4)', elapsed_ms: Date.now() - t0 },
  s_pins_ok: pinsOk,
  rootTotal,
  window_main: {
    w1: 900000, w2: 1000000, step: 83, n: winMain.n, dTop: winMain.dTop,
    identity_max_err: winMain.identityMaxErr,
    roundoff_mean: winMain.roMean, roundoff_var: winMain.roVar, roundoff_std: Math.sqrt(winMain.roVar),
    var_model_mean: meanVm(winMain),
    sum_per_d_window_var: winMain.sumVarD,
    sum_per_d_E2: winMain.sumE2D,
    band_cov: { diag: bcMain.diag, cross: bcMain.cross, total: bcMain.total },
    autocorr: winMain.ac,
    pair_cov: winMain.pairCov,
    bands: bandsMain,
    band_cov_matrix: winMain.cov.map(r => Array.from(r)),
    band_means: Array.from(winMain.bandMean),
    fine: fineStats,
  },
  window_b: {
    w1: 90000, w2: 100000, step: 5, n: winB.n, dTop: winB.dTop,
    identity_max_err: winB.identityMaxErr,
    roundoff_mean: winB.roMean, roundoff_var: winB.roVar, roundoff_std: Math.sqrt(winB.roVar),
    var_model_mean: meanVm(winB),
    sum_per_d_window_var: winB.sumVarD,
    sum_per_d_E2: winB.sumE2D,
    band_cov: { diag: bcB.diag, cross: bcB.cross, total: bcB.total },
    autocorr: winB.ac,
    pair_cov: winB.pairCov,
    bands: bandsB,
  },
};
fs.writeFileSync(OUT, JSON.stringify(results, null, 1));
// コンソール要約
for (const [name, w, bc] of [['main [9e5,1e6] step83', winMain, bcMain], ['B [9e4,1e5] step5', winB, bcB]]) {
  console.log(`\n=== ${name} ===`);
  console.log(`n=${w.n} dTop=${w.dTop} identityMaxErr=${w.identityMaxErr.toExponential(2)}`);
  console.log(`Roundoff: mean=${w.roMean.toFixed(2)} std=${Math.sqrt(w.roVar).toFixed(3)} var=${w.roVar.toFixed(1)}`);
  console.log(`Var_model mean=${meanVm(w).toFixed(1)}  obs/pred=${(Math.sqrt(w.roVar)/Math.sqrt(meanVm(w))).toFixed(3)}`);
  console.log(`Σ_d Var_window(δ_d)=${w.sumVarD.toFixed(1)}  Σ_d E[δ_d²]=${w.sumE2D.toFixed(1)}`);
  console.log(`band cov: diag=${bc.diag.toFixed(1)} cross=${bc.cross.toFixed(1)} total(=Var(Σδ))=${bc.total.toFixed(1)}`);
  console.log(`pair cov per pair: (d,2d)=${w.pairCov.x2.cov_mean_per_pair.toExponential(4)} (d,3d)=${w.pairCov.x3.cov_mean_per_pair.toExponential(4)} (d,4d)=${w.pairCov.x4.cov_mean_per_pair.toExponential(4)} (d,d+1)=${w.pairCov.adj.cov_mean_per_pair.toExponential(4)}`);
}
console.log('\nmain fine (d<=1024): diagSumVar=' + fineStats.diag_sum_var.toFixed(1) + ' crossSumCov=' + fineStats.cross_sum_cov.toFixed(1) + ' var(fine total)=' + fineStats.var_of_fine_total.toFixed(1));
console.log('top fine pairs:', JSON.stringify(fineStats.top_pairs.slice(0, 8)));
console.log('\nmain bands (d_lo..d_hi | rho | model | E2 | meanSq | varWin | J | frozen):');
for (const b of bandsMain) console.log(`${b.d_lo}..${b.d_hi} | ${b.sum_rho} | ${b.sum_model.toFixed(1)} | ${b.sum_E2.toFixed(1)} | ${b.sum_mean_sq.toFixed(1)} | ${b.sum_var_window.toFixed(2)} | ${b.sum_J} | ${b.n_frozen_P_gt_W}/${b.n_active}`);
console.log('\nB bands:');
for (const b of bandsB) console.log(`${b.d_lo}..${b.d_hi} | ${b.sum_rho} | ${b.sum_model.toFixed(1)} | ${b.sum_E2.toFixed(1)} | ${b.sum_mean_sq.toFixed(1)} | ${b.sum_var_window.toFixed(2)} | ${b.sum_J} | ${b.n_frozen_P_gt_W}/${b.n_active}`);
console.log('\nautocorr main (lag_x, rho):', winMain.ac.filter((_, i) => i % 4 === 0).map(a => `${a.lag_x}:${a.autocorr.toFixed(2)}`).join(' '));
console.log('DONE total', Date.now() - t0, 'ms');
