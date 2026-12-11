/**
 * seg_p3.js — uncond/naive 構造比の厳密有限検証（R_dens 第4因子の解析的説明）
 *
 * 主張（アメンド13/主張32(g)対応）:
 *   model5half.js の uncond = (5/8) * Pi_{q<=X, q=3(8)} ((q-1)/(q+1)) * (1 - ln2/2)
 *   出版 naive            = (5/8) * Pi_{q<=X^2, q=3(8)} ((q-1)/(q+1))   （幾何積, gap2_analysis.js computeProducts と同一測度）
 *   ⟹ 恒等式: uncond/naive = (1 - ln2/2) / Pi_{X<q<=X^2, q=3(8)} ((q-1)/(q+1))
 *   PNT in AP（Σ_{X<q<=X^2, q=3(8)} 1/q → (1/4) ln2）の下で
 *   ⟹ 極限: uncond/naive → (1 - (1/2)ln2) * sqrt(2) = 0.9240845...
 *
 * 本スクリプトはセグメント篩で (X, X^2] の q=3(8) 素数の積を厳密計算し、
 * 有限Xでの予測比を実測（出版表）と突き合わせる。
 * 実行: X=30000 node scripts/seg_p3.js   （X=3e4 で約20秒）
 */
'use strict';
const X = parseInt(process.env.X || '30000', 10);
const X2 = X * X;
const LIM = Math.ceil(Math.sqrt(X2)) + 10;
const comp = new Uint8Array(LIM + 1); const base = [];
for (let i = 2; i <= LIM; i++) if (!comp[i]) { base.push(i); for (let j = i * i; j <= LIM; j += i) comp[j] = 1; }
let sum = 0, cnt = 0;
const SEG = 1 << 24;
const t0 = Date.now();
for (let lo = X + 1; lo <= X2; lo += SEG) {
  const hi = Math.min(lo + SEG - 1, X2);
  const seg = new Uint8Array(hi - lo + 1);
  for (const p of base) {
    let start = Math.max(p * p, Math.ceil(lo / p) * p);
    for (let j = start; j <= hi; j += p) seg[j - lo] = 1;
  }
  for (let n = Math.max(lo, 3); n <= hi; n++) {
    if (!seg[n - lo] && n % 8 === 3) { sum += Math.log((n - 1) / (n + 1)); cnt++; }
  }
}
const prod = Math.exp(sum);
const lam = 0.5 * Math.LN2;
const pred = (1 - lam) / prod;
const asymp = (1 - lam) * Math.sqrt(2);
// 出版表（model5half MEAS）: X=3e4: uncond=0.089485, elig/X=0.152500, R_dens=1.5750
const MEAS = { 30000: { uncond: 0.089485, elig: 0.152500, Rdens: 1.5750, ratio4: 0.9242 },
               100000: { uncond: 0.084666, elig: 0.143720, Rdens: 1.5687, ratio4: 0.9241 } };
console.log('X=' + X + ' X2=' + X2 + ' primes(q=3(8)) in (X,X2]: ' + cnt + ' elapsed=' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
console.log('Pi_{X<q<=X^2}((q-1)/(q+1)) = ' + prod.toPrecision(10));
console.log('predicted uncond/naive = (1-ln2/2)/Pi = ' + pred.toFixed(6));
console.log('asymptotic limit (1-ln2/2)*sqrt(2) = ' + asymp.toFixed(6));
const m = MEAS[X];
if (m) {
  const naive = m.elig / m.Rdens;
  const meas = m.uncond / naive;
  console.log('measured (published table): uncond=' + m.uncond + ' naive=' + naive.toFixed(7) + ' ratio=' + meas.toFixed(6) + ' (published 4dp: ' + m.ratio4 + ')');
  console.log('|pred - meas| = ' + Math.abs(pred - meas).toExponential(2) + '  ' + (Math.abs(pred - meas) < 2e-5 ? 'MATCH (<=2e-5)' : 'MISMATCH'));
} else {
  console.log('(no published table entry for this X)');
}
console.log('CHECK ' + (m ? (Math.abs(pred - (m.uncond / (m.elig / m.Rdens))) < 2e-5 ? 'PASS' : 'FAIL') : 'SKIP'));
