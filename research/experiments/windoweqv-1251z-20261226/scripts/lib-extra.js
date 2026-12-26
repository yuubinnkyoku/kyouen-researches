#!/usr/bin/env node
// lib-extra.js — factorBig等を出版済みksmall-lib.jsから参照するためのローカル抽出
// (ksmall-lib.js の module.exports に factorBig が含まれないため、同一実装を抽出)
'use strict';
function gcdBig(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
function bigAbs(n) { return n < 0n ? -n : n; }
function millerRabin(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n === p) return true;
    if (n % p === 0n) return false;
  }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = 1n, e = d, base = a % n;
    while (e > 0n) { if (e & 1n) x = x * base % n; base = base * base % n; e >>= 1n; }
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 1n; i < r; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function pollardBrent(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  let seed = 1n;
  while (true) {
    let y = 2n, x, c = seed, m = 128n, g = 1n, r = 1n, q = 1n, ys;
    while (g === 1n) {
      x = y;
      for (let i = 0n; i < r; i++) y = (y * y + c) % n;
      for (let i = 0n, j = 0n; j < r && g === 1n;) {
        ys = y;
        const lim = m < r - j ? m : r - j;
        for (i = 0n; i < lim; i++) { y = (y * y + c) % n; q = q * bigAbs(x - y) % n; }
        g = gcdBig(q, n);
        j += m;
      }
      r <<= 1n;
    }
    if (g === n) { g = 1n; y = ys; while (g === 1n) { y = (y * y + c) % n; g = gcdBig(bigAbs(x - y), n); } }
    if (g !== n) return g;
    seed++;
  }
}
function factorBig(n) {
  const n0 = n;
  const f = new Map();
  const push = (p, e) => f.set(p, (f.get(p) || 0) + e);
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n]) { while (n % p === 0n) { push(p, 1); n /= p; } }
  const stack = n > 1n ? [n] : [];
  while (stack.length) {
    const v = stack.pop();
    if (v === 1n) continue;
    if (millerRabin(v)) { push(v, 1); continue; }
    const g = pollardBrent(v);
    stack.push(g, v / g);
  }
  let prod = 1n; for (const [p, e] of f) prod *= p ** BigInt(e);
  if (prod !== n0) throw new Error('factorBig mismatch ' + n0);
  return f;
}
module.exports = { factorBig, gcdBig, bigAbs, millerRabin };
