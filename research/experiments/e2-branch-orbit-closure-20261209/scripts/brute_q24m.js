// brute_q24m.js: complete enumeration of forbidden quads (concyclic OR collinear, exact BigInt)
// in B(2,4,m) for small m, plus breakdown of the same-x-plane 1+1+1+1 concyclic subclass.
// Purpose: (a) verify Q(2,4,4)=808 published value independently;
//           (b) determine whether the trapezoid family (0,s,s,0) [concyclic, non-collinear,
//               same-plane 1+1+1+1, (w,r)=(0,0) degenerate locus] is part of the true count,
//               and hence whether the published E2 point census (which excludes it) is complete.
// All geometry exact via BigInt rationals. Independent of any published formula.
'use strict';

// points of B(2,4,m): (x,y,z), x in {0,1}, y in {0,1,2,3}, z in [0,m)
function allPoints(m) {
  const pts = [];
  for (let x = 0; x < 2; x++) for (let y = 0; y < 4; y++) for (let z = 0; z < m; z++) pts.push([B(x), B(y), B(z)]);
  return pts;
}

// exact concyclicity of 4 points in 3D: they are concyclic iff coplanar AND the 4 coplanar points
// lie on a circle. Collinear 4 points: also forbidden (line). We test:
//   collinear: all cross products zero (rank <= 1 of difference vectors)
//   concyclic (non-collinear): coplanar (rank <= 2) and, in the plane, the circle through
//   p0,p1,p2 passes p3. Use the 4x4 determinant |x^2+y^2+z^2, x, y, z, 1| = 0 for cospherical...
//   but in 3D that tests COSPHERICAL, not concyclic. For coplanar points, cospherical == concyclic
//   (a sphere intersects the plane in a circle). And 4 coplanar points are cospherical iff
//   concyclic OR collinear (degenerate circle). So:
//   forbidden(concyclic-or-collinear) <=> coplanar AND (cospherical-or-collinear).
//   Simpler exact test: coplanar via triple product; then in-plane concyclicity via the plane
//   2D determinant with an in-plane basis (exact BigInt).
// We implement: coplanar = triple(p1-p0, p2-p0, p3-p0) == 0.
// If coplanar and non-collinear: build in-plane coordinates (u,v) exactly:
//   e1 = p1-p0, e2 = p2-p0, n = e1 x e2 (nonzero since not collinear triple... careful:
//   non-collinear 4 points can still have p1-p0 parallel p2-p0? no: if all four collinear then
//   every difference parallel. If not all collinear, some pair of difference vectors is
//   non-parallel.) We pick any two non-parallel difference vectors, orthonormalize is not needed:
//   concyclicity is preserved under ANY invertible affine map of the plane? NO - circles are not
//   preserved under general affine maps! We need a rigid (or similarity) in-plane coordinate.
//   Instead: use the "cospherical in plane" trick: 4 coplanar points are concyclic or collinear
//   iff cospherical. Cospherical test: determinant of 5x5 [[|p|^2, px, py, pz, 1], ...] = 0
//   (sphere through 4 points exists always; 5th... no wait, 4 points always cospherical unless
//   coplanar-non-concyclic... hmm: through any 4 non-coplanar points there is a unique sphere.
//   4 COPLANAR points: a sphere containing them exists iff they are concyclic or collinear.
//   So test: solve for sphere (a, center c, radius) through p0..p3: |pi|^2 - 2 c.pi + |c|^2 - R^2 = 0.
//   Let u = -2c, w = |c|^2 - R^2: |pi|^2 + u.pi + w = 0 for i=0..3. Linear system in (u1,u2,u3,w).
//   4 equations, 4 unknowns. If coplanar: the system matrix has rank <= 3 (differences lie in a
//   2-plane): singular. Consistent (solution exists) <=> concyclic-or-collinear.
//   Exact test: solve via BigInt Gaussian elimination; consistent iff rank(augmented) == rank(matrix).
'use strict';
const B = BigInt;
function cross(a, b) { return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]; }
function dot(a, b) { return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; }
function sub(a, b) { return [a[0]-b[0], a[1]-b[1], a[2]-b[2]]; }

