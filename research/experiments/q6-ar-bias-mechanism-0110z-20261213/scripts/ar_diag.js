#!/usr/bin/env node
// ar_diag.js — Ar（活動相関）系統偏差の機構特定: クラス分解診断
//
// K2218 未解決観測: Arpred/Ar は h 依存の系統偏差（h奇数≈0.96・h≡0(6)≈1.04・X非収束）
// を持ち、C 重み付きの Spred/S（rms 0.0017 で収束）と対照的。
// 本スクリプトはペア活動を (U mod 8, U+h mod 8) クラス対・(U mod 16) クラス・
// (v₃ bit, v₃' bit) に分解し、ナイーブモデル予測（全クラス対で同一）との
// 差がどこに局在するかを測定する。
//
// ナイーブモデル（CRT により U mod 8 ⊥ 奇素数の構造）:
//   P(act-pair | elig クラス対) = 全クラス対で同一値
//   A_{ab}(h)/(ρ_a ρ_b) = ∏λ_p^{act}(h) （クラス対非依存のはず）
// クラス対依存が観測されれば、2進構造と奇素数構造の相互作用（mod 16 精緻化候補）
// が偏差の正体。
//
// usage: node ar_diag.js <X> <H> <out.json>
'use strict';
const fs = require('fs');
const X = parseInt(process.argv[2] || '10000000', 10);
const H = parseInt(process.argv[3] || '32', 10);
const OUT = process.argv[4] || 'output/ar_diag.json';
const t0 = Date.now();
const log = (s) => process.stderr.write(`[${((Date.now() - t0) / 1000).toFixed(1)}s] ${s}\n`);

// ---------- 基礎数論（q6_gap.js と同一） ----------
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

// ---------- hist 構築（q6_gap.js と同一・決定的） ----------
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
// v₃(U²+8) の完全表（診断用・p=3 のみの再マーキング）
log('build: v3 table');
const v3 = new Uint8Array(X + 1);
{
  const r = sqrtModP(1, 3); // −8 ≡ 1 (mod 3)
  for (const r0 of [r, 3 - r]) {
    for (let U = r0; U <= X; U += 3) {
      let m = U * U + 8, v = 0;
      while (m % 3 === 0) { m /= 3; v++; }
      if (v > 255) v = 255;
      v3[U] = v;
    }
  }
}
log('build: done');

// ---------- 単一 U のクラス密度 ----------
const eligR8 = [0, 1, 3, 5, 7];
const rhoR8 = {}, rhoR16 = {}, muR8 = {};
for (const a of eligR8) { rhoR8[a] = 0; muR8[a] = 0; }
for (let c = 0; c < 16; c++) rhoR16[c] = 0;
const cntR8 = {}, cntR16 = {};
for (const a of eligR8) cntR8[a] = 0;
for (let c = 0; c < 16; c++) cntR16[c] = 0;
let sumHist = 0, activeCnt = 0;
for (let U = 2; U <= X; U++) {
  const a8 = U & 7, a16 = U & 15;
  cntR8[a8] = (cntR8[a8] || 0) + 1; cntR16[a16] = (cntR16[a16] || 0) + 1;
  sumHist += C[U];
  if (C[U] > 0) {
    activeCnt++;
    rhoR8[a8]++; rhoR16[a16]++;
    muR8[a8] = (muR8[a8] || 0) + C[U];
  }
}
const N = X - 1;
const mean = sumHist / N, rho = activeCnt / N;
// v₃ bit 別の活動密度（単一）
const rhoByV3 = [0, 0], cntByV3 = [0, 0];
for (let U = 2; U <= X; U++) { const b = v3[U] & 1; cntByV3[b]++; if (C[U] > 0) rhoByV3[b]++; }
// mod 9 クラス別密度（v₃ の値と活動の関係）
const rhoByV3v = new Array(8).fill(0), cntByV3v = new Array(8).fill(0);
for (let U = 2; U <= X; U++) { const b = Math.min(v3[U], 7); cntByV3v[b]++; if (C[U] > 0) rhoByV3v[b]++; }

