// check_sum2_lemma.js — machine verification of the cross-row pair-sum lemma (2D).
//
// Lemma (cross-row pair-sum, general a x m):
//   In the grid {0..a-1} x {0..m-1}, take two distinct rows y1 != y2 and pairs
//   {x1,x2} in row y1, {x3,x4} in row y2 (x1!=x2, x3!=x4). The 4 points
//   P1=(x1,y1),P2=(x2,y1),P3=(x3,y2),P4=(x4,y2) are concyclic
//   <=>  x1+x2 == x3+x4.
//   Proof (=>): the unique circle through P1,P2,P3 (non-collinear) has its
//   center on the perpendicular bisector of chord P1P2, i.e. on the vertical
//   line x=(x1+x2)/2, and on x=(x3+x4)/2; same center => sums equal.
//   (<=): equal sums put the center candidate on the common vertical line
//   x=c; equating squared radii of the two chords gives a linear equation in
//   the y-coordinate of the center (y1 != y2), always solvable; the solution
//   is a genuine circle (chord length > 0).
//
// Corollary (2D budget): Sum2 sets of the rows of any safe set are pairwise
//   disjoint subsets of [1, 2m-3]; hence with t rows of size 3 and u rows of
//   size 2, 3t+u <= 2m-3, so
//   K_2D(a,m) <= max{ a+2t+u : 3t+u <= 2m-3, t+u <= a }  (and trivially <= 3a).
//
// This script verifies, by brute force with exact integer arithmetic:
//  L1: for a list of boxes, EVERY cross-row 2+2 4-subset satisfies
//      concyclic <=> pairsum equal (both directions counted).
//      Concyclicity is decided independently (circumcenter linear solve),
//      not via quad_geometry.js.
//  L2: for published plane witnesses (k2d_*.json), the Sum2 sets of rows are
//      pairwise disjoint, and row sizes are <= 3.
//  L3: budget bound >= exact capacity for every box with a known exact value.
'use strict';
const fs = require('fs');

// exact concyclicity of 4 points, no 3 collinear assumed handled by caller
function concyclicExact(p1, p2, p3, p4) {
  // circumcenter of p1,p2,p3: solve
  // 2cx(x2-x1)+2cy(y2-y1) = x2^2+y2^2-x1^2-y1^2
  // 2cx(x3-x1)+2cy(y3-y1) = x3^2+y3^2-x1^2-y1^2
  const a11 = 2 * (p2[0] - p1[0]), a12 = 2 * (p2[1] - p1[1]);
  const a21 = 2 * (p3[0] - p1[0]), a22 = 2 * (p3[1] - p1[1]);
  const b1 = (p2[0] * p2[0] + p2[1] * p2[1]) - (p1[0] * p1[0] + p1[1] * p1[1]);
  const b2 = (p3[0] * p3[0] + p3[1] * p3[1]) - (p1[0] * p1[0] + p1[1] * p1[1]);
  const det = a11 * a22 - a12 * a21;
  if (det === 0) return { cyc: false, reason: 'collinear_triple' };
  // cx = (b1*a22 - b2*a12)/det, cy = (a11*b2 - a21*b1)/det  (rationals)
  // check |p4-c|^2 == |p1-c|^2 :
  // (p4x-cx)^2+(p4y-cy)^2 - (p1x-cx)^2-(p1y-cy)^2 == 0
  // multiply by det^2 and expand with integer arithmetic.
  const nx = b1 * a22 - b2 * a12; // cx * det
  const ny = a11 * b2 - a21 * b1; // cy * det
  const D = det * det;
  // diff * det^2 = (p4x^2-p1x^2 + p4y^2-p1y^2)*det^2 - 2*nx*(p4x-p1x)*det - 2*ny*(p4y-p1y)*det
  const diffx = p4[0] * p4[0] - p1[0] * p1[0];
  const diffy = p4[1] * p4[1] - p1[1] * p1[1];
  const val = (diffx + diffy) * D - 2 * nx * (p4[0] - p1[0]) * det - 2 * ny * (p4[1] - p1[1]) * det;
  return { cyc: val === 0, reason: 'ok' };
}