// rank of BigInt matrix via fraction-free Gaussian elimination (integer row ops, gcd-free)
function rankB(mat) {
  const m = mat.map(r => r.slice());
  const rows = m.length, cols = m[0].length;
  let r = 0;
  for (let c = 0; c < cols && r < rows; c++) {
    let piv = -1;
    for (let i = r; i < rows; i++) if (m[i][c] !== 0n) { piv = i; break; }
    if (piv < 0) continue;
    [m[r], m[piv]] = [m[piv], m[r]];
    for (let i = r + 1; i < rows; i++) {
      while (m[i][c] !== 0n) {
        const f = m[i][c] / m[r][c];
        for (let j = c; j < cols; j++) m[i][j] -= f * m[r][j];
        if (m[i][c] !== 0n) [m[i], m[r]] = [m[r], m[i]];
      }
    }
    r++;
  }
  return r;
}

function quadForbidden(p0, p1, p2, p3) {
  // collinear?
  const e1 = sub(p1, p0), e2 = sub(p2, p0), e3 = sub(p3, p0);
  const n = cross(e1, e2);
  const collinear = dot(n, n) === 0n && dot(cross(e1, e3), cross(e1, e3)) === 0n;
  if (collinear) return { forbidden: true, kind: 'line' };
  // coplanar?
  const triple = dot(n, e3);
  if (triple !== 0n) return { forbidden: false, kind: 'noncoplanar' };
  // coplanar non-collinear: concyclic <=> sphere system consistent
  const rows = [p0, p1, p2, p3].map(p => {
    const n2 = dot(p, p);
    return [p[0], p[1], p[2], 1n, n2]; // unknowns u1,u2,u3,w ; eq: u.p + w + |p|^2 = 0
  });
  const A = rows.map(r => r.slice(0, 4));
  const rA = rankB(A);
  const rAug = rankB(rows);
  if (rAug === rA) return { forbidden: true, kind: 'circle' };
  return { forbidden: false, kind: 'coplanar-nonconcyclic' };
}

function brute(m) {
  const pts = allPoints(m);
  const n = pts.length;
  let total = 0, byKind = { line: 0, circle: 0 };
  // same-x-plane 1+1+1+1 concyclic (non-collinear) count and trapezoid detection
  let sp1111circle = 0, sp1111trap = 0, sp1111line = 0;
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) for (let d = c + 1; d < n; d++) {
    const q = [pts[a], pts[b], pts[c], pts[d]];
    const res = quadForbidden(q[0], q[1], q[2], q[3]);
    if (!res.forbidden) continue;
    total++;
    byKind[res.kind]++;
    // classify: same x-plane? distinct y columns 1+1+1+1?
    const xs = new Set(q.map(p => p[0].toString()));
    const ys = q.map(p => p[1].toString());
    if (xs.size === 1 && new Set(ys).size === 4) {
      if (res.kind === 'circle') {
        sp1111circle++;
        // trapezoid? heights (0,s,s,0)-shaped: normalize by min z, check pattern
        const zs = q.slice().sort((u, v) => (u[1] < v[1] ? -1 : u[1] > v[1] ? 1 : 0)).map(p => p[2]);
        const mn = zs.reduce((x, y) => x < y ? x : y);
        const h = zs.map(z => z - mn);
        if (h[1] === h[2] && h[0] === 0n && h[3] === 0n) sp1111trap++;
      } else sp1111line++;
    }
  }
  return { m, n, total, byKind, sp1111circle, sp1111trap, sp1111line };
}

for (const m of [2, 3, 4]) {
  const r = brute(m);
  console.log(`B(2,4,${r.m}): points=${r.n} Q=${r.total} (line=${r.byKind.line} circle=${r.byKind.circle}) | same-plane-1111: circle=${r.sp1111circle} (trapezoid-pattern=${r.sp1111trap}) line=${r.sp1111line}`);
}
