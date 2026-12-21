// catalog_verify_full.js — complete independent verification of a box catalog.
// Enumerates ALL 4-subsets of the box with the catalog-free quad_forbidden
// criterion (identical logic to the published witness_check.py, integer
// arithmetic since all coordinates are integers):
//   forbidden ⟺ collinear (or duplicate) OR all four 3x3 minors of the
//   3x4 matrix [u0 u1 u2 s] vanish (lifted affine dependence = common circle).
// Usage: node catalog_verify_full.js <catalog.json>
// Output: JSON report on stdout.
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const [a, b, c] = cat.box;
const N = cat.n_points;
const px = new Int8Array(N), py = new Int8Array(N), pz = new Int8Array(N);
for (let i = 0; i < N; i++) {
  px[i] = i % a; py[i] = Math.floor(i / a) % b; pz[i] = Math.floor(i / (a * b));
}
function det3(m) {
  return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
    - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
    + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
}
function crossZero(u, v) {
  return u[1] * v[2] === u[2] * v[1] && u[2] * v[0] === u[0] * v[2] && u[0] * v[1] === u[1] * v[0];
}
function quadForbidden(q0, q1, q2, q3) {
  const P = [q0, q1, q2, q3];
  const u = [];
  const s = [];
  for (let j = 1; j < 4; j++) {
    u.push([px[P[j]] - px[P[0]], py[P[j]] - py[P[0]], pz[P[j]] - pz[P[0]]]);
    s.push(px[P[j]] * px[P[j]] + py[P[j]] * py[P[j]] + pz[P[j]] * pz[P[j]]
      - px[P[0]] * px[P[0]] - py[P[0]] * py[P[0]] - pz[P[0]] * pz[P[0]]);
  }
  const nz = u.filter(x => x[0] !== 0 || x[1] !== 0 || x[2] !== 0);
  if (nz.length === 0) return true;                       // duplicates
  if (u.every(x => crossZero(nz[0], x))) return true;      // collinear
  const cols = [0, 1, 2].map(k => [u[0][k], u[1][k], u[2][k]]).concat([s]);
  for (let drop = 0; drop < 4; drop++) {
    const m = [];
    for (let r = 0; r < 3; r++) {
      m.push([0, 0, 0]);
      let t = 0;
      for (let cidx = 0; cidx < 4; cidx++) {
        if (cidx === drop) continue;
        m[r][t++] = cols[cidx][r];
      }
    }
    if (det3(m) !== 0) return false;
  }
  return true;
}
const found = [];
const idx = [0, 1, 2, 3];
let total = 0;
for (let i0 = 0; i0 < N - 3; i0++) for (let i1 = i0 + 1; i1 < N - 2; i1++)
  for (let i2 = i1 + 1; i2 < N - 1; i2++) for (let i3 = i2 + 1; i3 < N; i3++) {
    total++;
    if (quadForbidden(i0, i1, i2, i3)) found.push(i0 * N * N * N + i1 * N * N + i2 * N + i3);
  }
const catSet = new Set(cat.quads.map(q => q[0] * N * N * N + q[1] * N * N + q[2] * N + q[3]));
let missing = 0, extra = 0;
const missEx = [], extraEx = [];
for (const k of found) if (!catSet.has(k)) { missing++; if (missEx.length < 5) missEx.push(k); }
for (const k of catSet) if (!found.includes(k)) { }
// found is sorted; compare via set
const foundSet = new Set(found);
for (const k of catSet) if (!foundSet.has(k)) { extra++; if (extraEx.length < 5) extraEx.push(k); }
const report = {
  box: cat.box, n_points: N, quads_enumerated: total,
  forbidden_found: found.length, catalog_quads: cat.quads.length,
  catalog_claims: cat.n_forbidden_quads,
  missing_from_catalog: missing, extra_in_catalog: extra,
  missing_examples: missEx, extra_examples: extraEx,
  verdict: (missing === 0 && extra === 0 && found.length === cat.quads.length) ? 'MATCH' : 'MISMATCH',
};
console.log(JSON.stringify(report, null, 1));
