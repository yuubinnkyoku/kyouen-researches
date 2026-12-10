// comp2_direct.js
// Independent comp2[(2,2,2)] counter via structure theorem D (K2068):
// a comp2 triple is {A, B, C} with A = 220 on rows (cr, r1), B = 220 on
// (cr, r2), A and B covering the SAME pair {p,q} in the shared row cr,
// equal chord sums s = p+q = a+b = c+d, and C = a valid 211 atom with
// C subset of A u B (so the union is exactly A u B, profile (2,2,2)).
// Necessity: paper proof (K2068) + machine check (m=8,10,12, 1800 triples).
// Sufficiency: trivial (C subset of A u B forces union = A u B, 2 per row).
// Each triple is counted exactly once (cr = the unique shared row,
// {p,q} = the unique shared pair).
// Reports the per-chord-sum breakdown: for each s, the number of comp2
// triples with chord sum s. Template prediction (K2068): 72*(m-s) for
// s in the true template set K_true, 0 otherwise.
// Usage: MMIN=49 MMAX=54 node comp2_direct.js
'use strict';

function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}

const OTHERS = [[1, 2], [0, 2], [0, 1]];

function comp2ByS(m) {
  // pairs by sum
  const bySum = new Map(); // s -> array of [a,b]
  for (let a = 0; a < m; a++) for (let b = a + 1; b < m; b++) {
    const s = a + b;
    if (!bySum.has(s)) bySum.set(s, []);
    bySum.get(s).push([a, b]);
  }
  const perS = new Map(); // s -> count
  for (let cr = 0; cr < 3; cr++) {
    const r1 = OTHERS[cr][0], r2 = OTHERS[cr][1];
    for (const [s, pairs] of bySum) {
      // shared pair {p,q} in cr with p+q = s; A-pair in r1, B-pair in r2, same sum
      for (const [p, q] of pairs) {
        for (const [a1, b1] of pairs) { // A's pair in r1
          for (const [a2, b2] of pairs) { // B's pair in r2
            // candidate 211s C inside U = {p,q,a1,b1,a2,b2}
            // 12 candidates: 2-point row in {cr, r1, r2}
            let cnt = 0;
            // 2-point row = cr: pair {p,q}; singletons from r1 {a1,b1} and r2 {a2,b2}
            for (const xs of [a1, b1]) for (const yt of [a2, b2]) {
              if (det4zero([[p, cr], [q, cr], [xs, r1], [yt, r2]])) cnt++;
            }
            // 2-point row = r1: pair {a1,b1}; singletons from cr {p,q} and r2 {a2,b2}
            for (const xs of [p, q]) for (const yt of [a2, b2]) {
              if (det4zero([[a1, r1], [b1, r1], [xs, cr], [yt, r2]])) cnt++;
            }
            // 2-point row = r2: pair {a2,b2}; singletons from cr {p,q} and r1 {a1,b1}
            for (const xs of [p, q]) for (const yt of [a1, b1]) {
              if (det4zero([[a2, r2], [b2, r2], [xs, cr], [yt, r1]])) cnt++;
            }
            if (cnt > 0) perS.set(s, (perS.get(s) || 0) + cnt);
          }
        }
      }
    }
  }
  return perS;
}

function main() {
  const MMIN = parseInt(process.env.MMIN || '49', 10);
  const MMAX = parseInt(process.env.MMAX || '54', 10);
  for (let m = MMIN; m <= MMAX; m++) {
    const t0 = Date.now();
    const perS = comp2ByS(m);
    const entries = Array.from(perS.entries()).filter(([, v]) => v > 0).sort((a, b) => a[0] - b[0]);
    const total = entries.reduce((s, [, v]) => s + v, 0);
    // check 72*(m-s) per s
    const law = entries.map(([s, v]) => v === 72 * (m - s));
    console.log(JSON.stringify({ m, total, per_s: entries, law_72ms: law.every(Boolean), elapsed_ms: Date.now() - t0 }));
  }
}
main();
