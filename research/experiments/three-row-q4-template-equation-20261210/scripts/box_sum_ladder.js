// box_sum_ladder.js (K2085 amend 3): direct computation of B(n) = #{(s,u): s^2-2u^2=-(n^2+8), 0<s<=n-2, u>=1}
// for n <= XMAX, ladder of Sum B(n)/X to test Sum B ~ cX (c = 0.2479734...) and B = A/4 on average.
'use strict';
const X = parseInt(process.env.XMAX || '20000', 10);
const B = new Float64Array(X + 1);
for (let n = 3; n <= X; n++) {
  const n2 = n * n + 8;
  for (let s = (n % 2 === 1 ? 1 : 2); s <= n - 2; s += 2) { // s = n mod 2, s >= 1
    const w = (n2 + s * s) / 2;
    if (w !== Math.floor(w)) continue;
    let u = Math.floor(Math.sqrt(w)); while (u * u > w) u--; while ((u + 1) * (u + 1) <= w) u++;
    if (u * u === w && u >= 1) B[n]++;
  }
}
let sum = 0; const c = 5 * Math.asinh(1) / (4 * Math.SQRT2 * Math.PI);
console.log('# c = ' + c.toFixed(10));
console.log('# X, sumB, sumB/X, ratio-to-c, sumB-per-eligible-approx');
for (const Xi of [1000, 3000, 10000, 20000]) {
  if (Xi > X) continue;
  let s = 0; for (let n = 1; n <= Xi; n++) s += B[n];
  console.log([Xi, s, (s / Xi).toFixed(6), (s / Xi / c).toFixed(5)].join(' '));
}
