#!/usr/bin/env node
// ar_xcheck.js — 2因子分解の残差起源診断: クラス対 (mod 8) × v₃ ペア (mod 3) の
// 交叉テーブルを測定し、ペア余剰 PE_h(w,w') のクラス対一様性を検査する。
// 2因子モデルは P(act,act | a,b,w,w') = ρ_a ρ_b R(w) R(w') PE_h(w,w') と仮定し、
// PE が (a,b) に依存しないことを暗黙に使う。依存があれば交叉項 = 残差の正体候補。
// usage: node ar_xcheck.js <X> <H> <out.json>
'use strict';
const fs = require('fs');
const X = parseInt(process.argv[2] || '10000000', 10);
const H = parseInt(process.argv[3] || '32', 10);
const OUT = process.argv[4] || 'output/xcheck.json';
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

// ---------- v₃ 配列（診断用） ----------
const VCAPD = 6;
const v3arr = new Uint8Array(X + 1);
for (let U = 1; U <= X; U++) {
  let m = U * U + 8, v = 0;
  while (v < 40 && m % 3 === 0) { m /= 3; v++; }
  v3arr[U] = v > VCAPD ? VCAPD : v;
}

// ---------- 単一 (mod8 クラス × v₃) 交叉表 ----------
// モデル仮定（シングル側）: act率(a,w) = (ρ_a/ρ)·R(w) — r₃(w) のクラス一様性
const singleX = [];
for (let a = 0; a < 8; a++) { for (let w = 0; w <= VCAPD; w++) singleX.push({ a, w, n: 0, act: 0 }); }
for (let U = 2; U <= X; U++) {
  const e = singleX[(U & 7) * (VCAPD + 1) + v3arr[U]];
  e.n++;
  if (C[U] > 0) e.act++;
}
const single3 = [];
for (let w = 0; w <= VCAPD; w++) single3.push({ w, n: 0, act: 0 });
for (const s of singleX) { single3[s.w].n += s.n; single3[s.w].act += s.act; }
const R0 = single3[0].act / single3[0].n;
for (const s of single3) { s.R = s.act > 0 ? s.act / s.n : null; s.r = s.R !== null ? s.R / R0 : null; }

// mod 8 クラス密度
const eligR8 = [0, 1, 3, 5, 7];
const rhoR8 = {}, cntR8 = {};
for (const a of eligR8) { rhoR8[a] = 0; cntR8[a] = 0; }
for (let U = 2; U <= X; U++) { const a8 = U & 7; cntR8[a8]++; if (C[U] > 0) rhoR8[a8]++; }
const rhoA = {};
for (const a of eligR8) rhoA[a] = rhoR8[a] / cntR8[a];

// ---------- クラス対 × v₃ペア 交叉テーブル ----------
// モデル仮定（ペア側）: act率(a,b,w,w') = (ρ_a/ρ)(ρ_b/ρ)·R(w)R(w')·Ω_h(w,w')
//   Ω_h は (a,b) に依存しない（2因子分解の中核仮定）。
// 検査: q = rate / [(ρ_a/ρ)(ρ_b/ρ)R(w)R(w')] の2元配置交互作用残差。
log(`xcheck: pairs h=1..${H}`);
const pairs = [];
for (let h = 1; h <= H; h++) {
  const hi = X - h;
  const cell = new Map();
  for (let U = 2; U <= hi; U++) {
    const a = U & 7, b = (U + h) & 7;
    const w = v3arr[U], w2 = v3arr[U + h];
    const k = ((a * 8 + b) * (VCAPD + 1) + w) * (VCAPD + 1) + w2;
    let e = cell.get(k);
    if (!e) { e = { n: 0, act: 0 }; cell.set(k, e); }
    e.n++;
    if (C[U] > 0 && C[U + h] > 0) e.act++;
  }
  const arr = [];
  for (const [k, e] of cell) {
    const w2 = k % (VCAPD + 1); const t = (k - w2) / (VCAPD + 1);
    const w = t % (VCAPD + 1); const ab = (t - w) / (VCAPD + 1);
    arr.push({ a: ab >> 3, b: ab & 7, w, w2, n: e.n, act: e.act });
  }
  pairs.push({ h, cells: arr });
}

// ---------- 出力 ----------
const result = {
  meta: { X, H, VCAPD, elapsed_ms: Date.now() - t0, script: 'ar_xcheck.js', date: '2026-12-13' },
  rhoA, single3: single3.map(s => ({ w: s.w, n: s.n, act: s.act, R: s.R, r: s.r })),
  singleX,
  pairs,
};
fs.writeFileSync(OUT, JSON.stringify(result));
log(`written ${OUT}`);