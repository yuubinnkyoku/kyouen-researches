// catalog_check2.js — fast integer-arithmetic port of catalog_check.py's
// independent geometry pipeline (3D collinearity via cross products;
// coplanarity via triple product; circumcenter solved explicitly, integer form
// of 2*C0.u4 == |u4|^2). Independent of quad_geometry.js (rank + 3x3 minors),
// same math as catalog_check.py (Fraction) but in exact float64 integer
// arithmetic (magnitudes < 2^53, verified in README).
// Usage: node catalog_check2.js <cat.json>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const [a, b, c] = cat.box;
const pts = [];
for (let z = 0; z < c; z++) for (let y = 0; y < b; y++) for (let x = 0; x < a; x++) pts.push([x, y, z]);
const N = pts.length;
if (N !== cat.n_points) throw new Error('point count mismatch');
function forbidden4(p1, p2, p3, p4) {
  const u2 = [p2[0]-p1[0], p2[1]-p1[1], p2[2]-p1[2]];
  const u3 = [p3[0]-p1[0], p3[1]-p1[1], p3[2]-p1[2]];
  const u4 = [p4[0]-p1[0], p4[1]-p1[1], p4[2]-p1[2]];
  const nx = u2[1]*u3[2]-u2[2]*u3[1], ny = u2[2]*u3[0]-u2[0]*u3[2], nz = u2[0]*u3[1]-u2[1]*u3[0];
  if (nx === 0 && ny === 0 && nz === 0) {
    // p1,p2,p3 collinear: all four collinear iff u4 parallel
    const cx = u2[1]*u4[2]-u2[2]*u4[1], cy = u2[2]*u4[0]-u2[0]*u4[2], cz = u2[0]*u4[1]-u2[1]*u4[0];
    return cx === 0 && cy === 0 && cz === 0;
  }
  if (nx*u4[0] + ny*u4[1] + nz*u4[2] !== 0) return false;
  // circumcenter C0 = (aa*w + bb*v)/nn, aa=|u2|^2/2, bb=|u3|^2/2,
  // n=u2 x u3, w=u3 x n, v=n x u2; on-circle iff 2*C0.u4 == |u4|^2
  // integer form: (|u2|^2 * w + |u3|^2 * v).u4 == |u4|^2 * nn
  const q2 = u2[0]*u2[0]+u2[1]*u2[1]+u2[2]*u2[2];
  const q3 = u3[0]*u3[0]+u3[1]*u3[1]+u3[2]*u3[2];
  const nn = nx*nx + ny*ny + nz*nz;
  // w = u3 x n
  const wx = u3[1]*nz-u3[2]*ny, wy = u3[2]*nx-u3[0]*nz, wz = u3[0]*ny-u3[1]*nx;
  // v = n x u2
  const vx = ny*u2[2]-nz*u2[1], vy = nz*u2[0]-nx*u2[2], vz = nx*u2[1]-ny*u2[0];
  const lhs = q2*(wx*u4[0]+wy*u4[1]+wz*u4[2]) + q3*(vx*u4[0]+vy*u4[1]+vz*u4[2]);
  const rhs = (u4[0]*u4[0]+u4[1]*u4[1]+u4[2]*u4[2]) * nn;
  return lhs === rhs;
}
let mine = 0, tested = 0;
const mineSet = new Set();
for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++) {
  tested++;
  if (forbidden4(pts[i], pts[j], pts[k], pts[l])) { mine++; mineSet.add(i + ',' + j + ',' + k + ',' + l); }
}
let onlyMine = 0, onlyTheirs = 0;
const theirs = new Set();
for (const q of cat.quads) theirs.add(q.join(','));
for (const s of mineSet) if (!theirs.has(s)) onlyMine++;
for (const s of theirs) if (!mineSet.has(s)) onlyTheirs++;
console.log(JSON.stringify({
  box: cat.box, n_points: N, subsets_tested: tested,
  js_forbidden: mine, catalog_forbidden: theirs.size,
  only_in_js: onlyMine, only_in_catalog: onlyTheirs,
  sets_equal: onlyMine === 0 && onlyTheirs === 0,
}));