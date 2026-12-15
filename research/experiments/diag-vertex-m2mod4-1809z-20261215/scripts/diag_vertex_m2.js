#!/usr/bin/env node
'use strict';
/*
KIT: DIAG-VERTEX-M2MOD4
Machine verification of the hand-proved structure theorem for the
m = 2 (mod 4), m >= 6 diagonal family  L_m = Z^4 + (1/m) Z delta,
delta = (1,1,1,1), in orthonormal (b,t)-coordinates:
  b1 = pi(e1+e2) = ( 1, 1,-1,-1)/2
  b2 = pi(e1+e3) = ( 1,-1, 1,-1)/2
  b3 = pi(e1+e4) = ( 1,-1,-1, 1)/2
  u  = delta/2   = ( 1, 1, 1, 1)/2,   h = 1/m
Claims verified per m in {6,10,14,18,22,26}:
  (R) rel(L_m) = { ±(e_i^b,0) } (6)  U  { ±(s/2, ±h) } (16)  U  { ±(0,2h) } (2)   [24]
      via independent enumeration (window + strict coset-minimality +
      empty-diameter-sphere criterion), cross-checked against the K2405
      Theorem A ambient closed form and the published census relevant_set.
  (V) Voronoi cell = { |b_i| <= 1/2 } cap { |t| <= h } cap { |b|_1 + 2h|t| <= 3/4+h^2 }.
  (X) Exactly 72 vertices: Type A (24): t=0, b=perm(+-1/2, +-(1/4+h^2), 0)
                           Type B (48): t=+-h, b=perm(+-1/2, 0, +-(1/4-h^2))
      by complete C(24,4) exact enumeration of active-plane intersections.
  (I) iso-vertex: every vertex has norm^2 = 5/16 + h^2/2 + h^4
      hence rho^2(L_m) = (5m^4+8m^2+16)/(16m^4)  [census rho2 pins]
  (F) f-vector [72,156,108,24]: f0 by enumeration, f3 = |rel| (v/2 in V checked),
      f2 = #pairs of rel vectors whose co-active vertex set has affine dim 2,
      f1 by midpoint/active-rank edge test; Euler 72-156+108-24 = 0.
      [census f_vector pins]
  (D) on-sets: every vertex has exactly 6 lattice points at distance^2 = rho^2,
      matching the predicted Type A / Type B on-set formulas; the canonical
      Type A and Type B Delaunay cells each have exactly the 6 predicted facets
      (2 square pyramids + 4 tetrahedra), coplanar and sided, with no other
      coplanar 4-subset.
Deterministic; exact BigInt rational arithmetic; no randomness; no timestamps.
*/

const fs = require('fs');

// ---------- exact rational arithmetic ----------
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d) {
  if (d === 0n) throw new Error('zero denominator');
  if (d < 0n) { n = -n; d = -d; }
  const g = bgcd(n, d); if (g > 1n) { n /= g; d /= g; }
  return { n, d };
}
const Z = (x) => fr(BigInt(x), 1n);
const F0 = Z(0), F1 = Z(1);
const add = (a, b) => fr(a.n * b.d + b.n * a.d, a.d * b.d);
const sub = (a, b) => fr(a.n * b.d - b.n * a.d, a.d * b.d);
const mul = (a, b) => fr(a.n * b.n, a.d * b.d);
const divf = (a, b) => { if (b.n === 0n) throw new Error('div0'); return fr(a.n * b.d, a.d * b.n); };
const neg = (a) => fr(-a.n, a.d);
const cmpf = (a, b) => { const l = a.n * b.d, r = b.n * a.d; return l < r ? -1 : (l > r ? 1 : 0); };
const eqf = (a, b) => a.n === b.n && a.d === b.d;
const isInt = (a) => a.d === 1n;
const fstr = (a) => a.d === 1n ? a.n.toString() : a.n.toString() + '/' + a.d.toString();
const half = fr(1n, 2n);

// ---------- (b,t) <-> ambient ----------
const BMAT = [
  [half, half, fr(-1n, 2n), fr(-1n, 2n)],
  [half, fr(-1n, 2n), half, fr(-1n, 2n)],
  [half, fr(-1n, 2n), fr(-1n, 2n), half],
];
const UVEC = [half, half, half, half];

