/**
 * uncond_closed_form.js — uncond 閉形式の4点機械検証 + uncond/naive 高精度比
 * （K2085 アメンド 14・主張 32(g) 補完・log 追記 47 対応）
 *
 * 検証 1（閉形式）: model5half.js の uncond が厳密に
 *   uncond(X) = (5/8) * Pi_{q<=X, q=3(8)} ((q-1)/(q+1)) * (1 - ln2/2)
 * であることを、出版 model5half.log の 4 点（X=3e4/1e5/3e5/1e6・6dp）と
 * Pi_{q<=X} の厳密素因数篩（エラトステネス＋全素数走査）で照合する。
 *
 * 検証 2（高精度比）: 出版 R_dens が 4dp であるための丸め経由ではなく、
 *   naive_exact(X) = (5/8) * Pi_{q<=X^2, q=3(8)} = (5/8) * Pi_{q<=X} * Pi_{(X,X^2]}
 * （Pi_{(X,X^2]} は seg_p3.js のセグメント篩厳密値）を直接使い
 *   uncond/naive_exact vs 予測 (1-ln2/2)/Pi_{(X,X^2]}
 * を 6dp で照合する（追記 46 の残課題 (c) を閉じる）。
 *
 * 実行: node scripts/uncond_closed_form.js
 */
'use strict';
function piUpTo(X) {
  const comp = new Uint8Array(X + 1); const primes = [];
  for (let i = 2; i <= X; i++) { if (!comp[i]) { primes.push(i); for (let j = i * i; j <= X; j += i) comp[j] = 1; } }
  let s = 0, cnt = 0;
  for (const p of primes) if (p % 8 === 3) { s += Math.log((p - 1) / (p + 1)); cnt++; }
  return { prod: Math.exp(s), cnt };
}
const lam = Math.LN2 / 2;
// 出版 model5half.log の BASE 行（6dp）
const PUB = { 30000: 0.089485, 100000: 0.084666, 300000: 0.080910, 1000000: 0.077291 };
// seg_p3.js で厳密計算済みの (X, X^2] 積（10桁）
const SEG = { 30000: 0.7070367748, 100000: 0.7071279691 };
let allOk = true;
console.log('# uncond closed form: uncond(X) = (5/8)*Pi_{q<=X,q=3(8)}((q-1)/(q+1))*(1-ln2/2)');
for (const X of [30000, 100000, 300000, 1000000]) {
  const { prod, cnt } = piUpTo(X);
  const closed = (5 / 8) * prod * (1 - lam);
  const pub = PUB[X];
  const ok = Math.abs(closed - pub) < 5e-7;
  allOk = allOk && ok;
  console.log('X=' + X + ' primes(q=3(8),<=X)=' + cnt + ' Pi_{q<=X}=' + prod.toPrecision(12) +
    ' closed=' + closed.toFixed(9) + ' published=' + pub.toFixed(6) +
    ' |diff|=' + Math.abs(closed - pub).toExponential(1) + ' ' + (ok ? 'OK' : 'FAIL'));
}
console.log('# high-precision ratio via naive_exact (bypasses 4dp R_dens)');
for (const X of [30000, 100000]) {
  const { prod } = piUpTo(X);
  const naiveExact = (5 / 8) * prod * SEG[X];
  const ratio = PUB[X] / naiveExact;
  const pred = (1 - lam) / SEG[X];
  const band = 5e-7 / naiveExact; // uncond の 6dp 丸め帯の比への伝播
  const ok = Math.abs(ratio - pred) < band;
  allOk = allOk && ok;
  console.log('X=' + X + ' naive_exact=' + naiveExact.toPrecision(10) +
    ' uncond/naive_exact=' + ratio.toFixed(7) + ' prediction=' + pred.toFixed(7) +
    ' |diff|=' + Math.abs(ratio - pred).toExponential(1) + ' band(6dp-uncond)=' + band.toExponential(1) + ' ' + (ok ? 'OK' : 'FAIL'));
  // R_dens の 6dp 値（参考・elig/X は厳密値 4575/X, 14372/X）
  const elig = X === 30000 ? 4575 : 14372;
  console.log('  R_dens_exact=' + (elig / X / naiveExact).toFixed(6) + ' (published 4dp: ' + (X === 30000 ? '1.5750' : '1.5687') + ')');
}
console.log('CHECK ' + (allOk ? 'PASS' : 'FAIL'));
