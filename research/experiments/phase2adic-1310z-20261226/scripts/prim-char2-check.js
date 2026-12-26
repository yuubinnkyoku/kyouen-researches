#!/usr/bin/env node
// prim-char2-check.js — PRIM-CHAR-2 の機械検証:
//
// 定理 A (A1-TB): A1 = t·b + h²（定義）なので奇素数 p | h に対し
//   p | A1 ⟺ p | t·b（j に無条件・1 行証明）。
// 定理 B (PRIM-CHAR-2): primitivity（gcd(A1 mod 2h, 2h) = 1）
//   ⟺ A1 奇 ∧ gcd(t·b, odd(h)) = 1（全称・全 j）。
// 補題 C (TB-SUM): FG = N を F = 1+j(h+t), G = 1+j(h+b),
//   N = 1+3jh+4j²h²+2j³h³ と展開して
//   t + b − h = j·D, D = 4h² + 2jh³ − (h+t)(h+b)（精確な整数恒等式）。
//   特に t + b ≡ h (mod j)。
// 系 D: 奇素数 p | gcd(j, h) なら t ≡ −b (mod p) より
//   p | t ⟺ p | b（XOR 不在は普遍）・F ≡ 1 (mod p) は強制。
//   p ∤ j なら p | t ⟺ F ≡ 1 (mod p) で PRIM-CHAR（K3463）に帰着。
//
// 検証: window+parity スコープの全候補（A1 奇を落とさない）で
//   (1) predFull = (A1 奇) ∧ gcd(tb, odd(h)) = 1 が actualPass と完全一致
//   (2) (t+b−h) ≡ 0 (mod j) の違反 0（補題 C）
//   (3) p | gcd(j,h) での (p|t) ≠ (p|b) の違反 0（系 D）
//   (4) 旧予測（K3463・p ∤ j のみ）との不一致の全例に機構を記録
// 使い方: node prim-char2-check.js JMIN JMAX HMIN HMAX
'use strict';
const L = require('/home/user/work/kit/kfam-1113z-20261226/scripts/ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}
function oddPrimeFactors(n) {
  while (n % 2 === 0) n /= 2;
  const ps = [];
  for (let p = 3; p * p <= n; p += 2) if (n % p === 0) { ps.push(p); while (n % p === 0) n /= p; }
  if (n > 1) ps.push(n);
  return ps;
}
function oddPart(n) { while (n % 2 === 0) n /= 2; return n; }

const JMIN = +process.argv[2], JMAX = +process.argv[3], HMIN = +process.argv[4], HMAX = +process.argv[5];
let tested = 0, agree = 0, disagree = 0, killedActual = 0, killedPred = 0;
let tbSumViol = 0, corDviol = 0, oldAgree = 0;
const mismatchesOld = [];
for (let j = JMIN; j <= JMAX; j++) {
  for (let h = HMIN; h <= HMAX; h++) {
    const k = j * h + 1;
    const N = k * (k * k + (k - 1) * (k - 1));
    const oddH = oddPart(h);
    const psNotJ = oddPrimeFactors(h).filter(p => j % p !== 0);
    const psGcd = oddPrimeFactors(h).filter(p => j % p === 0);
    for (const F of divisors(N)) {
      const G = N / F;
      if (G <= F) continue;
      if ((F - k) % j !== 0 || (G - k) % j !== 0) continue;
      const t = (F - k) / j, b = (G - k) / j;
      if (t <= h || b <= t) continue;
      if ((t - b) % 2 !== 0) continue;
      const A1 = t * b + h * h;
      tested++;
      // 補題 C: t + b ≡ h (mod j)
      if ((t + b - h) % j !== 0) { tbSumViol++; console.error("TB-SUM VIOL j=" + j + " h=" + h + " F=" + F); }
      // 系 D: p | gcd(j,h) で p|t ⟺ p|b
      for (const p of psGcd) if ((t % p === 0) !== (b % p === 0)) { corDviol++; console.error("COR-D VIOL j=" + j + " h=" + h + " F=" + F + " p=" + p); }
      const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
      const actualPass = kx !== 0 && gcd(kx, q0) === 1;
      const predFull = A1 % 2 === 1 && gcd(t * b, oddH) === 1;
      if (actualPass === predFull) agree++; else { disagree++; console.error("DISAGREE j=" + j + " h=" + h + " F=" + F); }
      if (!actualPass) killedActual++;
      if (!predFull) killedPred++;
      let predOld;
      if (j === 1) predOld = gcd(F - 1, h) === 1;
      else predOld = !psNotJ.some(p => (F - 1) % p === 0);
      if (actualPass === predOld) oldAgree++; else {
        const mech = psGcd.filter(p => t % p === 0 || b % p === 0)
          .map(p => ({ p, divT: t % p === 0, divB: b % p === 0 }));
        mismatchesOld.push({ j, h, F, t, b, a1odd: A1 % 2 === 1, actualPass, predOld, mech });
      }
    }
  }
  console.error("j=" + j + " done");
}
// 出力: mismatch は 1 エントリ 1 行（read_file の行ベース読み取り対策）
const base = { JMIN, JMAX, HMIN, HMAX, tested, agree, disagree, killedActual, killedPred, tbSumViol, corDviol, oldAgree, mismatchesOldCount: mismatchesOld.length };
const ms = mismatchesOld.map(m => JSON.stringify(m)).join(",\n  ");
console.log(JSON.stringify(base).slice(0, -1) + ',"mismatchesOld":[\n  ' + ms + "\n]}");
