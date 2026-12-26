#!/usr/bin/env node
// prim-char-check.js — PRIM-CHAR の機械検証:
//   族候補 (h,j,F) で window+parity+A1odd を通過したものについて
//   primitivity フィルタ（gcd(A1 mod 2h, 2h)=1）が
//     j=1: gcd(F-1, h) = 1
//     一般 j: F ≡ 1 (mod p) を満たす奇素数 p | h, p ∤ j が存在しない
//   と完全に一致することを確認する。
// 使い方: node prim-char-check.js JMAX HMAX
'use strict';
const L = require('/home/user/work/kit/kfam-1113z-20261226/scripts/ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}
function oddPrimeFactors(n) {
  while (n % 2 === 0) n /= 2;   // 2 を除去してから奇素数を列挙
  const ps = [];
  for (let p = 3; p * p <= n; p += 2) if (n % p === 0) { ps.push(p); while (n % p === 0) n /= p; }
  if (n > 1) ps.push(n);
  return ps;
}

const JMAX = +process.argv[2], HMAX = +process.argv[3];
let tested = 0, agree = 0, disagree = 0, killedActual = 0, killedPred = 0;
const mismatches = [];
for (let j = 1; j <= JMAX; j++) {
  for (let h = 4; h <= HMAX; h++) {
    const k = j * h + 1;
    const N = k * (k * k + (k - 1) * (k - 1));
    const ps = oddPrimeFactors(h).filter(p => j % p !== 0);
    for (const F of divisors(N)) {
      const G = N / F;
      if (G <= F) continue;
      if ((F - k) % j !== 0 || (G - k) % j !== 0) continue;
      const t = (F - k) / j, b = (G - k) / j;
      if (t <= h || b <= t) continue;
      if ((t - b) % 2 !== 0) continue;
      const A1 = t * b + h * h;
      if (A1 % 2 !== 1) continue;
      // 到達候補: primitivity の実測 vs 予測
      tested++;
      const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
      const actualPass = kx !== 0 && gcd(kx, q0) === 1;
      let predPass;
      if (j === 1) predPass = gcd(F - 1, h) === 1;
      else predPass = !ps.some(p => (F - 1) % p === 0);
      if (actualPass === predPass) agree++;
      else { disagree++; if (mismatches.length < 10) mismatches.push({ j, h, F, actualPass, predPass }); }
      if (!actualPass) killedActual++;
      if (!predPass) killedPred++;
    }
  }
}
console.log(JSON.stringify({ JMAX, HMAX, tested, agree, disagree, killedActual, killedPred, mismatches }));
