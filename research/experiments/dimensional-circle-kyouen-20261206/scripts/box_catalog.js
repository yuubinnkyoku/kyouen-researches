// box_catalog.js — forbidden-set catalog for the circle-4 game on a 3D box B(a,b,c).
//
// Forbidden = 4 distinct grid points on a common circle OR on a common line
// (the faithful 3D generalization of the planar q=4 kyouen rule).
//
// Circles: for every non-collinear triple, the circle through it is
//   { p in box : quad(p1,p2,p3,p) concyclic }  (exact integer test, quad_geometry.js)
//   keep those with >= 4 points.
// Lines: for every pair, the primitive-direction line through it; keep those with >= 4 points.
// Output: JSON {box, n_points, circles, lines, n_circles_ge4, n_lines_ge4,
//   circle_sizes, line_sizes, quads, n_forbidden_quads}
// (circles/lines as sorted space-joined point ids; quads as sorted id 4-tuples;
//  point id = x + a*(y + b*z)).
//
// Usage: node box_catalog.js <a> <b> <c>

'use strict';
const { quadForbidden } = require('./quad_geometry.js');

function main() {
  const a = parseInt(process.argv[2], 10);
  const b = parseInt(process.argv[3], 10);
  const c = parseInt(process.argv[4], 10);
  const pts = [];
  for (let z = 0; z < c; z++) for (let y = 0; y < b; y++) for (let x = 0; x < a; x++) pts.push([x, y, z]);
  const N = pts.length;

  // ---- circles: non-collinear triples -> circle point sets (dedup by sorted id tuple)
  const circleSets = new Map();
  const collinear3 = (i, j, k) => {
    const u = [pts[j][0] - pts[i][0], pts[j][1] - pts[i][1], pts[j][2] - pts[i][2]];
    const v = [pts[k][0] - pts[i][0], pts[k][1] - pts[i][1], pts[k][2] - pts[i][2]];
    return u[0] * v[1] - u[1] * v[0] === 0 && u[0] * v[2] - u[2] * v[0] === 0 && u[1] * v[2] - u[2] * v[1] === 0;
  };
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
    if (collinear3(i, j, k)) continue;
    const ids = [];
    for (let p = 0; p < N; p++) {
      if (p === i || p === j || p === k) { ids.push(p); continue; }
      if (quadForbidden(pts[i], pts[j], pts[k], pts[p])) ids.push(p);
    }
    if (ids.length >= 4) {
      ids.sort((x, y) => x - y);
      circleSets.set(ids.join(','), ids);
    }
  }

  // ---- lines: primitive direction through each pair; keep >= 4 box points
  const lineSets = new Map();
  const gcd = (x, y) => { x = Math.abs(x); y = Math.abs(y); while (y) { [x, y] = [y, x % y]; } return x; };
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
    let dx = pts[j][0] - pts[i][0], dy = pts[j][1] - pts[i][1], dz = pts[j][2] - pts[i][2];
    const g = gcd(gcd(dx, dy), dz) || 1;
    dx /= g; dy /= g; dz /= g;
    const ids = [];
    for (let t = 0; ; t++) {
      const x = pts[i][0] + t * dx, y = pts[i][1] + t * dy, z = pts[i][2] + t * dz;
      if (x < 0 || x >= a || y < 0 || y >= b || z < 0 || z >= c) break;
      ids.push(x + a * (y + b * z));
    }
    for (let t = -1; ; t--) {
      const x = pts[i][0] + t * dx, y = pts[i][1] + t * dy, z = pts[i][2] + t * dz;
      if (x < 0 || x >= a || y < 0 || y >= b || z < 0 || z >= c) break;
      ids.push(x + a * (y + b * z));
    }
    if (ids.length >= 4) {
      ids.sort((x, y) => x - y);
      lineSets.set(ids.join(','), ids);
    }
  }

  // ---- forbidden quads: all C(s,4) subsets of each circle / line (disjoint families:
  // a line meets a circle in <= 2 points; distinct circles through the same 4-set
  // coincide because 3 non-collinear points determine a circle)
  const quads = new Set();
  const addQuads = (ids) => {
    const n = ids.length;
    for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++)
      for (let r = q + 1; r < n; r++) for (let s = r + 1; s < n; s++)
        quads.add([ids[p], ids[q], ids[r], ids[s]].sort((x, y) => x - y).join(','));
  };
  const circles = [...circleSets.values()], lines = [...lineSets.values()];
  for (const s of circles) addQuads(s);
  for (const s of lines) addQuads(s);
  const circleSizes = {}, lineSizes = {};
  for (const s of circles) circleSizes[s.length] = (circleSizes[s.length] || 0) + 1;
  for (const s of lines) lineSizes[s.length] = (lineSizes[s.length] || 0) + 1;

  console.log(JSON.stringify({
    box: [a, b, c], n_points: N,
    n_circles_ge4: circles.length, n_lines_ge4: lines.length,
    circle_sizes: circleSizes, line_sizes: lineSizes,
    circles: circles.map(s => s.join(' ')),
    lines: lines.map(s => s.join(' ')),
    quads: [...quads].map(t => t.split(',').map(Number)),
    n_forbidden_quads: quads.size,
  }, null, 1));
}
main();