function ambient(v) {
  const out = [F0, F0, F0, F0];
  for (let j = 0; j < 3; j++) for (let i = 0; i < 4; i++) out[i] = add(out[i], mul(v[j], BMAT[j][i]));
  for (let i = 0; i < 4; i++) out[i] = add(out[i], mul(v[3], UVEC[i]));
  return out;
}
// membership: x in L_m  <=>  m*x integral and all coords congruent mod m
function inL(v, m) {
  const M = BigInt(m);
  const x = ambient(v).map((c) => fr(c.n * M, c.d)); // m*x
  for (const c of x) if (!isInt(c)) return false;
  const r0 = ((x[0].n % M) + M) % M;
  for (let i = 1; i < 4; i++) if (((x[i].n % M) + M) % M !== r0) return false;
  return true;
}
const vsub = (u, v) => [sub(u[0], v[0]), sub(u[1], v[1]), sub(u[2], v[2]), sub(u[3], v[3])];
const vneg = (u) => [neg(u[0]), neg(u[1]), neg(u[2]), neg(u[3])];
const vkey = (u) => u.map(fstr).join(',');
function norm2(u) { let s = F0; for (let i = 0; i < 4; i++) s = add(s, mul(u[i], u[i])); return s; }
function dot4(u, v) { let s = F0; for (let i = 0; i < 4; i++) s = add(s, mul(u[i], v[i])); return s; }

// ---------- rank (Frac Gaussian elimination) ----------
function rankFrac(rows) {
  if (rows.length === 0) return 0;
  const m = rows.map((r) => r.slice());
  const n = m[0].length; let rk = 0;
  for (let col = 0; col < n && rk < m.length; col++) {
    let piv = -1;
    for (let r = rk; r < m.length; r++) if (!eqf(m[r][col], F0)) { piv = r; break; }
    if (piv < 0) continue;
    const t = m[rk]; m[rk] = m[piv]; m[piv] = t;
    for (let r = rk + 1; r < m.length; r++) {
      if (eqf(m[r][col], F0)) continue;
      const f = m[r][col], g = m[rk][col];
      for (let c = 0; c < n; c++) m[r][c] = sub(mul(m[r][c], g), mul(m[rk][c], f));
    }
    rk++;
  }
  return rk;
}

// ---------- integer determinants (BigInt) ----------
function det3(a) {
  return a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
       - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
       + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]);
}
function det4(a) {
  let s = 0n;
  for (let j = 0; j < 4; j++) {
    const min = [];
    for (let i = 1; i < 4; i++) { const row = []; for (let jc = 0; jc < 4; jc++) if (jc !== j) row.push(a[i][jc]); min.push(row); }
    s += (j % 2 === 0 ? 1n : -1n) * a[0][j] * det3(min);
  }
  return s;
}

// ---------- counters ----------
let CHECKS = 0; const FAILURES = [];
function check(label, ok, extra) {
  CHECKS++;
  if (!ok) FAILURES.push(label + (extra !== undefined ? ' :: ' + JSON.stringify(extra) : ''));
  return ok;
}

// ---------- census pins (K2405 lat4-diag-allm-1658z, published) ----------
const CENSUS = {
  6: { rho2: '53/162', f: [72, 156, 108, 24], rel: ['-1,-1,-1,-1','-1,-1,-1,5','-1,-1,5,-1','-1,5,-1,-1','-2,-2,-2,4','-2,-2,4,-2','-2,4,-2,-2','-3,-3,3,3','-3,3,-3,3','-3,3,3,-3','-4,2,2,2','-5,1,1,1','1,-5,1,1','1,1,-5,1','1,1,1,-5','1,1,1,1','2,-4,2,2','2,2,-4,2','2,2,2,-4','3,-3,-3,3','3,-3,3,-3','3,3,-3,-3','4,-2,-2,-2','5,-1,-1,-1'] },
  10: { rho2: '397/1250', f: [72, 156, 108, 24], rel: ['-1,-1,-1,-1','-2,-2,-2,8','-2,-2,8,-2','-2,8,-2,-2','-3,-3,-3,7','-3,-3,7,-3','-3,7,-3,-3','-5,-5,5,5','-5,5,-5,5','-5,5,5,-5','-7,3,3,3','-8,2,2,2','1,1,1,1','2,-8,2,2','2,2,-8,2','2,2,2,-8','3,-7,3,3','3,3,-7,3','3,3,3,-7','5,-5,-5,5','5,-5,5,-5','5,5,-5,-5','7,-3,-3,-3','8,-2,-2,-2'] },
  14: { rho2: '1513/4802', f: [72, 156, 108, 24], rel: ['-1,-1,-1,-1','-10,4,4,4','-11,3,3,3','-3,-3,-3,11','-3,-3,11,-3','-3,11,-3,-3','-4,-4,-4,10','-4,-4,10,-4','-4,10,-4,-4','-7,-7,7,7','-7,7,-7,7','-7,7,7,-7','1,1,1,1','10,-4,-4,-4','11,-3,-3,-3','3,-11,3,3','3,3,-11,3','3,3,3,-11','4,-10,4,4','4,4,-10,4','4,4,4,-10','7,-7,-7,7','7,-7,7,-7','7,7,-7,-7'] },
  18: { rho2: '4121/13122', f: [72, 156, 108, 24], rel: ['-1,-1,-1,-1','-13,5,5,5','-14,4,4,4','-4,-4,-4,14','-4,-4,14,-4','-4,14,-4,-4','-5,-5,-5,13','-5,-5,13,-5','-5,13,-5,-5','-9,-9,9,9','-9,9,-9,9','-9,9,9,-9','1,1,1,1','13,-5,-5,-5','14,-4,-4,-4','4,-14,4,4','4,4,-14,4','4,4,4,-14','5,-13,5,5','5,5,-13,5','5,5,5,-13','9,-9,-9,9','9,-9,9,-9','9,9,-9,-9'] },
  22: { rho2: '9181/29282', f: [72, 156, 108, 24], rel: ['-1,-1,-1,-1','-11,-11,11,11','-11,11,-11,11','-11,11,11,-11','-16,6,6,6','-17,5,5,5','-5,-5,-5,17','-5,-5,17,-5','-5,17,-5,-5','-6,-6,-6,16','-6,-6,16,-6','-6,16,-6,-6','1,1,1,1','11,-11,-11,11','11,-11,11,-11','11,11,-11,-11','16,-6,-6,-6','17,-5,-5,-5','5,-17,5,5','5,5,-17,5','5,5,5,-17','6,-16,6,6','6,6,-16,6','6,6,6,-16'] },
};

