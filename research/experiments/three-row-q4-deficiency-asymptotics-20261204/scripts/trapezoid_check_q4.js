// trapezoid_check_q4.js — rigorous lower-bound family for N(m) (cocircular
// 4-subsets of the 3 x m grid), with exact-integer verification.
//
// Family: "midpoint-aligned" 4-sets. For a row pair r1<r2 and columns a<b in
// row r1, c<d in row r2 with a+b = c+d, the 4 points form a convex isoceles
// trapezoid (legs (b,r1)-(d,r2) and (a,r1)-(c,r2) have equal squared length
// (d-b)^2+h^2 resp. (c-a)^2+h^2 and c-a = b-d... see K-item), hence are
// concyclic. (Axis-parallel rectangles are the special case c=a, d=b.)
// This script enumerates the family, verifies cocircularity of EVERY member
// with the exact integer circle test D*(x^2+y^2)+un*x+vn*y+wn = 0, and
// cross-checks membership in the catalog atom set. Also reports max circle
// point count k (must be <= 6: a circle meets each of 3 rows in <= 2 points)
// and the counting bound N <= (3/4) C(3m,3).
// Usage: node trapezoid_check_q4.js <catalogs.json> <m1,m2,...>
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q4'];
const ms = process.argv[3].split(',').map(Number);

function atomKey(mk) { return mk[0] + ',' + mk[1] + ',' + mk[2]; }

const out = [];
for (const m of ms) {
  const circles = CAT[String(m)].circles;
  // catalog atoms as bitmask triples
  const atomSet = new Set();
  let nAtoms = 0, maxK = 0;
  for (const cir of circles) {
    const pts = [];
    for (let r = 0; r < 3; r++) for (const x of cir[r]) pts.push([r, 1 << x]);
    maxK = Math.max(maxK, pts.length);
    const n = pts.length;
    for (let a = 0; a < n - 3; a++)
      for (let b = a + 1; b < n - 2; b++)
        for (let c = b + 1; c < n - 1; c++)
          for (let d = c + 1; d < n; d++) {
            const mk = [0, 0, 0];
            for (const p of [pts[a], pts[b], pts[c], pts[d]]) mk[p[0]] |= p[1];
            atomSet.add(atomKey(mk));
            nAtoms++;
          }
  }
  // exact circle test: circle through P0,P1,P2; test P3
  function onCircle(p0, p1, p2, x, y) {
    const [x0, y0] = p0, [x1, y1] = p1, [x2, y2] = p2;
    const s0 = x0 * x0 + y0 * y0, s1 = x1 * x1 + y1 * y1, s2 = x2 * x2 + y2 * y2;
    const D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0);
    const un = (s2 - s0) * (y1 - y0) - (s1 - s0) * (y2 - y0);
    const vn = (s1 - s0) * (x2 - x0) - (s2 - s0) * (x1 - x0);
    const wn = -(s0 * (x1 * y2 - y1 * x2) - x0 * (s1 * y2 - y1 * s2) + y0 * (s1 * x2 - x1 * s2));
    return D * (x * x + y * y) + un * x + vn * y + wn === 0;
  }
  // enumerate midpoint-aligned family
  const rowPairs = [[0, 1], [0, 2], [1, 2]];
  let T = 0, cocirc = 0, inCatalog = 0;
  for (const [r1, r2] of rowPairs) {
    for (let a = 0; a < m; a++)
      for (let b = a + 1; b < m; b++) {
        const s = a + b;
        for (let c = 0; c < m; c++) {
          const d = s - c;
          if (d <= c || d >= m) continue;
          T++;
          const ok = onCircle([a, r1], [b, r1], [c, r2], d, r2) || onCircle([a, r1], [b, r1], [d, r2], c, r2);
          if (ok) cocirc++;
          const mk = [0, 0, 0];
          mk[r1] |= (1 << a) | (1 << b);
          mk[r2] |= (1 << c) | (1 << d);
          if (atomSet.has(atomKey(mk))) inCatalog++;
        }
      }
  }
  const C3m3 = (3 * m) * (3 * m - 1) * (3 * m - 2) / 6;
  out.push({
    m, atoms: nAtoms, trapezoids: T, cocircular_verified: cocirc, in_catalog: inCatalog,
    all_cocircular: cocirc === T, all_in_catalog: inCatalog === T,
    trap_share: T / nAtoms, maxK, k_le_6: maxK <= 6,
    bound_34C3m3: Math.floor(0.75 * C3m3), n_le_bound: nAtoms <= 0.75 * C3m3
  });
  console.error(JSON.stringify(out[out.length - 1]));
}
console.log(JSON.stringify(out));
