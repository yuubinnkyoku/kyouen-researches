#!/usr/bin/env node
// Machine test of the "unique extreme" lemma over the whole K1828 population:
//   For a finite point set P in Z^2 and a containment window size
//   n >= max(span_x, span_y), the spectrum of P realizes the count m-1
//   iff P has a point that is the UNIQUE extreme (min/max x/y) in some
//   direction.
// Test: for every population circle with m >= 2 (both classes), at n = 32
// (containment: max span in the population is 20), check the equivalence.
// Also record, for the circles where m-1 is realized, which direction
// witnesses it, and for holed circles the full missing set.
'use strict';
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
  return { seen, span: Math.max(maxx - minx, maxy - miny) + 1 };
}
function uniqueExtreme(points) {
  // returns list of directions with a unique extreme point
  const dirs = [];
  const xs = points.map(p => p[0]), ys = points.map(p => p[1]);
  const minx = Math.min(...xs), maxx = Math.max(...xs), miny = Math.min(...ys), maxy = Math.max(...ys);
  if (xs.filter(v => v === minx).length === 1) dirs.push('minx');
  if (xs.filter(v => v === maxx).length === 1) dirs.push('maxx');
  if (ys.filter(v => v === miny).length === 1) dirs.push('miny');
  if (ys.filter(v => v === maxy).length === 1) dirs.push('maxy');
  return dirs;
}
const N = 32;
let tested = 0, lemmaViolations = 0, containmentViolations = 0;
const summary = {};
for (let q = 1; q <= 8; q++) {
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
    if (gcd(gcd(a, b), q) !== 1) continue;
    for (let p = 1; p <= 100 * q * q; p++) {
      const pts = pointsOn(a, b, q, p);
      const m = pts.length;
      if (m < 2) continue;
      const { seen, span } = spectrum(pts, N);
      if (span > N) { containmentViolations++; continue; }
      tested++;
      const hasM1 = seen.has(m - 1);
      const ue = uniqueExtreme(pts);
      const hasUE = ue.length > 0;
      if (hasM1 !== hasUE) {
        lemmaViolations++;
        if (lemmaViolations <= 5) console.error(`VIOLATION q=${q} a=${a} b=${b} p=${p} m=${m} hasM1=${hasM1} ue=${ue}`);
      }
      const key = `m=${m}`;
      if (!summary[key]) summary[key] = { circles: 0, withUE: 0, m1Realized: 0 };
      summary[key].circles++;
      if (hasUE) summary[key].withUE++;
      if (hasM1) summary[key].m1Realized++;
    }
  }
}
console.log(JSON.stringify({ window: N, tested, lemmaViolations, containmentViolations, summary }, null, 1));
process.exit(lemmaViolations ? 1 : 0);