// ---------- window enumeration ----------
const WMAX = fr(16n, 5n); // 3.2 >= 4*(3/4+h^2) for m>=6 (sublattice Z^3 x 2hZ bound)
function windowList(m) {
  const h = fr(1n, BigInt(m));
  const betas = [];
  for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (let k = -1; k <= 1; k++)
    betas.push([Z(i), Z(j), Z(k)]);
  const SIGNS = [[1, 1, 1], [1, 1, -1], [1, -1, 1], [1, -1, -1], [-1, 1, 1], [-1, 1, -1], [-1, -1, 1], [-1, -1, -1]];
  for (const s of SIGNS)
    for (let a1 = -2; a1 <= 2; a1++) for (let a2 = -2; a2 <= 2; a2++) for (let a3 = -2; a3 <= 2; a3++) {
      const b = [add(fr(BigInt(s[0]), 2n), Z(a1)), add(fr(BigInt(s[1]), 2n), Z(a2)), add(fr(BigInt(s[2]), 2n), Z(a3))];
      if (cmpf(norm2([b[0], b[1], b[2], F0]), WMAX) <= 0) betas.push(b);
    }
  const taus = []; const tset = new Set();
  const J = m + 1;
  for (let j = -J; j <= J; j++) {
    const t1 = mul(fr(2n * BigInt(j), 1n), h);
    const t2 = add(h, mul(fr(2n * BigInt(j), 1n), h));
    for (const t of [t1, t2]) { const k2 = fstr(t); if (!tset.has(k2)) { tset.add(k2); taus.push(t); } }
  }
  const W = [];
  const wseen = new Set();
  for (const b of betas) for (const t of taus) {
    const v = [b[0], b[1], b[2], t];
    if (!inL(v, m)) continue;
    const n2 = norm2(v);
    if (cmpf(n2, F0) > 0 && cmpf(n2, WMAX) <= 0) {
      const k2 = vkey(v);
      if (!wseen.has(k2)) { wseen.add(k2); W.push({ v, n2 }); }
    }
  }
  return W;
}

// coset key of v mod 2L (canonical over the (111,2h) identification)
function cosetKey(v, m) {
  const hInv = mul(v[3], fr(BigInt(m), 1n)); // t/h in Z for lattice vectors
  const k1 = [
    Number(((mul(v[0], Z(2)).n) % 4n) + 4n) % 4,
    Number(((mul(v[1], Z(2)).n) % 4n) + 4n) % 4,
    Number(((mul(v[2], Z(2)).n) % 4n) + 4n) % 4,
    Number(((hInv.n) % 4n) + 4n) % 4,
  ];
  const k2 = k1.map((x) => (x + 2) % 4);
  const a = k1.join(','), b = k2.join(',');
  return a < b ? a : b;
}

