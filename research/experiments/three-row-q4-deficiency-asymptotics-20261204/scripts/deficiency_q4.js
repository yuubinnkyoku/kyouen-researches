// deficiency_q4.js — first-order deficiency analysis for F(3,4,m).
//
// F(m) = # safe row-full configs, total row-full configs = C(m,3)^3.
// Deficiency delta(m) = 1 - F/C(m,3)^3. First-order (single-atom) IE term:
//   delta1 = sum over atoms Q of P[all 4 cells of Q are stones]
// For an atom with per-row cell counts (a,b,c), P = prod_r C(m-a_r, 3-a_r)/C(m,3).
// Atoms are cocircular 4-subsets; a circle meets a row in <= 2 points, so shapes
// are (2,2,0) and (2,1,1) (with permutations). This script counts atoms by shape
// from the catalog and computes delta1 exactly, then reports delta/delta1.
//
// Usage: node deficiency_q4.js <catalogs.json> <m1,m2,...>
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q4'];
const ms = process.argv[3].split(',').map(Number);
// published/computed F values (K1658 m=5..15, this experiment m=16..20+)
const F = { 5: 0, 6: 0, 7: 64, 8: 976, 9: 7672, 10: 40464, 11: 176142, 12: 616932, 13: 1893812, 14: 5008216, 15: 12101634, 16: 26963000, 17: 56234638, 18: 110171692, 19: 205503226, 20: 368238420 };

function binom(n, k) { if (k < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }

const out = [];
for (const m of ms) {
  const circles = CAT[String(m)].circles;
  let nAtoms = 0;
  const shapeCount = { '220': 0, '211': 0 };
  for (const cir of circles) {
    const pts = [];
    for (let r = 0; r < 3; r++) for (const x of cir[r]) pts.push([r, x]);
    const n = pts.length;
    for (let a = 0; a < n - 3; a++)
      for (let b = a + 1; b < n - 2; b++)
        for (let c = b + 1; c < n - 1; c++)
          for (let d = c + 1; d < n; d++) {
            const cnt = [0, 0, 0];
            for (const p of [pts[a], pts[b], pts[c], pts[d]]) cnt[p[0]]++;
            const s = cnt.slice().sort((x, y) => y - x).join('');
            if (shapeCount[s] !== undefined) shapeCount[s]++;
            nAtoms++;
          }
  }
  const C3 = binom(m, 3);
  const total = Math.pow(C3, 3);
  // P for shape (2,2,0): [C(m-2,1)/C3]^2 * 1 ; (2,1,1): [C(m-2,1)/C3] * [C(m-1,2)/C3]^2
  const p220 = Math.pow(binom(m - 2, 1) / C3, 2);
  const p211 = (binom(m - 2, 1) / C3) * Math.pow(binom(m - 1, 2) / C3, 2);
  const delta1 = shapeCount["220"] * p220 + shapeCount["211"] * p211;
  const f = F[m];
  const rec = { m, atoms: nAtoms, s220: shapeCount['220'], s211: shapeCount['211'] };
  if (f !== undefined) {
    const delta = 1 - f / total;
    rec.F = f;
    rec.delta = delta;
    rec.delta1 = delta1;
    rec.ratio = delta / delta1;
  } else {
    rec.delta1 = delta1;
  }
  out.push(rec);
  console.error(JSON.stringify(rec));
}
console.log(JSON.stringify(out));
