// quadgen_ab.js — B(a,b,m) forbidden-quad generator, generalized from the
// (3,3)-specific quadgen.js of the 33m-capacity-curve-20261211 kit.
// Forbidden: 4 distinct points on a common circle or line.
// Primary predicate (exact, dimension-free): Ptolemy equality for one of the
// 3 diagonal pairings. All quantities are exact in Number:
//   dsq <= (a-1)^2+(b-1)^2+(m-1)^2; for (a,b,m)=(3,4,20): dsq <= 374,
//   products of two dsq <= 140k, |L| <= 3*140k, L^2 <= 1.8e11, 4abcd <= 7.9e10,
//   all < 2^53 -> double arithmetic is exact. (BigInt kept in the rational
//   predicate below, which is the independent second implementation.)
// Board: B(a,b,m) = {0..a-1} x {0..b-1} x {0..m-1}; column id c = x*b + y.
'use strict';

function dsq(p, q) {
  const dx = p[0] - q[0], dy = p[1] - q[1], dz = p[2] - q[2];
  return dx * dx + dy * dy + dz * dz;
}

function ptolemyEqN(a, b, c, d, e, f) {
  const L = e * f - a * b - c * d;
  if (L < 0) return false;
  return L * L === 4 * a * b * c * d; // exact in double for this board size
}

function forbidden4(p1, p2, p3, p4) {
  const a = dsq(p1, p2), b = dsq(p3, p4), c = dsq(p1, p4), d = dsq(p2, p3),
        e = dsq(p1, p3), f = dsq(p2, p4);
  return ptolemyEqN(a, b, c, d, e, f)
      || ptolemyEqN(a, b, e, f, c, d)
      || ptolemyEqN(e, f, c, d, a, b);
}

// ---- second independent implementation: rational circumcenter (BigInt) ----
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

// Generate quads in memory; returns flat Int32Array of 4*Q point-ids,
// point id = col*m + h. pred: 'ptolemy' | 'rat'
function genQuadsFlat(a, b, m, pred) {
  const pts = boardPoints(a, b, m);
  const n = pts.length;
  const P = pts;
  const D = new Int32Array(n * n);
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const v = dsq(P[i], P[j]); D[i * n + j] = v; D[j * n + i] = v;
  }
  const isRat = pred === 'rat';
  let buf = new Int32Array(1 << 16), blen = 0; const chunks = [];
  let count = 0;
  const push4 = (i, j, k, l) => {
    if (blen + 4 > buf.length) { chunks.push(buf.subarray(0, blen)); buf = new Int32Array(1 << 16); blen = 0; }
    buf[blen++] = i; buf[blen++] = j; buf[blen++] = k; buf[blen++] = l;
  };
  for (let i = 0; i < n; i++) {
    const p1 = P[i];
    for (let j = i + 1; j < n; j++) {
      const p2 = P[j];
      for (let k = j + 1; k < n; k++) {
        const p3 = P[k];
        for (let l = k + 1; l < n; l++) {
          const p4 = P[l];
          let f;
          if (isRat) f = forbidden4_rat(p1, p2, p3, p4);
          else {
            const a = D[i * n + j], b2 = D[k * n + l], c = D[i * n + l], d = D[k * n + j],
                  e = D[i * n + k], f2 = D[j * n + l];
            f = ptolemyEqN(a, b2, c, d, e, f2)
              || ptolemyEqN(a, b2, e, f2, c, d)
              || ptolemyEqN(e, f2, c, d, a, b2);
          }
          if (f) { push4(i, j, k, l); count++; }
        }
      }
    }
  }
  chunks.push(buf.subarray(0, blen));
  let total = 0; for (const ch of chunks) total += ch.length;
  const flat = new Int32Array(total);
  let off = 0; for (const ch of chunks) { flat.set(ch, off); off += ch.length; }
  return { flat, count, n };
}

module.exports = { forbidden4, forbidden4_rat, genQuadsFlat, boardPoints, colOf, dsq };

if (require.main === module) {
  const a = parseInt(process.argv[2], 10), b = parseInt(process.argv[3], 10),
        m = parseInt(process.argv[4], 10);
  const mode = process.argv[5] || 'ptolemy';
  const t0 = Date.now();
  const { count } = genQuadsFlat(a, b, m, mode);
  console.log(JSON.stringify({ a, b, m, mode, quads: count, ms: Date.now() - t0 }));
}