// ---------- rel enumeration ----------
function relSet(m, W) {
  const buckets = new Map();
  for (const w of W) {
    const k = cosetKey(w.v, m);
    if (!buckets.has(k)) buckets.set(k, []);
    buckets.get(k).push(w);
  }
  const nBuckets = buckets.size;
  const cands = [];
  for (const arr of buckets.values()) {
    let mn = arr[0].n2;
    for (const w of arr) if (cmpf(w.n2, mn) < 0) mn = w.n2;
    const mins = arr.filter((w) => eqf(w.n2, mn));
    const keys = new Set(mins.map((w) => vkey(w.v)));
    if (keys.size !== 2) continue; // strict coset-minimality (K2405 Lemma A1) fails
    const v0 = mins[0].v, v1 = mins[1].v;
    const okNeg = eqf(add(v0[0], v1[0]), F0) && eqf(add(v0[1], v1[1]), F0) &&
                  eqf(add(v0[2], v1[2]), F0) && eqf(add(v0[3], v1[3]), F0);
    if (!okNeg) continue;
    cands.push({ vec: v0, n2: mn });
  }
  const rel = [];
  for (const c of cands) {
    for (const v of [c.vec, vneg(c.vec)]) {
      const halfV = v.map((x) => mul(x, half));
      if (inL(halfV, m)) continue; // v in 2L
      const vk = vkey(v);
      let strict = true;
      for (const w of W) {
        if (vkey(w.v) === vk) continue; // w == v allowed (equality)
        const s = add(w.n2, norm2(vsub(v, w.v)));
        if (cmpf(s, c.n2) <= 0) { strict = false; break; }
      }
      if (strict) rel.push(v);
    }
  }
  return { rel, nBuckets };
}

// ---------- predicted structures ----------
function predictedRel(m) {
  const h = fr(1n, BigInt(m));
  const P = [];
  for (let i = 0; i < 3; i++) { const v = [F0, F0, F0, F0]; v[i] = F1; P.push(v); P.push(vneg(v)); }
  for (const s of [[1, 1, 1], [1, 1, -1], [1, -1, 1], [1, -1, -1], [-1, 1, 1], [-1, 1, -1], [-1, -1, 1], [-1, -1, -1]])
    for (const th of [h, neg(h)]) {
      // -(s/2, th) = (-s/2, -th): already generated by (s', th') = (-s, -th)
      P.push([fr(BigInt(s[0]), 2n), fr(BigInt(s[1]), 2n), fr(BigInt(s[2]), 2n), th]);
    }
  { const v = [F0, F0, F0, mul(Z(2), h)]; P.push(v); P.push(vneg(v)); }
  return P; // 6 + 16 + 2 = 24
}
function theoremA(m) {
  const k = (m - 2) / 4;
  const set = new Set();
  const addv = (v) => set.add(v.join(','));
  addv([1, 1, 1, 1]); addv([-1, -1, -1, -1]);
  for (let i = 0; i < 4; i++) for (const g of [k, k + 1]) {
    const v = [0, 0, 0, 0]; v[i] = m - g; for (let j = 0; j < 4; j++) if (j !== i) v[j] = -g;
    addv(v); addv(v.map((x) => -x));
  }
  const mh = m / 2;
  for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) {
    const v = [0, 0, 0, 0]; for (let j = 0; j < 4; j++) v[j] = (j === a || j === b) ? mh - m : mh;
    addv(v); addv(v.map((x) => -x));
  }
  return set;
}
function predictedVertices(m) {
  const h = fr(1n, BigInt(m));
  const qph = add(fr(1n, 4n), mul(h, h));
  const qmh = sub(fr(1n, 4n), mul(h, h));
  const out = [];
  const perms = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
  for (const [p1, p2, p3] of perms) {
    for (const s1 of [1, -1]) for (const s2 of [1, -1]) {
      const b = [F0, F0, F0];
      b[p1] = mul(half, Z(s1)); b[p2] = mul(qph, Z(s2));
      out.push({ type: 'A', v: [b[0], b[1], b[2], F0], p1, p2, p3, s1, s2 });
    }
    for (const s1 of [1, -1]) for (const s3 of [1, -1]) for (const st of [1, -1]) {
      const b = [F0, F0, F0];
      b[p1] = mul(half, Z(s1)); b[p3] = mul(qmh, Z(s3));
      out.push({ type: 'B', v: [b[0], b[1], b[2], mul(h, Z(st))], p1, p2, p3, s1, s3, st });
    }
  }
  return out;
}
function predictedOnset(m, pv) {
  const h = fr(1n, BigInt(m));
  const S = [[F0, F0, F0, F0]];
  if (pv.type === 'A') {
    const e = [F0, F0, F0, F0]; e[pv.p1] = Z(pv.s1);
    S.push(e);
    for (const s3 of [1, -1]) for (const th of [1, -1]) {
      const s = [0, 0, 0]; s[pv.p1] = pv.s1; s[pv.p2] = pv.s2; s[pv.p3] = s3;
      S.push([fr(BigInt(s[0]), 2n), fr(BigInt(s[1]), 2n), fr(BigInt(s[2]), 2n), mul(h, Z(th))]);
    }
  } else {
    const e = [F0, F0, F0, F0]; e[pv.p1] = Z(pv.s1);
    S.push(e);
    S.push([F0, F0, F0, mul(mul(h, Z(pv.st)), Z(2))]);
    const e2 = [F0, F0, F0, F0]; e2[pv.p1] = Z(pv.s1); e2[3] = mul(mul(h, Z(pv.st)), Z(2));
    S.push(e2);
    for (const s2 of [1, -1]) {
      const s = [0, 0, 0]; s[pv.p1] = pv.s1; s[pv.p2] = s2; s[pv.p3] = pv.s3;
      S.push([fr(BigInt(s[0]), 2n), fr(BigInt(s[1]), 2n), fr(BigInt(s[2]), 2n), mul(h, Z(pv.st))]);
    }
  }
  return S;
}

