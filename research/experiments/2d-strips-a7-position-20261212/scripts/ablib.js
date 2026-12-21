// ablib.js — generalized B(a,b,m) forbidden-quad generator + exact predicates.
// Curve q=4 game: forbidden = 4 distinct points on a common circle or line.
// Board B(a,b,m) = {0..a-1} x {0..b-1} x {0..m-1}, C = a*b vertical columns,
// column index = x*b + y.  Points as [x,y,z].
// Predicates copied verbatim (dimension-free) from the 33m kit quadgen.js
// (Ptolemy equality BigInt + rational circumcenter), which was calibrated
// against K1936 published quad counts for B(3,3,m), m=3..20.
'use strict';
function dsq(p, q) {
  const dx = p[0] - q[0], dy = p[1] - q[1], dz = p[2] - q[2];
  return dx * dx + dy * dy + dz * dz;
}
function ptolemyEq(a, b, c, d, e, f) {
  const L = e * f - a * b - c * d;
  if (L < 0) return false;
  const Lb = BigInt(L);
  return Lb * Lb === 4n * BigInt(a) * BigInt(b) * BigInt(c) * BigInt(d);
}
function forbidden4(p1, p2, p3, p4) {
  const a = dsq(p1, p2), b = dsq(p3, p4), c = dsq(p1, p4), d = dsq(p2, p3),
        e = dsq(p1, p3), f = dsq(p2, p4);
  return ptolemyEq(a, b, c, d, e, f)
      || ptolemyEq(a, b, e, f, c, d)
      || ptolemyEq(e, f, c, d, a, b);
}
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
function boardPoints(a, b, m) {
  const pts = [];
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) for (let z = 0; z < m; z++)
    pts.push([x, y, z]);
  return pts;
}
function colOf(p, b) { return p[0] * b + p[1]; }
// mode 'countall': all forbidden 4-subsets. mode 'feas': skip 4-in-column
// (never satisfiable with k_i<=3) and 3+1 splits (never forbidden: 3 vertical
// collinear points cannot share a circle; 4-collinear needs one column).
function genQuads(a, b, m, pred, mode) {
  const pts = boardPoints(a, b, m);
  const n = pts.length;
  const cols = pts.map(p => colOf(p, b));
  const quads = [];
  let count = 0;
  for (let i = 0; i < n; i++) {
    const ci = cols[i], p1 = pts[i];
    for (let j = i + 1; j < n; j++) {
      const cj = cols[j], p2 = pts[j];
      const ij = ci === cj;
      for (let k = j + 1; k < n; k++) {
        const ck = cols[k], p3 = pts[k];
        if (mode === 'feas' && ij && cj === ck) continue;
        for (let l = k + 1; l < n; l++) {
          const cl = cols[l], p4 = pts[l];
          if (mode === 'feas') {
            if (ci === cl) continue;
            if (cj === ck && ck === cl) continue;
            if (ij && cj === cl) continue;
          }
          if (pred(p1, p2, p3, p4)) {
            count++;
            if (mode !== 'countall')
              quads.push([[ci, p1[2]], [cj, p2[2]], [ck, p3[2]], [cl, p4[2]]]);
          }
        }
      }
    }
  }
  return { count, quads };
}
module.exports = { forbidden4, forbidden4_rat, genQuads, boardPoints, colOf, dsq };
