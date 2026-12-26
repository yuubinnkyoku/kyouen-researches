#!/usr/bin/env node
// auto-identity-check.js — J-FAM-AUTO の機械検証:
//   族方程式の解 (F,G)（フィルタなし・全候補）に対して
//   (I1) k | tb        （J-FAM-AUTO-KDIV）
//   (I2) m + n = U     （J-FAM-AUTO-MN, m = tb/k, n = 2kh^2）
//   (I3) 1 ≤ m         （m の正性）
//   (I4) t ≥ 1, b ≥ 1  （自明だが記録）
// がすべて成り立つことを h ∈ [4,240]・j ∈ [1,8] で検証。
// 使い方: node auto-identity-check.js HMAX JMAX
'use strict';
function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}
const hmax = +process.argv[2], jmax = +process.argv[3];
let solutions = 0, i1fail = 0, i2fail = 0, i3fail = 0, i4fail = 0;
for (let j = 1; j <= jmax; j++) {
  for (let h = 4; h <= hmax; h++) {
    const k = j * h + 1;
    const N = k * (k * k + (k - 1) * (k - 1));
    for (const F of divisors(N)) {
      const G = N / F;
      if (G <= F) continue;
      if ((F - k) % j !== 0 || (G - k) % j !== 0) continue;
      const t = (F - k) / j, b = (G - k) / j;
      solutions++;
      if (t < 1 || b < 1) { i4fail++; continue; }
      if ((t * b) % k !== 0) { i1fail++; continue; }
      const m = (t * b) / k, n = 2 * k * h * h, U = (t + h) * (b + h);
      if (m < 1) { i3fail++; continue; }
      if (m + n !== U) { i2fail++; }
    }
  }
}
console.log(JSON.stringify({ hmax, jmax, solutions, i1fail, i2fail, i3fail, i4fail,
  allHold: i1fail === 0 && i2fail === 0 && i3fail === 0 }));
