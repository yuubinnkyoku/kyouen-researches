// indep_geom_check.js — independent geometric verification of the 7 transport-pin
// witnesses in the embedgen-fix kit. Two axes, both disjoint from the kit's
// Fraction circumcenter predicate and its rect_dihedral_boxes routine:
//   G1: forbidden-quad count via BigInt 4x4 determinant
//       det[[x^2+y^2, x, y, 1]] == 0  <=>  4 points concyclic OR collinear
//       (exact integer arithmetic, no division, no basis-point search)
//   G2: tight boxes = set of bounding boxes over the 8 explicit dihedral
//       transforms of the a x b board (rotation/reflection formulas written
//       out per transform, not the kit's bit-flag routine)
// Coordinate convention (kit): index = x*b + y, x in [0,a-1] (width a), y in [0,b-1].
'use strict';
const fs = require('fs');

function det4row(p, q, r, s) {
  // exact BigInt determinant of [[x^2+y^2, x, y, 1]] * 4 rows
  const row = (t) => [BigInt(t[0])*BigInt(t[0]) + BigInt(t[1])*BigInt(t[1]), BigInt(t[0]), BigInt(t[1]), 1n];
  const M = [row(p), row(q), row(r), row(s)];
  // Laplace expansion along the first column (entries x^2+y^2)
  let det = 0n;
  for (const i of [0,1,2,3]) {
    const sub = [];
    for (const j of [0,1,2,3]) if (j !== i) sub.push([M[j][1], M[j][2], M[j][3]]);
    const d3 = (m) => m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
                   - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
                   + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
    det += (i % 2 === 0 ? 1n : -1n) * M[i][0] * d3(sub);
  }
  return det;
}

function forbiddenCount(pts) {
  const n = pts.length;
  let bad = 0, total = 0;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++)
    for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
      total++;
      if (det4row(pts[i], pts[j], pts[k], pts[l]) === 0n) bad++;
    }
  return { bad, total };
}

function tightBoxes(pts, a, b) {
  // 8 explicit dihedral transforms of the a(wide) x b(tall) board
  const T = [
    (x, y) => [x, y],
    (x, y) => [a-1-x, y],
    (x, y) => [x, b-1-y],
    (x, y) => [a-1-x, b-1-y],
    (x, y) => [y, x],                 // transpose -> b x a board
    (x, y) => [b-1-y, x],
    (x, y) => [y, a-1-x],
    (x, y) => [b-1-y, a-1-x],
  ];
  const boxes = new Set();
  for (const f of T) {
    const q = pts.map(([x, y]) => f(x, y));
    const xs = q.map(p => p[0]), ys = q.map(p => p[1]);
    const w = Math.max(...xs) - Math.min(...xs) + 1;
    const h = Math.max(...ys) - Math.min(...ys) + 1;
    boxes.add(w <= h ? w + ',' + h : h + ',' + w);
  }
  return [...boxes].map(s => s.split(',').map(Number)).sort((p, q) => p[0]-q[0] || p[1]-q[1]);
}

const files = ['cal_77_14.json','cp5_7x9_16.json','cp5_7x12_18.json','cp5_8x9_17.json','ext88_8x8_15.json','extdiag_9x9_16.json','extras_32x32.json'];
const expected = {
  'cal_77_14.json': [[7,7]],
  'cp5_7x9_16.json': [[7,9],[9,7]],
  'cp5_7x12_18.json': [[7,12],[12,7]],
  'cp5_8x9_17.json': [[8,9],[9,8]],
  'ext88_8x8_15.json': [[8,8]],
  'extdiag_9x9_16.json': [[9,9]],
  'extras_32x32.json': [[31,32],[32,31]],
};
const FIXKIT = process.env.FIXKIT || '/home/user/kit_embedgen';
const results = {};
let allOk = true;
for (const f of files) {
  const d = JSON.parse(fs.readFileSync(FIXKIT + '/inputs/' + f, 'utf8'));
  const a = d.a, b = d.b;
  const pts = d.witness.map(i => [Math.floor(i / b), i % b]);
  const g1 = forbiddenCount(pts);
  const g2 = tightBoxes(pts, a, b);
  const exp = expected[f];
  // canonical comparison: the kit lists both orientations ((7,9) and (9,7));
  // we canonicalize each box to (min,max) and dedup on both sides.
  const canonSet = (arr) => [...new Set(arr.map(p => p[0] <= p[1] ? p[0] + ',' + p[1] : p[1] + ',' + p[0]))].sort();
  const boxOk = JSON.stringify(canonSet(g2)) === JSON.stringify(canonSet(exp));
  const ok = g1.bad === 0 && boxOk;
  if (!ok) allOk = false;
  results[f] = { a, b, T: d.T, nPts: pts.length, forbidden: g1.bad, quads: g1.total, boxes: g2, boxesOk: boxOk, ok };
}
if (process.env.VERBOSE) {
  for (const [f, r] of Object.entries(results))
    console.error(f, 'a=' + r.a + ' b=' + r.b + ' T=' + r.T, 'forbidden=' + r.forbidden + '/' + r.quads, 'boxes=' + JSON.stringify(r.boxes), r.boxesOk ? 'BOX-OK' : 'BOX-MISMATCH');
  console.error(allOk ? 'GEOM-INDEP-OK' : 'GEOM-INDEP-BAD');
}
process.stdout.write(JSON.stringify({ verdict: allOk ? 'GEOM-INDEP-OK' : 'GEOM-INDEP-BAD', witnesses: results }, null, 1) + '\n');
