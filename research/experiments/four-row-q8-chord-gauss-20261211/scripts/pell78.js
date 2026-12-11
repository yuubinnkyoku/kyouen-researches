#!/usr/bin/env node
// pell78.js — Pell 9/1 族（(A,B)=(9,1)・s=(9L−M, 3M−L, 3M+L, 9L+M)）の n=1..8 独立計算。
// (M,L) は x²−10y²=1 の解（基本単元 19+6√10 の冪）。n=1..5 は既知 5 型と一致、
// n=6 は 2026-12-11 の 5.8×10⁹ census で的中、n=7/n=8 は次回拡張の事前登録。
'use strict';
let M = 19n, L = 6n; // (3+√10)² = 19+6√10
const known = [
  [35n, 51n, 63n, 73n],
  [1331n, 1935n, 2391n, 2773n],
  [50543n, 73479n, 90795n, 105301n],
  [1919303n, 2790267n, 3447819n, 3998665n],
  [72882971n, 105956667n, 130926327n, 151843969n],
  [2767633595n, 4023563079n, 4971752607n, 5766072157n], // n=6: census で確認済み
];
let allOK = true;
for (let n = 1; n <= 8; n++) {
  const s0 = 9n * L - M, s1 = 3n * M - L, s2 = 3n * M + L, s3 = 9n * L + M;
  const eq1 = s0 * s0 + s2 * s2 - (2n * s1 * s1 - 8n);
  const eq2 = s1 * s1 + s3 * s3 - (2n * s2 * s2 - 8n);
  const pell = M * M - 10n * L * L;
  const odd = [s0, s1, s2, s3].every(x => x % 2n === 1n && x > 0n);
  const incr = s0 < s1 && s1 < s2 && s2 < s3;
  let match = '';
  if (n <= 6) {
    const k = known[n - 1];
    match = (k[0] === s0 && k[1] === s1 && k[2] === s2 && k[3] === s3) ? ' known-MATCH' : ' known-MISMATCH';
    if (match.includes('MISMATCH')) allOK = false;
  }
  if (eq1 !== 0n || eq2 !== 0n || pell !== 1n || !odd || !incr) allOK = false;
  console.log('n=' + n + ' (M,L)=(' + M + ',' + L + ') |s|=(' + s0 + ',' + s1 + ',' + s2 + ',' + s3 + ')' +
    ' eq=' + (eq1 === 0n && eq2 === 0n ? 'OK' : 'FAIL') + ' pell=' + pell + (odd ? ' odd' : ' NOT-ODD') +
    (incr ? ' incr' : ' NOT-INCR') + match);
  const Mn = 19n * M + 60n * L, Ln = 6n * M + 19n * L;
  M = Mn; L = Ln;
}
console.log(allOK ? '== ALL PASS ==' : '== SOME FAIL ==');
