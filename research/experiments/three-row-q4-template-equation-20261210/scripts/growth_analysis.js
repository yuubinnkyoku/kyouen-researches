// growth_analysis.js: N(X) = # (1,2,2) classes with span <= X (via surface),
// and total solution count of K^2+W^2 = 2u^2-8. Determine growth:
// linear C*X vs C*X*log X. This decides whether T122/m^2 converges
// (constant second-order IE term) or grows like log m.
'use strict';
function countClasses(XMAX) {
  const cls = new Map();
  let nsol = 0;
  const UMAX = XMAX + 2; // span >= u is FALSE in general; span can be < u? span=(Mp+Mm)/2 >= u? Mm >= u always -> span >= u? No: span=(Mp+Mm)/2, Mm>=u, Mp>=? -> span >= (Mp+u)/2... Mp could be < u? Mp=max(K,u,W) >= u. So span >= u. OK u <= span <= XMAX.
  for (let u = 1; u <= UMAX; u++) {
    for (let K = 0; K <= 2 * UMAX; K++) {
      if ((K - u) % 2 !== 0) continue;
      const W2 = 2 * u * u - 8 - K * K;
      if (W2 <= 0) continue;
      const W = Math.round(Math.sqrt(W2));
      if (W * W !== W2 || (W - u) % 2 !== 0 || W === 0) continue;
      nsol++;
      const Mp = Math.max(K, u, W), Mm = Math.max(-K, u, W);
      const sp = (Mp + Mm) / 2;
      if (!Number.isInteger(sp) || sp > XMAX) continue;
      const n = K === 0 ? 1 : 2;
      cls.set(sp, (cls.get(sp) || 0) + n);
    }
  }
  let N = 0;
  for (const v of cls.values()) N += v;
  return { N, nsol };
}
console.log('X      N(X)    N/X    N/(X ln X)  nsol(u<=X+2)');
for (const X of [50, 100, 200, 500, 1000, 2000, 5000]) {
  const { N, nsol } = countClasses(X);
  console.log(String(X).padStart(5), String(N).padStart(7), (N / X).toFixed(4), (N / (X * Math.log(X))).toFixed(5), String(nsol).padStart(8));
}
// T122(m)/m^2 trend to 400
function T122of(m) {
  const cls = new Map();
  for (let u = 1; u <= m; u++) {
    for (let K = 0; K <= 2 * m; K++) {
      if ((K - u) % 2 !== 0) continue;
      const W2 = 2 * u * u - 8 - K * K;
      if (W2 <= 0) continue;
      const W = Math.round(Math.sqrt(W2));
      if (W * W !== W2 || (W - u) % 2 !== 0 || W === 0) continue;
      const Mp = Math.max(K, u, W), Mm = Math.max(-K, u, W);
      const sp = (Mp + Mm) / 2;
      if (!Number.isInteger(sp) || sp > m - 1) continue;
      const n = K === 0 ? 1 : 2;
      cls.set(sp, (cls.get(sp) || 0) + n);
    }
  }
  let t = 0;
  for (const [s, n] of cls) t += n * (m - s);
  return 10 * t;
}
console.log('m     T122(m)   T122/m^2');
for (const m of [54, 100, 200, 400, 800]) console.log(String(m).padStart(5), String(T122of(m)).padStart(9), (T122of(m) / (m * m)).toFixed(4));
