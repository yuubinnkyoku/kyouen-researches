'use strict';
// Family B scan: the OTHER side of the same Pell surface m^2 = (4k^2+1)(w^2+4).
// Family B structure (case D, b = -H mod 8): w < 4k, and
//   c = 2kw+2, H = 4k-w, b = 4k+w, s_x = c-4, span = b+H = 8k.
// Threat for gap-8 (w2): W = 8k-2 (then span = W+2, span_rot = W+6, gap <= 6).
// Pure realization: W = 8k (W = 0 mod 4, gap = 4, no refutation — m=1325 type).
// Kill: W < 8k-2.
// For k <= 3000 all family B classes have m = a*s*e < 2.2e11 automatically.
const { pointsOf, rungsOf, WDfast, squarefree, pellM4 } = require('./core.js');

const kmax = Number(process.argv[2] || 3000);
const mmax = Number(process.argv[3] || 1000000000000);
const out = [];
for (let k = 1; k <= kmax; k += 2) {
  const n = 4 * k * k + 1;
  const sf = squarefree(n);
  if (sf === null) continue; // not of the form a^2 * s? (shouldn't happen)
  const s = sf[0], a = sf[1];
  if (s % 8 !== 5) continue; // no odd-w solutions otherwise
  // Pell solutions (w, e) with w < 4k  =>  e < 4k/sqrt(5) at most; use ymax = 2k+8
  const sols = pellM4(s, 2 * k + 8);
  for (const [w, e] of sols) {
    if (w >= 4 * k) continue; // family A side
    const m = s * a * e;
    if (m > mmax) continue;
    // family B structure
    const c = 2 * k * w + 2, H = 4 * k - w, b = 4 * k + w, sx = c - 4;
    if (H <= 0) continue;
    const rungs = rungsOf(m);
    if (rungs.get(c) !== H || rungs.get(sx) !== b) {
      console.error('STRUCTURE FAIL k=' + k + ' w=' + w + ' m=' + m);
      continue;
    }
    const pts = pointsOf(m);
    const [W, D] = WDfast(pts);
    const rec = {
      m, k, w, n: pts.length, c, H, b, span8k: 8 * k,
      W, D, gap: D - W, Wmod4: ((W % 4) + 4) % 4,
      Weq8k: W === 8 * k, Weq8kminus2: W === 8 * k - 2,
      THREAT_W2_COUNTEREXAMPLE: W === 8 * k - 2 && D <= W + 6,
      PURE_W0: W === 8 * k
    };
    out.push(rec);
    console.log(JSON.stringify(rec));
  }
}
const threats = out.filter(r => r.THREAT_W2_COUNTEREXAMPLE);
const pure = out.filter(r => r.PURE_W0 && !r.THREAT_W2_COUNTEREXAMPLE);
console.log('familyB classes=' + out.length + ' w2-threats=' + threats.length + ' pure-W0=' + pure.length);
if (threats.length) console.log('THREATS:', JSON.stringify(threats));