// ---------- ペア測定 ----------
log(`measure: pairs h=1..${H}`);
const HS = [];
for (let h = 1; h <= H; h++) {
  const hi = X - h;
  let aTot = 0, nTot = 0, sTot = 0;
  // クラス対 (a,b) mod 8（elig のみ）・(v₃bit, v₃'bit)・(U mod 16, U+h mod 16) elig 対
  const cls = {}, cls16 = {}, v3p = {};
  for (const a of eligR8) for (const b of eligR8) cls[a + ',' + b] = { n: 0, act: 0, s: 0 };
  for (let a = 0; a < 16; a++) for (let b = 0; b < 16; b++) {
    const ea = (a & 7) === 0 ? a % 8 === 0 : [1, 3, 5, 7].includes(a & 7);
    const eb = (b & 7) === 0 ? b % 8 === 0 : [1, 3, 5, 7].includes(b & 7);
    if (ea && eb) cls16[a + ',' + b] = { n: 0, act: 0 };
  }
  for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) v3p[i + ',' + j] = { n: 0, act: 0 };
  for (let U = 2; U <= hi; U++) {
    const v1 = C[U], v2 = C[U + h];
    const a8 = U & 7, b8 = (U + h) & 7;
    nTot++;
    const actPair = (v1 !== 0 && v2 !== 0) ? 1 : 0;
    if (actPair) { aTot++; sTot += v1 * v2; }
    const key = a8 + ',' + b8;
    if (cls[key]) { cls[key].n++; if (actPair) { cls[key].act++; cls[key].s += v1 * v2; } }
    const a16 = U & 15, b16 = (U + h) & 15;
    const k16 = a16 + ',' + b16;
    if (cls16[k16]) { cls16[k16].n++; if (actPair) cls16[k16].act++; }
    const b3 = (v3[U] & 1) + ',' + (v3[U + h] & 1);
    v3p[b3].n++; if (actPair) v3p[b3].act++;
  }
  HS.push({
    h, n: nTot, A: aTot / nTot, Ar: (aTot / nTot) / (rho * rho),
    cprime: sTot / nTot, S: (sTot / nTot) / (mean * mean),
    cls: Object.fromEntries(Object.entries(cls).map(([k, v]) => [k, {
      n: v.n, act: v.act, cond: v.n ? v.act / v.n : null,
      rel: v.n && rhoR8[k.split(',')[0]] && rhoR8[k.split(',')[1]] ?
        (v.act / v.n) / ((rhoR8[k.split(',')[0]] / cntR8[k.split(',')[0]]) * (rhoR8[k.split(',')[1]] / cntR8[k.split(',')[1]])) : null,
      s: v.s, srel: v.n ? (v.s / v.n) / (mean * mean) : null,
    }])),
    v3p: Object.fromEntries(Object.entries(v3p).map(([k, v]) => [k, {
      n: v.n, act: v.act, cond: v.n ? v.act / v.n : null,
      rel: v.n ? (v.act / v.n) / (rho * rho) : null,
    }])),
  });
}

// ---------- ナイーブモデル予測（q6_gap.js と同一機械） ----------
log('model: naive predictions');
function invMod(a, m) { let [or_, r] = [a % m, m], [os, s] = [1, 0]; while (r !== 0) { const q = Math.floor(or_ / r); [or_, r] = [r, or_ - q * r]; [os, s] = [s, os - q * s]; } return ((os % m) + m) % m; }
const gap_act = (p, v) => (p % 8 === 1 ? 1 : (v % 2 === 0 ? 1 : 0));
function Eg(p, g) {
  if (p % 8 === 1) return 1;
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
const PT = 2000;
for (const row of HS) {
  const h = row.h;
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
  for (const p of primes) { if (p > PT) break; addP(p); }
  row.lam2act = lambda2(h);
  row.Arpred = row.lam2act * lamAct;
  row.prodLamAct = lamAct; // λ2 を除いた奇素数積
  row.ratioA = row.Arpred / row.Ar;
}

// ---------- まとめ ----------
const result = {
  meta: { X, H, elapsed_ms: Date.now() - t0, script: 'ar_diag.js', date: '2026-12-13' },
  mean: { measured: mean, rho },
  single: {
    rhoR8: Object.fromEntries(eligR8.map(a => [a, { cnt: cntR8[a], act: rhoR8[a], rho: rhoR8[a] / cntR8[a], mu: muR8[a] / cntR8[a] }])),
    rhoR16: Object.fromEntries(Object.keys(cntR16).map(c => [c, { cnt: cntR16[c], act: rhoR16[c], rho: cntR16[c] ? rhoR16[c] / cntR16[c] : null }])),
    rhoByV3bit: { 0: { cnt: cntByV3[0], rho: cntByV3[0] ? rhoByV3[0] / cntByV3[0] : null }, 1: { cnt: cntByV3[1], rho: cntByV3[1] ? rhoByV3[1] / cntByV3[1] : null } },
    rhoByV3val: Object.fromEntries(cntByV3v.map((c, i) => [i, { cnt: c, rho: c ? rhoByV3v[i] / c : null }])),
  },
  pairs: HS,
};
fs.writeFileSync(OUT, JSON.stringify(result));
log(`written ${OUT}`);
console.log(`X=${X} mean=${mean.toPrecision(8)} rho=${rho.toPrecision(6)}`);
console.log('single rhoR8: ' + eligR8.map(a => `a${a}=${(rhoR8[a] / cntR8[a]).toFixed(5)}(${cntR8[a]})`).join(' '));
console.log('single rhoR16: ' + Object.keys(cntR16).sort((x, y) => x - y).map(c => `${c}:${cntR16[c] ? (rhoR16[c] / cntR16[c]).toFixed(5) : '-'}`).join(' '));
console.log('rhoByV3bit: even=' + (rhoByV3[0] / cntByV3[0]).toFixed(5) + ' odd=' + (rhoByV3[1] / cntByV3[1]).toFixed(5));
for (const row of HS.slice(0, 16)) {
  const clsStr = eligR8.map(a => eligR8.filter(b => row.cls[a + ',' + b] && row.cls[a + ',' + b].n > 1000).map(b => `${a}${b}:${row.cls[a + ',' + b].rel.toFixed(3)}`).join(' ')).join('  ');
  console.log(`h=${String(row.h).padStart(2)} Ar=${row.Ar.toFixed(4)} Arpred=${row.Arpred.toFixed(4)} ratioA=${row.ratioA.toFixed(4)} | ${clsStr}`);
}
