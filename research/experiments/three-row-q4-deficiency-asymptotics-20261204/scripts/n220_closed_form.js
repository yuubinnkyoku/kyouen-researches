// n220_closed_form.js — verify N220(m) = 3 * sum_s f_m(s)^2 where
// f_m(s) = #{(x,y): 0<=x<y<=m-1, x+y=s}, against catalog atom shape counts.
// Lemma: a cocircular 4-set with 2+2+0 shape has both chords bisected by the
// perpendicular from the circle center, so chord midpoints share x-coordinate
// => a+b = c+d (midpoint-aligned). Conversely midpoint-aligned 4-sets are
// convex isoceles trapezoids => cocircular. Also prints the closed-form
// first-order term delta1_220(m) = N220 * p220 valid for ALL m (no catalog).
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q4'];
const ms = process.argv[3].split(',').map(Number);
function binom(n, k) { if (k < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
const out = [];
for (const m of ms) {
  // closed form
  const f = [];
  for (let s = 0; s <= 2 * m - 3; s++) f[s] = 0;
  for (let x = 0; x < m; x++) for (let y = x + 1; y < m; y++) f[x + y]++;
  let S = 0; for (const v of f) S += v * v;
  const N220cf = 3 * S;
  // catalog count
  let N220cat = 0;
  for (const cir of CAT[String(m)].circles) {
    const pts = [];
    for (let r = 0; r < 3; r++) for (const x of cir[r]) pts.push(r);
    const n = pts.length;
    for (let a = 0; a < n - 3; a++) for (let b = a + 1; b < n - 2; b++) for (let c = b + 1; c < n - 1; c++) for (let d = c + 1; d < n; d++) {
      const cnt = [0, 0, 0];
      for (const p of [pts[a], pts[b], pts[c], pts[d]]) cnt[p]++;
      cnt.sort((x, y) => y - x);
      if (cnt[0] === 2 && cnt[1] === 2) N220cat++;
    }
  }
  const p220 = Math.pow(6 / (m * (m - 1)), 2); // [C(m-2,1)/C(m,3)]^2 = [6/(m(m-1))]^2
  out.push({ m, N220_closed_form: N220cf, N220_catalog: N220cat, match: N220cf === N220cat, delta1_220: N220cf * p220, delta1_220_times_m: N220cf * p220 * m });
  console.error(JSON.stringify(out[out.length - 1]));
}
console.log(JSON.stringify(out));
