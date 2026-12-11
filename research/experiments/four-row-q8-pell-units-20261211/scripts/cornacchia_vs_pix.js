#!/usr/bin/env node
// cornacchia_vs_pix.js — Cornacchia（Tonelli-Shanks sqrt(−1)）による 2 平方和表現が
// fast2 の piX 全数表構築と一致するかを全 1mod4 素数 ≤ LIMIT で検証。
// 用法: node cornacchia_vs_pix.js [LIMIT=1000000]
'use strict';
const LIMIT = Number(process.argv[2] || 1000000);
// 素数列挙
const sv = new Uint8Array(LIMIT + 1);
const primes = [];
for (let i = 2; i <= LIMIT; i++) {
  if (!sv[i]) { primes.push(i); for (let j = i * i; j <= LIMIT; j += i) sv[j] = 1; }
}
// piX 表（fast2 と同一構築法: x²+y² 全走査）
const piX = new Uint32Array((LIMIT >> 1) + 2);
for (let x = 1; x * x <= LIMIT; x++) {
  const x2 = x * x;
  for (let y = 0; y <= x; y++) {
    const n = x2 + y * y;
    if (n > LIMIT) break;
    if (n & 1) piX[(n - 1) >> 1] = x;
  }
}
// Cornacchia（seg_census.js と同一実装）
function mulmod(a, b, p) { const ah = Math.floor(a / 524288), al = a - ah * 524288; return ((ah * b % p) * 524288 + al * b) % p; }
function powmod(a, e, p) { let r = 1, x = a % p; while (e > 0) { if (e & 1) r = mulmod(r, x, p); x = mulmod(x, x, p); e = Math.floor(e / 2); } return r; }
function isqrtNum(v) { let r = Math.floor(Math.sqrt(v)); while (r * r > v) r--; while ((r + 1) * (r + 1) <= v) r++; return r; }
function cornacchia(p) {
  let a = 2;
  while (powmod(a, (p - 1) / 2, p) !== p - 1) a++;
  let x = powmod(a, (p - 1) / 4, p);
  if (x > p - x) x = p - x;
  let r0 = p, r1 = x;
  while (r1 * r1 > p) { const t = r0 % r1; r0 = r1; r1 = t; }
  const b2 = p - r1 * r1;
  const b = isqrtNum(b2);
  if (b * b !== b2) throw new Error('cornacchia failed for p=' + p);
  return r1 >= b ? [r1, b] : [b, r1];
}
let n14 = 0, bad = 0;
for (const p of primes) {
  if (p % 4 !== 1) continue;
  n14++;
  const c = cornacchia(p);
  const x = piX[(p - 1) >> 1];
  const y = isqrtNum(p - x * x);
  if (x * x + y * y !== p) { console.log('piX broken p=' + p); process.exit(1); }
  // 両方とも x²+y²=p の表現。大きい方成分が一致し、残りが決まるか検査
  if (c[0] !== x && c[1] !== x) { bad++; console.log('MISMATCH p=' + p + ' corn=' + c + ' pix=' + [x, y]); if (bad > 5) process.exit(1); }
}
console.log('cornacchia_vs_pix LIMIT=' + LIMIT + ' 1mod4 primes=' + n14 + ' mismatches=' + bad + (bad === 0 ? '  ALL MATCH' : '  FAIL'));
