#!/usr/bin/env node
// cf_f8.js — √D の連分数周期（D = 573403507703437533025, F8 族の Pell 判別式）。
// 標準アルゴリズム: m_{k+1} = d_k a_k − m_k, d_{k+1} = (D−m²)/d_k, a_{k+1} = ⌊(a0+m)/d⌋
// 周期は a_k = 2a0 で終了。ln ε を浮動小数点で累積追跡（ε = P_{T−1}+Q_{T−1}√D,
// ln P_k ≈ ln P_{k−1} + ln(a_k + exp(lnP_{k−2}−lnP_{k−1}))）。
// 用法: node cf_f8.js [capIterations=4e9] [progressEvery=1e8]
'use strict';
const D = BigInt(process.argv[4] || "573403507703437533025");
const CAP = BigInt(process.argv[2] || "4000000000");
const PROG = BigInt(process.argv[3] || '100000000');
const t0 = Date.now();

// isqrt
function isqrtBig(v) {
  let x = 1n << BigInt(Math.ceil(v.toString(2).length / 2));
  while (true) { const y = (x + v / x) >> 1n; if (y >= x) break; x = y; }
  while (x * x > v) x -= 1n;
  while ((x + 1n) * (x + 1n) <= v) x += 1n;
  return x;
}
const a0 = isqrtBig(D);
if (a0 * a0 === D) { console.log('D is a perfect square — no Pell family'); process.exit(1); }
console.log('D=' + D + ' a0=' + a0 + ' cap=' + CAP);

let m = a0, d = D - a0 * a0; // m_1, d_1
let a = (a0 + m) / d;        // a_1 = ⌊(a0+m_1)/d_1⌋
let lnP1 = Math.log(Number(a)), lnP0 = 0; // ln P_0 = ln 1 = 0, ln P_1 = ln a0... 実際 P_-1=1,P_0=a0
let k = 0n;
const t1 = Date.now();
let found = false;
while (k < CAP) {
  // ステップ: 現在 (m,d,a) は k 番目 (k≥1) の完全商の状態
  const m2 = d * a - m;
  const d2num = D - m2 * m2;
  if (d2num % d !== 0n) { console.log('INTERNAL ERROR: d does not divide at k=' + k); process.exit(2); }
  const d2 = d2num / d;
  const a2 = (a0 + m2) / d2;
  m = m2; d = d2; a = a2; k += 1n;
  // ln P 更新: P_k = a·P_{k−1} + P_{k−2}
  const lnNew = lnP1 + Math.log(Number(a) + Math.exp(lnP0 - lnP1));
  lnP0 = lnP1; lnP1 = lnNew;
  if (a === 2n * a0) { found = true; k += 1n; break; } // a_{k} = 2a0 → 周期 T = k（修正: 更新後の a は a_k）
  if (k % PROG === 0n) {
    const dt = (Date.now() - t1) / 1000;
    console.log('PROG k=' + k + ' (' + (dt).toFixed(0) + 's, ' + (Number(k) / dt / 1e6).toFixed(2) + 'M/s) lnP=' + lnP1.toFixed(3) + ' digits~' + (lnP1 / Math.LN10 / 1e6).toFixed(3) + 'M');
  }
}
const dt = (Date.now() - t1) / 1000;
if (found) {
  console.log('PERIOD FOUND: T=' + k + ' in ' + dt.toFixed(1) + 's');
  console.log('lnP(T−1)=' + lnP1.toFixed(6) + '  => U の桁数 ≈ ' + (lnP1 / Math.LN10).toFixed(1));
  console.log('ε = U+V√D, U ≈ e^{' + lnP1.toFixed(3) + '}');
} else {
  console.log('CAP REACHED: T > ' + k + ' (' + dt.toFixed(1) + 's, ' + (Number(k) / dt / 1e6).toFixed(2) + 'M/s)');
  console.log('lower bound: ε > φ^' + k + ' (収束分母のフィボナッチ下界) — 次世代は事実上到達不能');
  console.log('lnP so far=' + lnP1.toFixed(3));
}
