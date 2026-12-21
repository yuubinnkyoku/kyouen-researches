// ablib.js — shared library for the (a,b)-box column-full saturation study.
// Game: q=4 curve game on B(a,b,m) = {0..a-1} x {0..b-1} x {0..m-1}.
// Forbidden: 4 distinct points concyclic or collinear (Ptolemy equality).
//
// Quad classification for a configuration with k_i <= 3 stones per column
// (universal, paper-proved in the kit README):
//   4+0 (vertical): impossible since k_i <= 3.
//   3+1: 3 stones on a vertical line are never concyclic/collinear with a 4th.
//   2+2: the two columns are always coplanar; cyclic iff isosceles trapezoid
//        iff equal pair sums (the rectangle special case also has equal sums),
//        so pair-sum injectivity (P1) excludes ALL 2+2 quads.
//   2+1+1: coplanarity determinant reduces to Delta*(a1-a2) where Delta is the
//        3x3 det of the three column feet => coplanar iff feet collinear
//        (grid line). So these live in walls over grid lines with >=3 feet.
//   1+1+1+1: coplanarity is a nontrivial LINEAR condition
//        z1*K1 + z2*K2 + z3*K3 + z4*K4 = 0 on the four heights
//        (K_i = signed 3x3 det of the other three feet, augmented with 1),
//        NOT restricted to grid lines. If all K_i = 0 (feet collinear) the
//        quad lies in a wall (covered by wall enumeration).
// Hence the explicit quad set for a column-full search =
//   (A) all in-wall quads using >= 3 distinct feet (walls over grid lines
//       with >= 3 feet), plus
//   (B) all 4-column quads with not-all-zero K (feet not collinear).
// 2+2 quads are excluded everywhere (P1 handles them exactly).
'use strict';

// ---- exact Ptolemy predicate (Number-exact for our box sizes) ----
// max dsq <= 4^2+4^2+38^2 = 1476 for all boxes used here, so L^2 and 4abcd
// stay far below 2^53: every intermediate is an exact integer in double.
function dsq3(p, q) {
  const dx = p[0] - q[0], dy = p[1] - q[1], dz = p[2] - q[2];
  return dx * dx + dy * dy + dz * dz;
}
function ptolemyEqN(a, b, c, d, e, f) {
  const L = e * f - a * b - c * d;
  if (L < 0) return false;
  return L * L === 4 * a * b * c * d;
}
function forbidden4(p1, p2, p3, p4) {
  const a = dsq3(p1, p2), b = dsq3(p3, p4), c = dsq3(p1, p4), d = dsq3(p2, p3),
        e = dsq3(p1, p3), f = dsq3(p2, p4);
  return ptolemyEqN(a, b, c, d, e, f)
      || ptolemyEqN(a, b, e, f, c, d)
      || ptolemyEqN(e, f, c, d, a, b);
}

