// quad_geometry.js — exact integer test: are 4 distinct points of Z^d concyclic or collinear?
//
// Test (all-integer, exact):
//   Let u2=p2-p1, u3=p3-p1, u4=p4-p1, s_i = |p_i|^2 - |p_1|^2 (i=2,3,4).
//   The circumcenter system is  2 c . u_i = s_i  (i=2,3,4).
//   4 concyclic points are coplanar, so rank(u) <= 2 whenever they are concyclic.
//   forbidden  <=>  rank(u) <= 1  (collinear)
//          OR   all 3x3 minors of the 3x(d+1) matrix [u|s] vanish
//               (rank([u|s]) <= 2; with rank(u)=2 this is exactly consistency
//                of the circumcenter system => concyclic; rank(u)=3 forces a
//                nonzero u-only minor, so genuinely non-coplanar quads pass).
//
// All arithmetic is exact in JS Numbers (inputs are tiny: coords in [-6,6], d<=8,
// determinants far below 2^53).  A separate Python/Fraction verifier re-checks everything.

'use strict';

// 3x3 determinant of rows a,b,c (arrays of numbers), columns i,j,k
function det3(a, b, c, i, j, k) {
  return a[i] * (b[j] * c[k] - b[k] * c[j])
       - a[j] * (b[i] * c[k] - b[k] * c[i])
       + a[k] * (b[i] * c[j] - b[j] * c[i]);
}

// rank of up to 3 vectors (rows) over Q, computed exactly via 2x2/3x3 minors.
function rankRows(rows, d) {
  const m = rows.length;
  if (m === 0) return 0;
  if (rows.every(r => r.every(x => x === 0))) return 0;
  if (m === 1) return 1;
  let r2 = false;
  for (let i = 0; i < d && !r2; i++)
    for (let j = i + 1; j < d && !r2; j++)
      if (rows[0][i] * rows[1][j] - rows[0][j] * rows[1][i] !== 0) r2 = true;
  if (!r2) return 1;
  if (m === 2) return 2;
  for (let i = 0; i < d; i++)
    for (let j = i + 1; j < d; j++)
      for (let k = j + 1; k < d; k++)
        if (det3(rows[0], rows[1], rows[2], i, j, k) !== 0) return 3;
  return 2;
}

// main predicate: 4 distinct points (arrays of numbers), any dimension d
function quadForbidden(p1, p2, p3, p4) {
  const d = p1.length;
  const u = [p2.map((x, i) => x - p1[i]), p3.map((x, i) => x - p1[i]), p4.map((x, i) => x - p1[i])];
  const r = rankRows(u, d);
  if (r <= 1) return true; // collinear (or degenerate)
  if (r === 3) return false; // not coplanar => cannot be concyclic
  const n2 = (p) => p.reduce((s, x) => s + x * x, 0);
  const n1 = n2(p1);
  const rest = [p2, p3, p4];
  const M = [0, 1, 2].map(t => u[t].concat([n2(rest[t]) - n1]));
  for (let i = 0; i < d; i++)
    for (let j = i + 1; j <= d; j++)
      for (let k = j + 1; k <= d; k++)
        if (det3(M[0], M[1], M[2], i, j, k) !== 0) return false;
  return true;
}

module.exports = { det3, rankRows, quadForbidden };