// ---------- Delaunay cell facet checks ----------
function det3f(a) { // Frac 3x3 determinant
  return add(add(
    mul(a[0][0], sub(mul(a[1][1], a[2][2]), mul(a[1][2], a[2][1]))),
    mul(a[0][2], sub(mul(a[1][0], a[2][1]), mul(a[1][1], a[2][0])))),
    neg(mul(a[0][1], sub(mul(a[1][0], a[2][2]), mul(a[1][2], a[2][0])))));
}
function cross3(d1, d2, d3) {
  const M = [d1, d2, d3];
  const n = [];
  for (let i = 0; i < 4; i++) {
    const min = [];
    for (let r = 0; r < 3; r++) { const row = []; for (let c = 0; c < 4; c++) { if (c === i) continue; row.push(M[r][c]); } min.push(row); }
    n.push(mul(fr(i % 2 === 0 ? 1n : -1n, 1n), det3f(min)));
  }
  return n;
}
function checkCell(name, m, cell, facets) {
  let ok = true, structure = true;
  const facetSets = new Set(facets.map((F) => [...F].sort((a, b) => a - b).join(',')));
  for (const F of facets) {
    const pts = F.map((i) => cell[i]);
    const diffs = pts.slice(1).map((p) => vsub(p, pts[0]));
    if (rankFrac(diffs) !== 3) { ok = false; continue; } // must be a hyperplane facet
    const basis = [];
    for (const d of diffs) { if (basis.length === 3) break; const cand = [...basis, d]; if (rankFrac(cand) === cand.length) basis.push(d); }
    if (basis.length !== 3) { ok = false; continue; }
    const n = cross3(basis[0], basis[1], basis[2]);
    let sgn = 0;
    for (const P of cell) {
      const s = cmpf(dot4(n, vsub(P, pts[0])), F0);
      if (s !== 0) { if (sgn === 0) sgn = s; else if (s !== sgn) { ok = false; } }
    }
    if (pts.length === 5) { // pyramid: a 4-point coplanar base + apex off the base plane
      let found = false;
      for (let r = 0; r < 5 && !found; r++) {
        const rest = pts.filter((_, i) => i !== r);
        const bd = rest.slice(1).map((p) => vsub(p, rest[0]));
        if (rankFrac(bd) === 2) {
          found = true;
          const bd2 = [...bd, vsub(pts[r], rest[0])];
          if (rankFrac(bd2) !== 3) structure = false; // apex must be off the base plane
        }
      }
      if (!found) structure = false;
    }
  }
  // completeness: enumerate all supporting hyperplanes of the 6-point cell.
  // A facet is the full set of cell points on a hyperplane with all other
  // points on one closed side. Every affrank-3 4-subset spans a hyperplane;
  // collect the sided ones and compare the induced point-sets with the
  // predicted facets.
  const found = new Set();
  const idx = [];
  for (let a = 0; a < 6; a++) for (let b = a + 1; b < 6; b++) for (let c = b + 1; c < 6; c++) for (let d = c + 1; d < 6; d++) idx.push([a, b, c, d]);
  for (const q of idx) {
    const pts = q.map((i) => cell[i]);
    const diffs = pts.slice(1).map((p) => vsub(p, pts[0]));
    if (rankFrac(diffs) !== 3) continue; // degenerate or not a hyperplane
    const basis = [];
    for (const d of diffs) { if (basis.length === 3) break; const cand = [...basis, d]; if (rankFrac(cand) === cand.length) basis.push(d); }
    if (basis.length !== 3) continue;
    const n = cross3(basis[0], basis[1], basis[2]);
    let sgn = 0, sided = true;
    for (const P of cell) {
      const s = cmpf(dot4(n, vsub(P, pts[0])), F0);
      if (s !== 0) { if (sgn === 0) sgn = s; else if (s !== sgn) sided = false; }
    }
    if (!sided) continue;
    const onPlane = [];
    for (let i = 0; i < 6; i++) if (eqf(dot4(n, vsub(cell[i], pts[0])), F0)) onPlane.push(i);
    found.add(onPlane.sort((a, b) => a - b).join(','));
  }
  check(`${name}: facets == predicted 6 (2 pyramids + 4 tetras), coplanar+sided`,
    ok && structure && found.size === facetSets.size && [...found].every((s2) => facetSets.has(s2)),
    { predicted: [...facetSets], found: [...found] });
  return ok && structure && found.size === facetSets.size && [...found].every((s2) => facetSets.has(s2));
}
function cellFacetChecks(m) {
  const h = fr(1n, BigInt(m));
  const QA = [
    [fr(1n, 2n), fr(1n, 2n), fr(1n, 2n), h],
    [fr(1n, 2n), fr(1n, 2n), fr(1n, 2n), neg(h)],
    [fr(1n, 2n), fr(1n, 2n), fr(-1n, 2n), h],
    [fr(1n, 2n), fr(1n, 2n), fr(-1n, 2n), neg(h)],
  ];
  const cellA = [[F0, F0, F0, F0], [F1, F0, F0, F0], ...QA];
  const facetsA = [
    [0, 2, 3, 4, 5], [1, 2, 3, 4, 5],
    [0, 1, 2, 3], [0, 1, 4, 5], [0, 1, 2, 4], [0, 1, 3, 5],
  ];
  const SB = [[F0, F0, F0, F0], [F1, F0, F0, F0], [F0, F0, F0, mul(Z(2), h)], [F1, F0, F0, mul(Z(2), h)]];
  const AB = [[fr(1n, 2n), fr(1n, 2n), fr(1n, 2n), h], [fr(1n, 2n), fr(-1n, 2n), fr(1n, 2n), h]];
  const cellB = [...SB, ...AB];
  const facetsB = [
    [0, 1, 2, 3, 4], [0, 1, 2, 3, 5],
    [0, 1, 4, 5], [0, 2, 4, 5], [1, 3, 4, 5], [2, 3, 4, 5],
  ];
  const a = checkCell(`m${m} Delaunay cell Type A`, m, cellA, facetsA);
  const b = checkCell(`m${m} Delaunay cell Type B`, m, cellB, facetsB);
  return { a, b };
}

