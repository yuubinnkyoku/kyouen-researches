// quadgen.js — B(3,3,m) forbidden-quad generator. v2 (Ptolemy predicate).
// Forbidden: 4 distinct points on a common circle or line.
// Predicate (exact, dimension-free): 4 distinct points are concyclic or collinear
//  <=> Ptolemy equality holds for one of the 3 diagonal pairings:
//     d13*d24 = d12*d34 + d14*d23   (E1)
//     d14*d23 = d12*d34 + d13*d24   (E2)
//     d12*d34 = d13*d24 + d14*d23   (E3)
// Squared exact form for E1: with a=d12^2,b=d34^2,c=d14^2,d=d23^2,e=d13^2,f=d24^2:
//     L = ef - ab - cd >= 0  and  L^2 = 4abcd   (BigInt)
'use strict';

function dsq(p, q) {
  const dx = p[0] - q[0], dy = p[1] - q[1], dz = p[2] - q[2];
  return dx * dx + dy * dy + dz * dz;
}

function ptolemyEq(a, b, c, d, e, f) {
  // pairing: sqrt(ef) = sqrt(ab) + sqrt(cd)
  const L = e * f - a * b - c * d; // <= ~1.5e10, exact in Number
  if (L < 0) return false;
  const Lb = BigInt(L);
  return Lb * Lb === 4n * BigInt(a) * BigInt(b) * BigInt(c) * BigInt(d);
}

function forbidden4(p1, p2, p3, p4) {
  const a = dsq(p1, p2), b = dsq(p3, p4), c = dsq(p1, p4), d = dsq(p2, p3),
        e = dsq(p1, p3), f = dsq(p2, p4);
  return ptolemyEq(a, b, c, d, e, f) // E1: d13 d24 = d12 d34 + d14 d23
      || ptolemyEq(a, b, e, f, c, d) // E2: d14 d23 = d12 d34 + d13 d24
      || ptolemyEq(e, f, c, d, a, b); // E3: d12 d34 = d13 d24 + d14 d23
}

// ---- second independent implementation: rational circumcenter ----
// (for cross-validation only; slower)
function sub3(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
function dot3(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
function cross3(a, b) {
  return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
}
// exact rational circumcenter-on-plane test: is p4 on the circle through p1,p2,p3?
// returns false when p1,p2,p3 collinear (caller handles all-collinear separately)
function concyclic4_rational(p1, p2, p3, p4) {
  const u = sub3(p2, p1), v = sub3(p3, p1);
  const n = cross3(u, v);
  if (n[0] === 0 && n[1] === 0 && n[2] === 0) return false; // p1p2p3 collinear
  // Solve O = p1 + s*u + t*v  with |O-p1|^2 = |O-p2|^2 = |O-p3|^2:
  //   2 s |u|^2 + 2 t u.v = |u|^2 ... (eq from p2)
  //   2 s u.v + 2 t |v|^2 = |v|^2 ... (from p3)
  const uu = BigInt(dot3(u, u)), vv = BigInt(dot3(v, v)), uv = BigInt(dot3(u, v));
  // 2x2 system: [2uu 2uv; 2uv 2vv] [s;t] = [uu; vv]  -> [uu uv; uv vv][s;t] = [uu/... ]
  // solve: s*uu + t*uv = uu/2 ; s*uv + t*vv = vv/2   (rational)
  const det = uu * vv - uv * uv; // > 0 (non-collinear)
  const rhs1 = uu, rhs2 = vv; // after multiplying equations by 2: s*uu+t*uv = uu/2 -> use halves
  // s = (uu/2*vv - uv*vv/2)/det = vv(uu-uv)/(2 det); t = uu(vv-uv)/(2 det)
  const sN = vv * (uu - uv), tN = uu * (vv - uv); // s = sN/(2det), t = tN/(2det)
  // O = p1 + (sN/(2det)) u + (tN/(2det)) v.  Check |p4-O|^2 = |p1-O|^2:
  // |p4-O|^2 - |p1-O|^2 = (p4-p1).(p4+p1-2O) ... expand directly:
  // |p4-O|^2 - |p1-O|^2 = |p4|^2-|p1|^2 - 2 O.(p4-p1)
  // O = p1 + (sN u + tN v)/(2det); let w = sN*u + tN*v (integer vector, BigInt)
  // condition: |p4|^2-|p1|^2 - 2(p1 + w/(2det)).(p4-p1) = 0
  // multiply by 2det: 2det(|p4|^2-|p1|^2) - 4det*p1.(p4-p1) - 2 w.(p4-p1) = 0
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
// clean rational predicate: collinear OR (coplanar AND on the circumcircle)
function forbidden4_rat(p1, p2, p3, p4) {
  if (collinear4(p1, p2, p3, p4)) return true;
  // find a non-collinear triple (exists since not all 4 collinear)
  const perms = [[p1, p2, p3, p4], [p1, p2, p4, p3], [p1, p3, p4, p2], [p2, p3, p4, p1]];
  for (const [a, b, c, d] of perms) {
    const u = sub3(b, a), v = sub3(c, a), n = cross3(u, v);
    if (!(n[0] === 0 && n[1] === 0 && n[2] === 0)) {
      // coplanarity of all four with the plane of a,b,c:
      const w = sub3(d, a);
      const cop = BigInt(n[0]) * BigInt(w[0]) + BigInt(n[1]) * BigInt(w[1]) + BigInt(n[2]) * BigInt(w[2]);
      if (cop !== 0n) return false; // d not in the plane -> no circle/line through all 4
      return concyclic4_rational(a, b, c, d);
    }
  }
  return false; // unreachable
}

function boardPoints(m) {
  const pts = [];
  for (let x = 0; x < 3; x++) for (let y = 0; y < 3; y++) for (let z = 0; z < m; z++)
    pts.push([x, y, z]);
  return pts;
}
function colOf(p) { return p[0] * 3 + p[1]; }

function genQuads(m, pred) {
  const pts = boardPoints(m);
  const n = pts.length;
  const quads = [];
  for (let i = 0; i < n; i++) {
    const p1 = pts[i];
    for (let j = i + 1; j < n; j++) {
      const p2 = pts[j];
      for (let k = j + 1; k < n; k++) {
        const p3 = pts[k];
        for (let l = k + 1; l < n; l++) {
          const p4 = pts[l];
          if (pred(p1, p2, p3, p4)) {
            quads.push([[colOf(p1), p1[2]], [colOf(p2), p2[2]], [colOf(p3), p3[2]], [colOf(p4), p4[2]]]);
          }
        }
      }
    }
  }
  return quads;
}

module.exports = { forbidden4, forbidden4_rat, genQuads, boardPoints, dsq };

if (require.main === module) {
  const m = parseInt(process.argv[2], 10);
  const out = process.argv[3];
  const mode = process.argv[4] || 'ptolemy';
  const t0 = Date.now();
  const pred = mode === 'rat' ? forbidden4_rat : forbidden4;
  const quads = genQuads(m, pred);
  const fs = require('fs');
  fs.writeFileSync(out, JSON.stringify({ m, mode, count: quads.length, quads }));
  console.log(`m=${m} mode=${mode} quads=${quads.length} ms=${Date.now() - t0}`);
}
