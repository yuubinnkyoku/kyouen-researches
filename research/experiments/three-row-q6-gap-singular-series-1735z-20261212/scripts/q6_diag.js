#!/usr/bin/env node
// q6_diag.js — 条件付き平均・条件付きギャップ相関の診断
// μ_o = E[hist | U odd], μ_e = E[hist | U ≡ 0 (mod 4)], ρ_o, ρ_e と
// parity クラス別の E[hist(U)hist(U+h)] を測り、odd-prime 積 Λ(h) と比較する。
'use strict';
const X = parseInt(process.argv[2] || '1000000', 10);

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
// build hist (q6_gap.js と同一)
const comp = new Uint8Array(X + 1);
const primes = [];
for (let i = 2; i <= X; i++) { if (!comp[i]) { primes.push(i); if (2 * i <= X) for (let j = 2 * i; j <= X; j += i) comp[j] = 1; } }
const res = new Float64Array(X + 1);
const C = new Int32Array(X + 1);
const blocked = new Uint8Array(X + 1);
for (let U = 1; U <= X; U++) { res[U] = U * U + 8; C[U] = 1; }
for (const p of primes) {
  const cl = p & 7; if (cl !== 1 && cl !== 3) continue;
  const a8 = (p - (8 % p)) % p;
  const r = sqrtModP(a8, p);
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
for (let U = 1; U <= X; U++) {
  if (U === 1) { C[U] = 0; continue; }
  if (U % 2 === 1) { } else if (U % 4 === 0) { res[U] /= 8; } else { blocked[U] = 1; res[U] /= 4; }
  let Cv = C[U];
  const c = res[U];
  if (c > 1) { const r8 = c % 8; if (r8 === 1) Cv *= 2; else if (r8 === 3) blocked[U] = 1; }
  if (blocked[U]) { C[U] = 0; continue; }
  const d = deltaSet.has(U) ? 1 : 0;
  const h2 = Cv - d;
  C[U] = (h2 & 1) || h2 < 0 ? 0 : h2 >> 1;
}
// 条件付き統計
const cls = (U) => U % 2 === 1 ? 'o' : (U % 4 === 0 ? 'e' : 'x');
const stat = { o: { n: 0, s: 0, a: 0 }, e: { n: 0, s: 0, a: 0 }, x: { n: 0, s: 0, a: 0 } };
for (let U = 2; U <= X; U++) { const c = stat[cls(U)]; c.n++; c.s += C[U]; if (C[U] > 0) c.a++; }
const mu = {}, rho = {};
for (const k of ['o', 'e', 'x']) { mu[k] = stat[k].s / stat[k].n; rho[k] = stat[k].a / stat[k].n; }
// parity 分解されたギャップ相関（U のクラス別・U+h のクラスも記録）
const HS = [1, 2, 3, 4, 6, 8, 12, 16];
const out = { X, mu, rho, cond: {} };
for (const h of HS) {
  const acc = {}; // "c|c'" -> {n, s}
  for (let U = 2; U <= X - h; U++) {
    const v1 = C[U], v2 = C[U + h];
    const key = cls(U) + '|' + cls(U + h);
    let a = acc[key]; if (!a) a = acc[key] = { n: 0, s: 0 };
    a.n++; a.s += v1 * v2;
  }
  const rows = {};
  for (const k in acc) rows[k] = { n: acc[k].n, E: acc[k].s / acc[k].n };
  out.cond[h] = rows;
}
console.log(JSON.stringify(out, null, 1));
