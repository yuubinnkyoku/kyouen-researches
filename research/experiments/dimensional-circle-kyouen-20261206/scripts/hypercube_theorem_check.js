// hypercube_theorem_check.js — machine verification of the bridge proposition on
// the binary hypercube: for d=1..D (default 6), every C(2^d,4) quadruple of distinct
// points of {0,1}^d is tested by TWO independent criteria:
//   (A) circle geometry:  quadForbidden (concyclic or collinear, exact integer test)
//   (B) rectangle:        some pairing of the 4 points into 2 pairs has equal integer
//                         coordinate sums (diagonals share the midpoint) — by the
//                         cube structure this is exactly the non-degenerate rectangle
//                           {v, v+a, v+b, v+a+b}, a.b = 0, a,b != 0.
// The proposition (coplanar <=> rectangle by K0545; a circle is planar; a rectangle
// is cyclic; no 3 collinear points in the cube) predicts (A) <=> (B), no collinear
// quads at all, and the rectangle count equal to K0545's closed form
//   R_d = 2^(d-3) * (3^d - 2^(d+1) + 1).
//
// Usage: node hypercube_theorem_check.js [D]   (default 6)

'use strict';
const { quadForbidden } = require('./quad_geometry.js');

function coordOf(x, d) { return Array.from({ length: d }, (_, i) => (x >> i) & 1); }

function main() {
  const D = parseInt(process.argv[2] || '6', 10);
  const out = [];
  for (let d = 1; d <= D; d++) {
    const N = 1 << d;
    const pts = Array.from({ length: N }, (_, x) => coordOf(x, d));
    let quads = 0, forbidden = 0, rectangles = 0, both = 0, collinear = 0, mismatches = 0;
    const sumEq = (p, q, r, s) => { for (let i = 0; i < d; i++) if (p[i] + s[i] !== q[i] + r[i]) return false; return true; };
    for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) for (let l = k + 1; l < N; l++) {
      quads++;
      const A = pts[i], B = pts[j], C = pts[k], E = pts[l];
      const f = quadForbidden(A, B, C, E);
      const u = B.map((x, t) => x - A[t]), v = C.map((x, t) => x - A[t]), w = E.map((x, t) => x - A[t]);
      let lin = true;
      outer: for (let t1 = 0; t1 < d; t1++) for (let t2 = t1 + 1; t2 < d; t2++) {
        if (u[t1] * v[t2] - u[t2] * v[t1] !== 0 || u[t1] * w[t2] - u[t2] * w[t1] !== 0) { lin = false; break outer; }
      }
      if (lin) collinear++;
      const r = sumEq(A, B, C, E) || sumEq(A, C, B, E) || sumEq(A, B, E, C);
      if (f) forbidden++;
      if (r) rectangles++;
      if (f && r) both++;
      if (f !== r) mismatches++;
    }
    const Rd = Math.pow(2, d - 3) * (Math.pow(3, d) - Math.pow(2, d + 1) + 1);
    out.push({
      d, N, quads, forbidden, rectangles, forbidden_and_rectangle: both,
      collinear_quads: collinear, mismatches,
      rectangles_match_closed_form: rectangles === Rd,
      status: (mismatches === 0 && rectangles === Rd && collinear === 0) ? 'PASS' : 'FAIL',
    });
  }
  console.log(JSON.stringify({ theorem_check: out }, null, 1));
}
main();