// ---------- main per-m verification ----------
function verifyM(m) {
  const h = fr(1n, BigInt(m));
  const M = BigInt(m);
  const res = { m };

  const W = windowList(m);
  const { rel, nBuckets } = relSet(m, W);
  res.window_size = W.length;
  res.coset_buckets = nBuckets;
  res.rel_count = rel.length;
  const relKeys = new Set(rel.map(vkey));
  const P = predictedRel(m);
  const pKeys = new Set(P.map(vkey));
  check(`m${m}: rel count == 24`, rel.length === 24, rel.length);
  check(`m${m}: rel == predicted set`, relKeys.size === pKeys.size && [...pKeys].every((k2) => relKeys.has(k2)));
  check(`m${m}: 16 coset buckets`, nBuckets === 16, nBuckets);

  // Theorem A ambient cross-check
  const ambSet = new Set();
  let allInt = true;
  for (const v of rel) {
    const x = ambient(v).map((c) => mul(c, fr(M, 1n)));
    for (const c of x) if (!isInt(c)) allInt = false;
    ambSet.add(x.map((c) => c.n.toString()).join(','));
  }
  check(`m${m}: m*ambient(rel) integral`, allInt);
  const T = theoremA(m);
  check(`m${m}: ambient(rel) == Theorem A closed form`, ambSet.size === T.size && [...T].every((s) => ambSet.has(s)), { amb: ambSet.size, T: T.size });
  if (CENSUS[m]) {
    const cset = new Set(CENSUS[m].rel);
    check(`m${m}: ambient(rel) == census relevant_set pin`, ambSet.size === cset.size && [...cset].every((s) => ambSet.has(s)));
  }

  // vertex enumeration: all C(24,4) exact solves, feasibility, dedup
  const R = rel;
  const RR = R.map((v) => ({ v, n2: norm2(v) }));
  const rows = RR.map((r) => {
    const vi = r.v.map((c) => mul(c, mul(Z(2), fr(M, 1n)))); // 2m*v in Z^4
    const ints = vi.map((c) => { if (!isInt(c)) throw new Error('noninteger row'); return c.n; });
    const rhs = mul(r.n2, mul(Z(2), fr(M, 1n))); // 2m*|v|^2
    return { ints, rhs };
  });
  const verts = []; const seen = new Set();
  for (let a = 0; a < 24; a++) for (let b = a + 1; b < 24; b++) for (let c = b + 1; c < 24; c++) for (let d = c + 1; d < 24; d++) {
    const quad = [a, b, c, d];
    const Mt = quad.map((i) => rows[i].ints);
    const D = det4(Mt);
    if (D === 0n) continue;
    const x = [];
    for (let j = 0; j < 4; j++) {
      let acc = F0;
      for (let i = 0; i < 4; i++) {
        const min = [];
        for (let r = 0; r < 4; r++) { if (r === i) continue; const row = []; for (let c2 = 0; c2 < 4; c2++) { if (c2 === j) continue; row.push(Mt[r][c2]); } min.push(row); }
        const cof = det3(min);
        const sign = (i + j) % 2 === 0 ? 1n : -1n;
        acc = add(acc, mul(rows[quad[i]].rhs, fr(sign * cof, 1n)));
      }
      // system is y·(2m v_i) = 2m|v_i|^2 with y = 2x, so x = y/2
      x.push(divf(acc, fr(2n * D, 1n)));
    }
    let feas = true;
    for (const r of RR) {
      if (cmpf(mul(dot4(x, r.v), Z(2)), r.n2) > 0) { feas = false; break; }
    }
    if (!feas) continue;
    const k2 = vkey(x);
    if (!seen.has(k2)) { seen.add(k2); verts.push(x); }
  }
  res.vertex_count = verts.length;
  check(`m${m}: vertex count == 72`, verts.length === 72, verts.length);

  const PV = predictedVertices(m);
  const pvKeys = new Map(PV.map((p) => [vkey(p.v), p]));
  let nA = 0, nB = 0, allMatch = true;
  for (const x of verts) {
    const p = pvKeys.get(vkey(x));
    if (!p) { allMatch = false; continue; }
    if (p.type === 'A') nA++; else nB++;
  }
  check(`m${m}: vertices == predicted 72 (TypeA 24 + TypeB 48)`, allMatch && verts.length === 72 && nA === 24 && nB === 48, { allMatch, nA, nB });
  res.type_a = nA; res.type_b = nB;

  // active sets, rank 4 at each vertex
  const actSets = verts.map((x) => {
    const act = [];
    for (let i = 0; i < 24; i++) if (eqf(mul(dot4(x, R[i]), Z(2)), RR[i].n2)) act.push(i);
    return act;
  });
  let rankOk = true;
  for (let vi = 0; vi < verts.length; vi++) if (rankFrac(actSets[vi].map((i) => R[i])) !== 4) rankOk = false;
  check(`m${m}: every vertex has active normals of rank 4`, rankOk);

  // iso-vertex + rho2
  const rho2a = add(add(fr(5n, 16n), mul(fr(1n, 2n), mul(h, h))), mul(mul(h, h), mul(h, h)));
  const rho2b = fr(5n * M * M * M * M + 8n * M * M + 16n, 16n * M * M * M * M);
  check(`m${m}: rho2 identities equal`, eqf(rho2a, rho2b));
  let isoOk = true;
  for (const x of verts) if (!eqf(norm2(x), rho2a)) isoOk = false;
  check(`m${m}: iso-vertex (all 72 at norm^2 = 5/16+h^2/2+h^4)`, isoOk);
  res.rho2 = fstr(rho2a);
  if (CENSUS[m]) check(`m${m}: rho2 == census pin`, res.rho2 === CENSUS[m].rho2, { got: res.rho2, want: CENSUS[m].rho2 });

  // f3: each rel plane supports V (v/2 in V)
  let f3ok = true;
  for (const r of RR) {
    const halfV = r.v.map((c) => mul(c, half));
    for (const r2 of RR) if (cmpf(mul(dot4(halfV, r2.v), Z(2)), r2.n2) > 0) { f3ok = false; break; }
    if (!f3ok) break;
  }
  check(`m${m}: f3 = 24 (each rel vector: v/2 in V)`, f3ok && R.length === 24);

  // f2: pairs whose co-active vertex set has affine dim 2
  let f2 = 0;
  for (let i = 0; i < 24; i++) for (let j = i + 1; j < 24; j++) {
    const vs = [];
    for (let vi = 0; vi < verts.length; vi++) if (actSets[vi].includes(i) && actSets[vi].includes(j)) vs.push(verts[vi]);
    if (vs.length < 3) continue;
    if (rankFrac(vs.slice(1).map((u) => vsub(u, vs[0]))) === 2) f2++;
  }
  check(`m${m}: f2 == 108`, f2 === 108, f2);

  // f1: edge test
  let f1 = 0;
  for (let a = 0; a < verts.length; a++) for (let b = a + 1; b < verts.length; b++) {
    const mid = verts[a].map((c, i) => mul(add(c, verts[b][i]), half));
    let feas = true;
    for (const r of RR) if (cmpf(mul(dot4(mid, r.v), Z(2)), r.n2) > 0) { feas = false; break; }
    if (!feas) continue;
    const act = [];
    for (let i = 0; i < 24; i++) if (eqf(mul(dot4(mid, R[i]), Z(2)), RR[i].n2)) act.push(i);
    if (rankFrac(act.map((i) => R[i])) === 3) f1++;
  }
  check(`m${m}: f1 == 156 (edge test)`, f1 === 156, f1);
  check(`m${m}: Euler f0-f1+f2-f3 == 0`, verts.length - f1 + f2 - 24 === 0);
  res.f = [verts.length, f1, f2, 24];
  if (CENSUS[m]) check(`m${m}: f-vector == census pin`, JSON.stringify(res.f) === JSON.stringify(CENSUS[m].f), res.f);

  // on-sets
  let onsetOk = true, onset6 = true;
  for (const x of verts) {
    const S = [[F0, F0, F0, F0]];
    for (const w of W) if (eqf(norm2(vsub(x, w.v)), rho2a)) S.push(w.v);
    if (S.length !== 6) onset6 = false;
    const p = pvKeys.get(vkey(x));
    const pred = predictedOnset(m, p);
    const sk = new Set(S.map(vkey)); const pk = new Set(pred.map(vkey));
    if (sk.size !== pk.size || ![...pk].every((k2) => sk.has(k2))) onsetOk = false;
  }
  check(`m${m}: every vertex has on-set of exactly 6 points`, onset6);
  check(`m${m}: on-sets match predicted Type A/B formulas`, onsetOk);

  // Delaunay cell facets
  const facetRes = cellFacetChecks(m);
  res.facets_type_a = facetRes.a; res.facets_type_b = facetRes.b;

  res.rel_bt = [...relKeys].sort();
  res.vertices_bt = [...seen].sort();
  return res;
}

