'use strict';
// Family A extension: specific k values (9, 19, 35), Pell solutions beyond
// the 1e12 census bound up to m <= 1e14. Checks N_beyond and exact W/D:
// more counterexamples, or kills?
const { pointsOf, rungsOf, WDfast, squarefree, pellM4 } = require('./core.js');

const mmax = 1e14;
for (const k of [9, 19, 35]) {
  const n = 4 * k * k + 1;
  const [s, a] = squarefree(n);
  // e bound: m = a*s*e <= 1e14
  const emax = Math.floor(mmax / (s * a));
  const sols = pellM4(s, emax);
  console.error('k=' + k + ' s=' + s + ' a=' + a + ' emax=' + emax + ' sols=' + sols.length);
  for (const [w, e] of sols) {
    if (w <= 4 * k) continue; // family B side
    const m = s * a * e;
    if (m > mmax) continue;
    const c = 2 + 2 * k * w, H = w - 4 * k, b = w + 4 * k, sx = c - 4;
    const rungs = rungsOf(m);
    if (rungs.get(c) !== H || rungs.get(sx) !== b) { console.error('STRUCT FAIL m=' + m); continue; }
    const beyond = [...rungs.keys()].filter(x => x > c).sort((p, q) => p - q);
    const nb = beyond.length;
    const pts = pointsOf(m);
    const [W, D] = WDfast(pts);
    const rec = {
      m, k, w, e, nrungs: rungs.size, nb,
      W, D, gap: D - W, Wmod4: ((W % 4) + 4) % 4, Weq2w: W === 2 * w,
      COUNTEREXAMPLE: ((W % 4) + 4) % 4 === 2 && D - W <= 6
    };
    console.log(JSON.stringify(rec));
  }
}