function checkBox(a, m) {
  // enumerate all cross-row 2+2 subsets: rows y1<y2, x-pairs in each row
  let n = 0, violFwd = 0, violBwd = 0, collinearTriples = 0;
  for (let y1 = 0; y1 < m; y1++) {
    for (let y2 = y1 + 1; y2 < m; y2++) {
      for (let x1 = 0; x1 < a; x1++) for (let x2 = x1 + 1; x2 < a; x2++) {
        for (let x3 = 0; x3 < a; x3++) for (let x4 = x3 + 1; x4 < a; x4++) {
          n++;
          const P1 = [x1, y1], P2 = [x2, y1], P3 = [x3, y2], P4 = [x4, y2];
          const res = concyclicExact(P1, P2, P3, P4);
          if (res.reason === 'collinear_triple') { collinearTriples++; continue; }
          const sumsEqual = (x1 + x2) === (x3 + x4);
          if (res.cyc && !sumsEqual) violFwd++;
          if (!res.cyc && sumsEqual) violBwd++;
        }
      }
    }
  }
  return { a, m, subsets: n, collinear_triples: collinearTriples, viol_concyclic_sums_differ: violFwd, viol_sums_equal_not_concyclic: violBwd };
}

function budgetBound(a, m) {
  // K_2D(a,m) <= min over both orientations of (rows + 2t + u) with
  // 3t+u <= 2*width-3, t+u <= rows. Orientation 1: width=a, rows=m.
  // Orientation 2: width=m, rows=a (transpose symmetry).
  function one(width, rows) {
    let best = 0, arg = null;
    for (let t = 0; t <= rows; t++) for (let u = 0; t + u <= rows; u++) {
      if (3 * t + u <= 2 * width - 3) {
        const tot = rows + 2 * t + u;
        if (tot > best) { best = tot; arg = { t, u }; }
      }
    }
    return { bound: best, t: arg.t, u: arg.u };
  }
  const o1 = one(a, m), o2 = one(m, a);
  const cap = 3 * Math.min(a, m);
  const best = Math.min(cap, o1.bound, o2.bound);
  return { bound: best, cap, o1, o2 };
}

function main() {
  const boxes = [[2, 5], [2, 6], [2, 8], [3, 4], [3, 5], [3, 6], [3, 7], [3, 9], [4, 5], [4, 6], [4, 7], [4, 8], [5, 7], [5, 8]];
  const L1 = boxes.map(([a, m]) => checkBox(a, m));
  // L2: witnesses
  const witFiles = process.argv.slice(2);
  const L2 = witFiles.map(f => {
    const j = JSON.parse(fs.readFileSync(f, 'utf8'));
    const [a, m] = j.box; const pts = j.witness;
    const rows = new Map();
    for (const id of pts) { const x = id % a, y = Math.floor(id / a); if (!rows.has(y)) rows.set(y, []); rows.get(y).push(x); }
    let maxRow = 0, badRow = 0;
    const sum2 = new Map();
    let collisions = 0;
    for (const [y, xs] of rows) {
      maxRow = Math.max(maxRow, xs.length);
      if (xs.length > 3) badRow++;
      const s = new Set();
      for (let i = 0; i < xs.length; i++) for (let k = i + 1; k < xs.length; k++) {
        const v = xs[i] + xs[k];
        if (s.has(v)) collisions++; // within-row collision impossible for size<=3, count anyway
        s.add(v);
        if (sum2.has(v)) collisions++; // cross-row collision => forbidden by lemma
      }
      for (const v of s) sum2.set(v, y);
    }
    return { file: f, box: j.box, size: pts.length, max_row: maxRow, rows_gt3: badRow, sum2_collisions: collisions, budget_used: sum2.size };
  });
  // L3: budget bound vs known exact values
  const known = [[2, 2, 3], [2, 3, 4], [2, 4, 5], [2, 5, 6], [2, 12, 6], [3, 4, 6], [3, 5, 7], [3, 6, 8], [3, 7, 9], [3, 9, 9], [3, 10, 9], [4, 5, 9], [4, 6, 9], [4, 7, 10], [4, 8, 11], [4, 9, 12], [5, 7, 11], [5, 8, 12], [5, 9, 13], [5, 10, 14], [4, 4, 7], [5, 5, 9], [5, 6, 10], [6, 6, 11], [6, 7, 13]];
  const L3 = known.map(([a, m, cap]) => {
    const bb = budgetBound(a, m);
    return { a, m, exact: cap, budget_bound: bb.bound, t: bb.t, u: bb.u, ok: bb.bound >= cap, tight: bb.bound === cap };
  });
  const report = {
    lemma: 'cross-row pair-sum (2D, general a x m): concyclic <=> pair sums equal',
    L1_boxes: L1,
    L1_pass: L1.every(r => r.viol_concyclic_sums_differ === 0 && r.viol_sums_equal_not_concyclic === 0 && r.collinear_triples === 0),
    L2_witnesses: L2,
    L2_pass: L2.every(r => r.sum2_collisions === 0 && r.rows_gt3 === 0),
    L3_budget_vs_exact: L3,
    L3_pass: L3.every(r => r.ok),
  };
  console.log(JSON.stringify(report, null, 1));
}
main();
