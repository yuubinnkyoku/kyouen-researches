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


// ---------- 全テンプレート方程式・順序・単射検証 ----------
// usage: node q6_window_eqcheck.js <X>
const X = parseInt(process.argv[2] || "1000000", 10);
const spf = spfSieve(2 * Math.floor(X / 2) + 8);
const cache = new Map();
const seen = new Set();
let n = 0, eqBad = 0, ordBad = 0, dupBad = 0, overX = 0;
const dHi = Math.floor(X / 2) + 1;
for (let d = 1; d <= dHi; d++) {
  const disc = 2 * d * (X + d) - 4; if (disc < 0) continue;
  const lo = Math.ceil(Ld(d)); const hi = Math.floor(Math.sqrt(disc) - d);
  if (hi < lo) continue;
  const cls = validClasses(d, spf, cache); if (cls.length === 0) continue;
  for (const r of cls) {
    let first = r + 2 * d * Math.ceil((lo - r) / (2 * d));
    for (let Y = first; Y <= hi; Y += 2 * d) {
      const e = (Y * Y + 4) / d;
      const Xc = (e - d) / 2, V = (e + d) / 2, U = Xc + Y, W = Xc - Y;
      n++;
      if (2 * V * V !== U * U + W * W + 8) eqBad++;
      if (!(U >= V && V >= W && W >= 1)) ordBad++;
      if (U > X) overX++;
      const key = U + ":" + V + ":" + W;
      if (seen.has(key)) dupBad++;
      seen.add(key);
    }
  }
}
const result = { X, templates: n, eq_violations: eqBad, order_violations: ordBad,
  duplicates: dupBad, over_cap: overX, unique_templates: seen.size,
  all_ok: eqBad === 0 && ordBad === 0 && dupBad === 0 && overX === 0 && seen.size === n };
console.log(JSON.stringify(result, null, 1));
