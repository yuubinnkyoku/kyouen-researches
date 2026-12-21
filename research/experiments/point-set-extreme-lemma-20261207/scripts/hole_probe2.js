#!/usr/bin/env node
// Addendum probe for K1828: which spectrum counts are missing for the lo
// circles that fail to realize the full spectrum at containment windows?
// Population and conventions identical to kinds_population_indep.js.
'use strict';
const QMAX = 8, R2MAX = 100;
function isqrt(x) { let s = Math.floor(Math.sqrt(x)); while (s * s > x) s--; while ((s + 1) * (s + 1) <= x) s++; return s; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function pointsOn(a, b, q, p) {
  const pts = []; const r = isqrt(p);
  for (let X = -r; X <= r; X++) {
    const rem = p - X * X; if (rem < 0) continue;
    const s = isqrt(rem); if (s * s !== rem) continue;
    for (const Y of (s === 0 ? [0] : [s, -s])) {
      if (((X + a) % q === 0) && ((Y + b) % q === 0)) pts.push([(X + a) / q, (Y + b) / q]);
    }
  }
  return pts;
}
function spectrum(points, n) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const [x, y] of points) {
    if (x < minx) minx = x; if (x > maxx) maxx = x;
    if (y < miny) miny = y; if (y > maxy) maxy = y;
  }
  const seen = new Set([0]);
  for (let a = minx - n + 1; a <= maxx; a++) {
    for (let b = miny - n + 1; b <= maxy; b++) {
      let c = 0;
      for (const [x, y] of points) if (a <= x && x < a + n && b <= y && y < b + n) c++;
      seen.add(c);
    }
  }
  return seen;
}
const pop = { 4: { hi: [], lo: [] }, 8: { hi: [], lo: [] } };
for (let q = 1; q <= QMAX; q++) {
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
    if (gcd(gcd(a, b), q) !== 1) continue;
    for (let p = 1; p <= R2MAX * q * q; p++) {
      const pts = pointsOn(a, b, q, p);
      const m = pts.length;
      if (m === 4 || m === 8) pop[m][q >= 3 ? 'hi' : 'lo'].push({ q, a, b, p, pts });
    }
  }
}
const out = {};
for (const m of [4, 8]) {
  for (const cls of ['lo']) {
    const recs = pop[m][cls];
    for (const n of [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]) {
      const missHist = new Map();
      const examples = [];
      for (const r of recs) {
        const sp = spectrum(r.pts, n);
        const missing = [];
        for (let c = 0; c <= m; c++) if (!sp.has(c)) missing.push(c);
        if (missing.length) {
          const key = missing.join(',');
          missHist.set(key, (missHist.get(key) || 0) + 1);
          if (examples.length < 5) examples.push({ q: r.q, a: r.a, b: r.b, p: r.p, missing });
        }
      }
      out[`m=${m},${cls},n=${n}`] = {
        circles: recs.length, with_holes: [...missHist.values()].reduce((s, v) => s + v, 0),
        missing_hist: Object.fromEntries([...missHist.entries()].sort()),
        examples,
      };
    }
  }
}
console.log(JSON.stringify(out, null, 1));