// ---------- run ----------
function main() {
  {
    const vs = [...BMAT, UVEC];
    let ok = true;
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
      const d = dot4(vs[i], vs[j]);
      if (i === j ? !eqf(d, F1) : !eqf(d, F0)) ok = false;
    }
    check('orthonormality of (b1,b2,b3,u)', ok);
  }
  const ms = [6, 10, 14, 18, 22, 26];
  const perM = {};
  for (const m of ms) {
    perM[String(m)] = verifyM(m);
    const r = perM[String(m)];
    process.stdout.write(`m=${m}: rel=${r.rel_count} verts=${r.vertex_count} A=${r.type_a} B=${r.type_b} rho2=${r.rho2} f=[${r.f.join(',')}] win=${r.window_size} buckets=${r.coset_buckets}\n`);
  }
  const log = {
    kit: 'DIAG-VERTEX-M2MOD4',
    theorem: 'm≡2(4), m>=6: rel=24 {(±e_i^b,0),(±s/2,±h),(0,±2h)}; V=box∩slab∩L1cone {|b_i|<=1/2, |t|<=h, |b|_1+2h|t|<=3/4+h^2}; 72 vertices (TypeA 24: t=0, b=perm(±1/2,±(1/4+h^2),0); TypeB 48: t=±h, b=perm(±1/2,0,±(1/4-h^2))); iso-vertex; rho2=(5m^4+8m^2+16)/(16m^4); Delaunay cells 6-point, 2 square pyramids + 4 tetrahedra; f=[72,156,108,24]',
    m_values: ms,
    per_m: perM,
    checks: CHECKS,
    failures: FAILURES.length,
    failure_labels: FAILURES,
  };
  fs.writeFileSync(__dirname + '/../output/diagvertexm2-log.json', JSON.stringify(log, null, 1) + '\n');
  process.stdout.write(`checks=${CHECKS} failures=${FAILURES.length}\n`);
  for (const f of FAILURES) process.stdout.write('FAIL: ' + f + '\n');
  process.exit(FAILURES.length === 0 ? 0 : 1);
}
main();
