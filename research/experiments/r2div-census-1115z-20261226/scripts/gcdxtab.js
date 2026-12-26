// gcdxtab.js — cross-tab h1 = h/gcd(tb,h) vs e = gcd(sigma,h) for canonical
// Case-A root-2 integral solutions (divisor census route). Deterministic.
'use strict';
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
const HMIN = +(process.argv[2] || 2), HMAX = +(process.argv[3] || 120);
const xtab = {}; const h1eqE = { n: 0, sigEqH: 0 }; const h1ltE = { n: 0, sigEqH: 0 };
let total = 0;
for (let h = HMIN; h <= HMAX; h++) {
  for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
    const g = 2 * h - sig;
    const N = h * sig * ((sig - h) * (sig - h) + h * h);
    const d1Min = Math.max(1, 2 * h * (h - sig) + 1);
    for (let d1 = d1Min; d1 * d1 < N; d1++) {
      if (N % d1 !== 0) continue;
      const d2 = N / d1;
      if ((d1 + sig * h) % g !== 0 || (d2 + sig * h) % g !== 0) continue;
      if ((d1 - d2) % (2 * g) !== 0) continue;
      const t = (d1 + sig * h) / g, b = (d2 + sig * h) / g;
      if (t <= h || b <= t || (b - t) % 2 !== 0) continue;
      total++;
      const d = gcd(t * b, h), e = gcd(sig, h);
      const h1 = h / d;
      const k = h1 + '|' + e;
      xtab[k] = (xtab[k] || 0) + 1;
      if (h1 === e) { h1eqE.n++; if (sig === h) h1eqE.sigEqH++; }
      else { h1ltE.n++; if (sig === h) h1ltE.sigEqH++; }
    }
  }
}
const entries = Object.entries(xtab).sort((a, b) => b[1] - a[1]).slice(0, 25);
console.log(JSON.stringify({ HMIN, HMAX, total, h1eqE, h1ltE, top: entries }, null, 1));