// ---- second independent predicate: rational circumcenter (BigInt) ----
function sub3(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
function dot3(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
function cross3(a, b) {
  return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
}
function concyclic4_rational(p1, p2, p3, p4) {
  const u = sub3(p2, p1), v = sub3(p3, p1);
  const n = cross3(u, v);
  if (n[0] === 0 && n[1] === 0 && n[2] === 0) return false;
  const uu = BigInt(dot3(u, u)), vv = BigInt(dot3(v, v)), uv = BigInt(dot3(u, v));
  const det = uu * vv - uv * uv;
  const sN = vv * (uu - uv), tN = uu * (vv - uv);
  const w = [sN * BigInt(u[0]) + tN * BigInt(v[0]),
             sN * BigInt(u[1]) + tN * BigInt(v[1]),
             sN * BigInt(u[2]) + tN * BigInt(v[2])];
  const d41 = sub3(p4, p1);
  const p4sq = BigInt(dot3(p4, p4)), p1sq = BigInt(dot3(p1, p1));
  const val = 2n * det * (p4sq - p1sq)
            - 4n * det * BigInt(dot3(p1, d41))
            - 2n * (w[0] * BigInt(d41[0]) + w[1] * BigInt(d41[1]) + w[2] * BigInt(d41[2]));
  return val === 0n;
}
function collinear4(p1, p2, p3, p4) {
  const u = sub3(p2, p1), v = sub3(p3, p1), w = sub3(p4, p1);
  const a = cross3(u, v), b = cross3(u, w);
  return (a[0] === 0 && a[1] === 0 && a[2] === 0 && b[0] === 0 && b[1] === 0 && b[2] === 0);
}
function forbidden4_rat(p1, p2, p3, p4) {
  if (collinear4(p1, p2, p3, p4)) return true;
  const perms = [[p1, p2, p3, p4], [p1, p2, p4, p3], [p1, p3, p4, p2], [p2, p3, p4, p1]];
  for (const [a, b, c, d] of perms) {
    const u = sub3(b, a), v = sub3(c, a), n = cross3(u, v);
    if (!(n[0] === 0 && n[1] === 0 && n[2] === 0)) {
      const w = sub3(d, a);
      const cop = BigInt(n[0]) * BigInt(w[0]) + BigInt(n[1]) * BigInt(w[1]) + BigInt(n[2]) * BigInt(w[2]);
      if (cop !== 0n) return false;
      return concyclic4_rational(a, b, c, d);
    }
  }
  return false;
}

// ---- grid lines with >= 3 feet ----
function gcd(x, y) { while (y) { const t = x % y; x = y; y = t; } return x; }
function gridLines(a, b) {
  const inside = (x, y) => x >= 0 && x < a && y >= 0 && y < b;
  const seen = new Set();
  const lines = [];
  for (let x1 = 0; x1 < a; x1++) for (let y1 = 0; y1 < b; y1++)
    for (let x2 = 0; x2 < a; x2++) for (let y2 = 0; y2 < b; y2++) {
      if (x1 === x2 && y1 === y2) continue;
      let dx = x2 - x1, dy = y2 - y1;
      const g = gcd(Math.abs(dx), Math.abs(dy)); dx /= g; dy /= g;
      if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
      let ax = x1, ay = y1;
      while (inside(ax - dx, ay - dy)) { ax -= dx; ay -= dy; }
      const key = ax + ',' + ay + ';' + dx + ',' + dy;
      if (seen.has(key)) continue;
      seen.add(key);
      const feet = [];
      let cx = ax, cy = ay;
      while (inside(cx, cy)) { feet.push([cx, cy]); cx += dx; cy += dy; }
      if (feet.length >= 3) lines.push({ feet, dx, dy, s2: dx * dx + dy * dy });
    }
  return lines;
}

const colOf = (a, b) => (x, y) => x * b + y;

// ---- (A) in-wall quads using >= 3 distinct feet ----
// Wall points: (footIndex i, height z), flat index p = i*m + z, foot(p) = (p/m)|0.
// 2D squared distance: (i-j)^2 * s2 + (z1-z2)^2 (exact integer).
function wallQuads(line, m, colFun) {
  const t = line.feet.length;
  const s2 = line.s2;
  const n = t * m;
  const foot = (p) => (p / m) | 0;
  const hgt = (p) => p % m;
  const quads = [];
  const footCol = line.feet.map(f => colFun(f[0], f[1]));
  const D = new Int32Array(n * n);
  for (let p = 0; p < n; p++) for (let q = 0; q < n; q++) {
    const du = foot(p) - foot(q), dz = hgt(p) - hgt(q);
    D[p * n + q] = du * du * s2 + dz * dz;
  }
  for (let i = 0; i < n; i++) {
    const fi = foot(i);
    for (let j = i + 1; j < n; j++) {
      const fj = foot(j);
      for (let k = j + 1; k < n; k++) {
        const fk = foot(k);
        let d3k = 1;
        if (fj !== fi) d3k++;
        if (fk !== fi && fk !== fj) d3k++;
        for (let l = k + 1; l < n; l++) {
          const fl = foot(l);
          const dc = (fl !== fi && fl !== fj && fl !== fk) ? d3k + 1 : d3k;
          if (dc < 3) continue;
          const A = D[i * n + j], B = D[k * n + l], C = D[i * n + l], Dd = D[j * n + k], E = D[i * n + k], F = D[j * n + l];
          if (!(ptolemyEqN(A, B, C, Dd, E, F) || ptolemyEqN(A, B, E, F, C, Dd) || ptolemyEqN(E, F, C, Dd, A, B))) continue;
          const ent = new Map();
          for (const p of [i, j, k, l]) {
            const g = footCol[foot(p)];
            ent.set(g, (ent.get(g) || 0) | (1 << hgt(p)));
          }
          if (ent.size < 3) continue; // 2+2 handled by pair sums
          quads.push([...ent.entries()].sort((u, v) => u[0] - v[0]));
        }
      }
    }
  }
  return quads;
}

// ---- (B) 4-column quads with feet not all collinear ----
// coplanarity: z1*K1 + z2*K2 + z3*K3 + z4*K4 = 0, K_i = (-1)^(i+3) * det3(other feet + 1-col)
function det3rows(r1, r2, r3) {
  return r1[0] * (r2[1] * r3[2] - r2[2] * r3[1])
       - r1[1] * (r2[0] * r3[2] - r2[2] * r3[0])
       + r1[2] * (r2[0] * r3[1] - r2[1] * r3[0]);
}
function quads4col(a, b, m, pts4col) {
  const ncols = a * b;
  const quads = [];
  for (let c1 = 0; c1 < ncols; c1++)
    for (let c2 = c1 + 1; c2 < ncols; c2++)
      for (let c3 = c2 + 1; c3 < ncols; c3++)
        for (let c4 = c3 + 1; c4 < ncols; c4++) {
          const cc = [c1, c2, c3, c4];
          const F = cc.map(c => pts4col[c]);
          const K = [
            det3rows([F[1][0], F[1][1], 1], [F[2][0], F[2][1], 1], [F[3][0], F[3][1], 1]),
            -det3rows([F[0][0], F[0][1], 1], [F[2][0], F[2][1], 1], [F[3][0], F[3][1], 1]),
            det3rows([F[0][0], F[0][1], 1], [F[1][0], F[1][1], 1], [F[3][0], F[3][1], 1]),
            -det3rows([F[0][0], F[0][1], 1], [F[1][0], F[1][1], 1], [F[2][0], F[2][1], 1]),
          ];
          if (K[0] === 0 && K[1] === 0 && K[2] === 0 && K[3] === 0) continue; // collinear feet: wall covers
          let s = 0;
          for (let i = 1; i < 4; i++) if (Math.abs(K[i]) > Math.abs(K[s])) s = i;
          const others = [0, 1, 2, 3].filter(i => i !== s);
          const Ks = K[s];
          const P = cc.map(c => [pts4col[c][0], pts4col[c][1], 0]);
          const o1 = others[0], o2 = others[1], o3 = others[2];
          for (let z1 = 0; z1 < m; z1++) {
            P[o1][2] = z1;
            const t1 = K[o1] * z1;
            for (let z2 = 0; z2 < m; z2++) {
              P[o2][2] = z2;
              const t2 = t1 + K[o2] * z2;
              for (let z3 = 0; z3 < m; z3++) {
                const num = -(t2 + K[o3] * z3);
                if (num % Ks !== 0) continue;
                const zs = num / Ks;
                if (zs < 0 || zs >= m) continue;
                P[o3][2] = z3; P[s][2] = zs;
                if (forbidden4(P[0], P[1], P[2], P[3])) {
                  quads.push([[cc[0], 1 << P[0][2]], [cc[1], 1 << P[1][2]], [cc[2], 1 << P[2][2]], [cc[3], 1 << P[3][2]]]);
                }
              }
            }
          }
        }
  return quads;
}

// All explicit quads for a column-full search (>=3 distinct columns, no 2+2).
function allExplicitQuads(a, b, m) {
  const colFun = colOf(a, b);
  const lines = gridLines(a, b);
  const pts4col = [];
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) pts4col.push([x, y]);
  const perLine = [];
  const seen = new Set();
  const quads = [];
  for (const line of lines) {
    const q = wallQuads(line, m, colFun);
    perLine.push({ feet: line.feet.length, s2: line.s2, count: q.length });
    for (const quad of q) {
      const key = quad.map(e => e[0] + ':' + e[1]).join('|');
      if (!seen.has(key)) { seen.add(key); quads.push(quad); }
    }
  }
  const q4 = quads4col(a, b, m, pts4col);
  for (const quad of q4) {
    const key = quad.map(e => e[0] + ':' + e[1]).join('|');
    if (!seen.has(key)) { seen.add(key); quads.push(quad); }
  }
  return { lines: perLine, quads, q4count: q4.length };
}

module.exports = {
  forbidden4, forbidden4_rat, collinear4, dsq3,
  gridLines, colOf, wallQuads, quads4col, allExplicitQuads,
};
