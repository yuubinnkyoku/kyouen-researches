#!/usr/bin/env node
'use strict';
/*
 * diag_d4d_orth.js — K2415 kit (D4D-ORTH)
 *
 * Family: D4d_m = D4 + Z*(1/m)*delta,  delta = (1,1,1,1),  m >= 2.
 *
 * D1 (even m): orthogonal decomposition
 *     D4d_m = Z*b1 + Z*b2 + Z*b3 + Z*(1/m)*delta   (orthogonal direct sum)
 *   with b1=(1/2,1/2,-1/2,-1/2), b2=(1/2,-1/2,1/2,-1/2), b3=(1/2,-1/2,-1/2,1/2).
 *   Per m (machine): membership, Gram, det = 2/m, index m, rel = 8 =
 *   {+-b_i} u {+-(1/m)delta} (complete window + empty-diameter), V = 4-box,
 *   16 iso vertices, rho2 = 3/4 + 1/m^2, f = (16,32,24,8), onset hist
 *   {2:8,4:24,8:32,16:16}, ach witnesses {2,4,8,16}, Delaunay 4-boxes.
 *   Pins at m in {2,4,8,16} against the K2405 diagallm census.
 *
 * D2 (odd m): new census. rel = 26 =
 *   {+-(1/m)delta} u {+-(e_i - e_j) : i<j} u {+-((m-1)/(2m)delta - (e_i+e_j)) : i<j}
 *   (the 12 mixed-sign D4 roots stay relevant; the 12 same-sign ones are replaced).
 *   V has 56 vertices in 5 types:
 *     t1 (8):  one coord +-(3m+1)/4m, three -+(m-1)/4m      -> |x|^2 = (3m^2+1)/4m^2 = rho2
 *     t2 (8):  one coord +-(3m-1)/4m, three -+(m+1)/4m      -> rho2 (iso, 16 total)
 *     t3 (8):  one coord +-(3m^2+2m-3)/4m^2, three -+(-m^2+2m+1)/4m^2
 *     t4 (8):  one coord ++(-3m^2+2m+3)/4m^2, three -+(m^2+2m-1)/4m^2
 *     t5 (24): +-(3m^2-1)/4m^2 at i, -+(m^2-3)/4m^2 at j!=i, -+(m^2+1)/4m^2 at rest
 *     t3,t4,t5 (40) -> |x|^2 = (3m^4-2m^2+3)/4m^4
 *   rho2 = (3m^2+1)/4m^2 = 3/4 + 1/(4m^2)  (16 iso vertices).
 *   f = (56,144,114,26); Delaunay cells: 40 simplices (5,10,10,5) at t3-t5
 *   vertices + 16 cross-polytopes (8,24,32,16) at t1/t2 vertices.
 *   Machine = ground truth; predictions are checked, not assumed.
 *
 * Relevant-vector criterion (standard): v in L, v != 0 is relevant iff
 *   v not in 2L and the closed ball with diameter [0,v] meets L exactly in {0,v}.
 *   rel(L) subset of {v : |v|^2 <= 4 rho2(L)}; rho2(D4d_m) <= rho2(D4) = 1
 *   (D4 subset D4d_m), so the window |v|^2 <= 4 is complete for all m.
 *
 * Exact rational arithmetic (BigInt) only. No floats. Deterministic.
 * Exit code 1 if any check fails.
 */
const fs = require('fs');
const crypto = require('crypto');

let CHECKS = 0, FAILURES = 0; const FAILNAMES = [];
function check(name, cond) { CHECKS++; if (!cond) { FAILURES++; FAILNAMES.push(name); } return !!cond; }

/* ---------------- Frac ---------------- */
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
class Frac {
  constructor(n, d) {
    if (d === undefined) d = 1n;
    if (typeof n === 'number') n = BigInt(n);
    if (typeof d === 'number') d = BigInt(d);
    if (d === 0n) throw new Error('Frac: division by zero');
    if (d < 0n) { n = -n; d = -d; }
    let g = bgcd(n, d); if (g === 0n) g = 1n;
    if (g > 1n) { n /= g; d /= g; }
    this.n = n; this.d = d;
  }
  add(o) { return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Frac(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return new Frac(this.n * o.n, this.d * o.d); }
  div(o) { return new Frac(this.n * o.d, this.d * o.n); }
  neg() { return new Frac(-this.n, this.d); }
  abs() { return new Frac(this.n < 0n ? -this.n : this.n, this.d); }
  cmp(o) { const l = this.n * o.d, r = o.n * this.d; return l < r ? -1 : (l > r ? 1 : 0); }
  isZero() { return this.n === 0n; }
  isInt() { return this.d === 1n; }
  eq(o) { return this.n === o.n && this.d === o.d; }
  key() { return this.n.toString() + '/' + this.d.toString(); }
  toString() { return this.d === 1n ? this.n.toString() : this.n.toString() + '/' + this.d.toString(); }
}
const F = (n, d) => new Frac(n, d);
const ZERO = F(0), ONE = F(1), TWO = F(2);

/* ---------------- vectors (Frac[4]) ---------------- */
const vadd = (a, b) => [a[0].add(b[0]), a[1].add(b[1]), a[2].add(b[2]), a[3].add(b[3])];
const vsub = (a, b) => [a[0].sub(b[0]), a[1].sub(b[1]), a[2].sub(b[2]), a[3].sub(b[3])];
const vneg = (a) => [a[0].neg(), a[1].neg(), a[2].neg(), a[3].neg()];
const vdot = (a, b) => a[0].mul(b[0]).add(a[1].mul(b[1])).add(a[2].mul(b[2])).add(a[3].mul(b[3]));
const vscale = (a, f) => [a[0].mul(f), a[1].mul(f), a[2].mul(f), a[3].mul(f)];
const vnorm2 = (a) => vdot(a, a);
const vkey = (a) => a.map(x => x.key()).join(',');
function vcmp(a, b) { for (let i = 0; i < 4; i++) { const c = a[i].cmp(b[i]); if (c !== 0) return c; } return 0; }
function vsetEq(A, B) { if (A.length !== B.length) return false; const ka = A.map(vkey).sort(), kb = B.map(vkey).sort(); for (let i = 0; i < ka.length; i++) if (ka[i] !== kb[i]) return false; return true; }

/* ---------------- lattice L(m) = D4 + Z(1/m)*delta ---------------- */
const DELTA = [ONE, ONE, ONE, ONE];
function inD4(x) { // x: Frac[4]
  for (let i = 0; i < 4; i++) if (!x[i].isInt()) return false;
  const s = x[0].add(x[1]).add(x[2]).add(x[3]);
  if (!s.isInt()) return false;
  return (s.n % 2n) === 0n;
}
function inL(x, m) { // x: Frac[4]; x in L(m)?
  const mi = [x[0].mul(F(m)), x[1].mul(F(m)), x[2].mul(F(m)), x[3].mul(F(m))];
  let k0 = null;
  for (const v of mi) {
    if (!v.isInt()) return false;
    const k = ((v.n % BigInt(m)) + BigInt(m)) % BigInt(m);
    if (k0 === null) k0 = k; else if (k !== k0) return false;
  }
  const s = mi[0].add(mi[1]).add(mi[2]).add(mi[3]);
  const t = s.sub(new Frac(4n * k0)); // m*sum(x) - 4k
  return (t.n % BigInt(2 * m)) === 0n;
}

/* window: all w = d + (k/m)*delta, d in Z^4 (even sum), k in [0,m), |w|^2*m^2 <= B2 */
function windowDK(m, B2) {
  const out = []; const R = 3;
  for (let d1 = -R; d1 <= R; d1++) for (let d2 = -R; d2 <= R; d2++) for (let d3 = -R; d3 <= R; d3++) for (let d4 = -R; d4 <= R; d4++) {
    const s = d1 + d2 + d3 + d4; if ((s & 1) !== 0) continue;
    const q = d1 * d1 + d2 * d2 + d3 * d3 + d4 * d4;
    for (let k = 0; k < m; k++) {
      if (m * m * q + 2 * k * m * s + 4 * k * k <= B2) out.push([d1, d2, d3, d4, k]);
    }
  }
  return out;
}
function dkToVec(dk, m) {
  const kk = F(dk[4], m);
  return [F(dk[0]).add(kk), F(dk[1]).add(kk), F(dk[2]).add(kk), F(dk[3]).add(kk)];
}

/* relevant vectors of L(m), complete window |v|^2 <= 4 */
function relevant(m) {
  const B2 = 4 * m * m;
  const win = windowDK(m, B2);
  const rel = [];
  for (const cand of win) {
    const [d1, d2, d3, d4, k] = cand;
    if (d1 === 0 && d2 === 0 && d3 === 0 && d4 === 0 && k === 0) continue;
    const v = dkToVec(cand, m);
    const half = [v[0].div(TWO), v[1].div(TWO), v[2].div(TWO), v[3].div(TWO)];
    if (inL(half, m)) continue; // v in 2L
    // empty-diameter test
    const sv = d1 + d2 + d3 + d4; let ok = true;
    for (const u of win) {
      const [e1, e2, e3, e4, kk] = u;
      if (e1 === 0 && e2 === 0 && e3 === 0 && e4 === 0 && kk === 0) continue;
      if (e1 === d1 && e2 === d2 && e3 === d3 && e4 === d4 && kk === k) continue;
      const su = e1 + e2 + e3 + e4, qu = e1 * e1 + e2 * e2 + e3 * e3 + e4 * e4;
      const dot = m * m * (e1 * d1 + e2 * d2 + e3 * d3 + e4 * d4) + kk * m * sv + k * m * su + 4 * kk * k;
      const u2 = m * m * qu + 2 * kk * m * su + 4 * kk * kk;
      if (u2 <= dot) { ok = false; break; }
    }
    if (ok) rel.push(v);
  }
  rel.sort(vcmp);
  return rel;
}

/* ---------------- linear algebra (exact) ---------------- */
function solve4(A, rhs) { // A: 4 rows of Frac[4]; solve A x = rhs; null if singular
  const M = A.map((row, i) => [row[0], row[1], row[2], row[3], rhs[i]]);
  const where = [-1, -1, -1, -1];
  let r = 0;
  for (let c = 0; c < 4; c++) {
    let p = -1;
    for (let i = r; i < 4; i++) if (!M[i][c].isZero()) { p = i; break; }
    if (p < 0) continue;
    const t = M[r]; M[r] = M[p]; M[p] = t;
    for (let i = 0; i < 4; i++) {
      if (i !== r && !M[i][c].isZero()) {
        const f = M[i][c].div(M[r][c]);
        for (let j = c; j <= 4; j++) M[i][j] = M[i][j].sub(f.mul(M[r][j]));
      }
    }
    where[c] = r; r++;
  }
  for (let c = 0; c < 4; c++) if (where[c] < 0) return null;
  const x = [];
  for (let c = 0; c < 4; c++) x.push(M[where[c]][4].div(M[where[c]][c]));
  return x;
}
function solveN(A, rhs) { // A: k rows of Frac[k]; null if singular
  const k = A.length;
  const M = A.map((row, i) => [...row, rhs[i]]);
  const where = new Array(k).fill(-1);
  let r = 0;
  for (let c = 0; c < k; c++) {
    let p = -1;
    for (let i = r; i < k; i++) if (!M[i][c].isZero()) { p = i; break; }
    if (p < 0) continue;
    const t = M[r]; M[r] = M[p]; M[p] = t;
    for (let i = 0; i < k; i++) {
      if (i !== r && !M[i][c].isZero()) {
        const f = M[i][c].div(M[r][c]);
        for (let j = c; j <= k; j++) M[i][j] = M[i][j].sub(f.mul(M[r][j]));
      }
    }
    where[c] = r; r++;
  }
  for (let c = 0; c < k; c++) if (where[c] < 0) return null;
  const x = [];
  for (let c = 0; c < k; c++) x.push(M[where[c]][k].div(M[where[c]][c]));
  return x;
}
function det4(A) { // Frac 4x4 determinant by cofactor expansion
  let sum = ZERO;
  const sgn = p => { let s = 1; for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) if (p[i] > p[j]) s = -s; return s; };
  const perm = (arr, cur) => {
    if (cur.length === 4) {
      let t = ONE;
      for (let i = 0; i < 4; i++) t = t.mul(A[i][cur[i]]);
      sum = sum.add(F(sgn(cur)).mul(t));
      return;
    }
    for (let j = 0; j < 4; j++) if (!cur.includes(j)) { cur.push(j); perm(arr, cur); cur.pop(); }
  };
  perm(A, []);
  return sum;
}
function affineDim(pts) { // pts: Frac[4][]
  if (pts.length === 1) return 0;
  const rows = pts.slice(1).map(p => vsub(p, pts[0]));
  const M = rows.map(r => [r[0], r[1], r[2], r[3]]);
  const k = M.length; let rank = 0;
  for (let c = 0; c < 4 && rank < k; c++) {
    let p = -1;
    for (let i = rank; i < k; i++) if (!M[i][c].isZero()) { p = i; break; }
    if (p < 0) continue;
    const t = M[rank]; M[rank] = M[p]; M[p] = t;
    for (let i = 0; i < k; i++) {
      if (i !== rank && !M[i][c].isZero()) {
        const f = M[i][c].div(M[rank][c]);
        for (let j = c; j < 4; j++) M[i][j] = M[i][j].sub(f.mul(M[rank][j]));
      }
    }
    rank++;
  }
  return rank;
}
function nullNormal(r1, r2, r3) { // n with n.r1 = n.r2 = n.r3 = 0 (Frac[4]); null if rank < 3
  const M = [r1.slice(), r2.slice(), r3.slice()];
  const where = [-1, -1, -1, -1]; let r = 0;
  for (let c = 0; c < 4 && r < 3; c++) {
    let p = -1;
    for (let i = r; i < 3; i++) if (!M[i][c].isZero()) { p = i; break; }
    if (p < 0) continue;
    const t = M[r]; M[r] = M[p]; M[p] = t;
    for (let i = 0; i < 3; i++) {
      if (i !== r && !M[i][c].isZero()) {
        const f = M[i][c].div(M[r][c]);
        for (let j = c; j < 4; j++) M[i][j] = M[i][j].sub(f.mul(M[r][j]));
      }
    }
    where[c] = r; r++;
  }
  if (r < 3) return null;
  // free column f0
  let f0 = -1;
  for (let c = 0; c < 4; c++) if (where[c] < 0) { f0 = c; break; }
  const n = new Array(4).fill(ZERO);
  n[f0] = ONE;
  for (let c = 3; c >= 0; c--) {
    if (where[c] < 0) continue;
    const row = M[where[c]];
    let s = row[f0].neg(); // -sum_{j>f0} row[j]*n[j] with n[f0]=1
    n[c] = s; // pivot is 1 after full reduction? not necessarily; divide
  }
  // careful: rows are reduced w.r.t. pivot columns; pivot value M[where[c]][c]
  for (let c = 0; c < 4; c++) {
    if (where[c] < 0) continue;
    const pv = M[where[c]][c];
    if (!pv.eq(ONE)) n[c] = n[c].div(pv);
  }
  return n;
}

/* ---------------- Voronoi machinery ---------------- */
function halfspaces(rel) { return rel.map(v => ({ v, c: vnorm2(v).div(TWO) })); }
function verticesOf(rel) {
  const hs = halfspaces(rel);
  const n = rel.length;
  const verts = []; const seen = new Set();
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) for (let d = c + 1; d < n; d++) {
    const idx = [a, b, c, d];
    const A = idx.map(i => rel[i]);
    const rhs = idx.map(i => hs[i].c);
    const x = solve4(A, rhs);
    if (!x) continue;
    let ok = true;
    for (const h of hs) { if (vdot(x, h.v).cmp(h.c) > 0) { ok = false; break; } }
    if (!ok) continue;
    const key = vkey(x);
    if (!seen.has(key)) { seen.add(key); verts.push(x); }
  }
  verts.sort(vcmp);
  return verts;
}
/* f-vector of V from rel + verts; also returns faces (vertex-index arrays + dims) */
function fvectorFaces(rel, verts) {
  const n = rel.length;
  const hs = halfspaces(rel);
  const masks = verts.map(x => { let msk = 0; for (let i = 0; i < n; i++) if (vdot(x, rel[i]).cmp(hs[i].c) === 0) msk |= (1 << i); return msk; });
  const faceMap = new Map(); // vertexset key -> {idxs, dim}
  const nv = verts.length;
  for (let S = 1; S < (1 << n); S++) {
    const vs = [];
    for (let j = 0; j < nv; j++) if ((masks[j] & S) === S) vs.push(j);
    if (vs.length === 0) continue;
    const key = vs.join(',');
    if (faceMap.has(key)) continue;
    faceMap.set(key, { idxs: vs, dim: affineDim(vs.map(j => verts[j])) });
  }
  const f = [0, 0, 0, 0];
  const faces = [];
  for (const { idxs, dim } of faceMap.values()) {
    if (dim >= 0 && dim <= 3) f[dim]++;
    faces.push({ idxs, dim });
  }
  faces.sort((p, q) => (p.dim - q.dim) || (p.idxs.length - q.idxs.length) || (p.idxs.join(',') < q.idxs.join(',') ? -1 : 1));
  return { f, faces };
}
/* on-set of center c (Frac[4]) w.r.t. window winFrac */
function onset(c, winFrac) {
  let best = null;
  for (const w of winFrac) {
    const d2 = vnorm2(vsub(c, w));
    if (best === null || d2.cmp(best) < 0) best = d2;
  }
  const on = [];
  for (const w of winFrac) if (vnorm2(vsub(c, w)).eq(best)) on.push(w);
  on.sort(vcmp);
  return { dist2: best, size: on.length, set: on };
}
/* min-norm point of the affine hull of pts (projection of 0) */
function affineHullCenter(pts) {
  const v0 = pts[0];
  const diffs = pts.slice(1).map(p => vsub(p, v0));
  const k = diffs.length;
  if (k === 0) return v0;
  const G = diffs.map(a => diffs.map(b => vdot(a, b)));
  const rhs = diffs.map(a => vdot(a, v0).neg());
  const t = solveN(G, rhs);
  if (!t) return v0; // degenerate; fall back
  let c = v0;
  for (let i = 0; i < k; i++) c = vadd(c, vscale(diffs[i], t[i]));
  return c;
}
/* Delaunay cell f-vector from its vertex set pts (Frac[4][]) via facet enumeration
 * + subset face method. Returns null if too big. */
function cellFvector(pts) {
  const n = pts.length;
  if (n < 5 || n > 24) return n < 5 ? { f: [n, 0, 0, 0], facets: 0, note: 'simplex-or-degenerate' } : null;
  const facets = []; const seenF = new Set();
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) for (let d = c + 1; d < n; d++) {
    const p1 = pts[a], p2 = pts[b], p3 = pts[c], p4 = pts[d];
    const N = nullNormal(vsub(p2, p1), vsub(p3, p1), vsub(p4, p1));
    if (!N) continue;
    const c0 = vdot(N, p1);
    let pos = 0, neg = 0;
    for (const p of pts) { const t = vdot(N, p).sub(c0).cmp(ZERO); if (t > 0) pos++; else if (t < 0) neg++; }
    if (pos > 0 && neg > 0) continue; // not supporting
    let Nn = N, c0n = c0;
    if (neg > 0) { Nn = vneg(N); c0n = c0.neg(); }
    // canonical: integer primitive, first nonzero positive
    let lcm = 1n;
    for (const f of Nn) lcm = lcm * f.d / bgcd(lcm, f.d);
    let ints = Nn.map(f => (f.n * lcm) / f.d);
    let g = 0n; for (const i of ints) g = bgcd(g, i);
    if (g === 0n) g = 1n;
    ints = ints.map(i => i / g);
    let c0i = c0n.mul(new Frac(lcm)).div(new Frac(g));
    const key = ints.join(',') + '|' + c0i.key();
    if (seenF.has(key)) continue;
    seenF.add(key);
    const vertsOn = [];
    for (let i = 0; i < n; i++) if (vdot(Nn, pts[i]).cmp(c0n) === 0) vertsOn.push(i);
    facets.push({ key, vertsOn });
  }
  facets.sort((p, q) => p.key < q.key ? -1 : (p.key > q.key ? 1 : 0));
  // subset face method over facets
  const nf = facets.length;
  const masks = pts.map((p, i) => { let msk = 0; for (let j = 0; j < nf; j++) if (facets[j].vertsOn.includes(i)) msk |= (1 << j); return msk; });
  const faceMap = new Map();
  for (let S = 1; S < (1 << nf); S++) {
    const vs = [];
    for (let j = 0; j < n; j++) if ((masks[j] & S) === S) vs.push(j);
    if (vs.length === 0) continue;
    const key = vs.join(',');
    if (faceMap.has(key)) continue;
    faceMap.set(key, affineDim(vs.map(j => pts[j])));
  }
  const f = [0, 0, 0, 0];
  for (const dim of faceMap.values()) if (dim >= 0 && dim <= 3) f[dim]++;
  return { f, facets: nf, euler: f[0] - f[1] + f[2] - f[3] };
}

/* orthogonal product reducibility of rel:
   L = A (+) B (orthogonal, both nontrivial) forces rel(L) = rel(A)-lifted ∪ rel(B)-lifted,
   i.e. a nontrivial partition rel = S ∪ Rest with span(S) . span(Rest) = 0.
   Any such partition is detected by a pair (v,w) taken from one side whose span W
   satisfies: rel ∩ W = S and Rest ⊥ span(v,w) (rank-1 sides appear as v=w; a k-factor
   product is caught by grouping). Enumerate all pairs (v,w) ∈ rel². */
function orthSplits(rel) {
  const O = [ZERO, ZERO, ZERO, ZERO];
  const out = [];
  for (const v of rel) for (const w of rel) {
    const dW = affineDim([O, v, w]);
    const S = [], Rest = [];
    for (const u of rel) (affineDim([O, u, v, w]) === dW ? S : Rest).push(u);
    if (S.length === 0 || Rest.length === 0) continue;
    if (Rest.every(u => vdot(u, v).isZero() && vdot(u, w).isZero())) out.push(vkey(v) + '||' + vkey(w));
  }
  return out;
}

/* ---------------- main ---------------- */
function main() {
  const log = {
    kit: 'diag-d4d-orth-1853z-20261215',
    family: 'D4d_m = D4 + Z(1/m)*delta, delta=(1,1,1,1)',
    method: 'exact BigInt rationals; complete window |v|^2<=4 (rho2<=rho2(D4)=1); relevant iff v not in 2L and closed diameter ball meets L in {0,v}',
    even: [], odd: [], checks: 0, failures: 0, failed_checks: []
  };
  const self = fs.readFileSync(__filename, 'utf8');
  log.script_sha256 = crypto.createHash('sha256').update(self).digest('hex');
  log.script_bytes = Buffer.byteLength(self, 'utf8');

  const B1 = [F(1, 2), F(1, 2), F(-1, 2), F(-1, 2)];
  const B2v = [F(1, 2), F(-1, 2), F(1, 2), F(-1, 2)];
  const B3v = [F(1, 2), F(-1, 2), F(-1, 2), F(1, 2)];
  const BB = [B1, B2v, B3v];

  /* ============ D1: even m ============ */
  const EVEN = [2, 4, 6, 8, 10, 12, 16, 20, 24, 32, 48, 64];
  const PINS = { 2: '1', 4: '13/16', 8: '49/64', 16: '193/256' };
  for (const m of EVEN) {
    const dm = vscale(DELTA, F(1, m));
    const rec = { m };
    // decomposition facts
    rec.b_in_L = BB.map(b => inL(b, m));
    check(`m=${m} b_i in L`, rec.b_in_L.every(Boolean));
    rec.delta_m_in_L = inL(dm, m);
    check(`m=${m} (1/m)delta in L`, rec.delta_m_in_L);
    let gramOK = true;
    for (let i = 0; i < 3; i++) {
      for (let j = 0; j < 3; j++) if (!vdot(BB[i], BB[j]).eq(i === j ? ONE : ZERO)) gramOK = false;
      if (!vdot(BB[i], DELTA).eq(ZERO)) gramOK = false;
    }
    check(`m=${m} Gram orthonormal`, gramOK);
    rec.det = det4([B1, B2v, B3v, dm]).toString();
    check(`m=${m} det = 2/m`, det4([B1, B2v, B3v, dm]).abs().eq(F(2, m)));
    let idxOK = true;
    for (let k = 1; k < m; k++) if (inD4(vscale(DELTA, F(k, m)))) idxOK = false;
    rec.index_m = idxOK;
    check(`m=${m} index m (no (k/m)delta in D4, 0<k<m)`, idxOK);
    // rel
    const rel = relevant(m);
    rec.rel_count = rel.length;
    const predRel = [B1, B2v, B3v, dm, vneg(B1), vneg(B2v), vneg(B3v), vneg(dm)];
    rec.rel_predicted_match = vsetEq(rel, predRel);
    check(`m=${m} rel == {+-b_i, +-(1/m)delta} (8)`, rel.length === 8 && rec.rel_predicted_match);
    rec.rel = rel.map(vkey);
    // vertices
    const verts = verticesOf(rel);
    rec.vertex_count = verts.length;
    const norms = verts.map(vnorm2);
    const rho2 = norms.reduce((a, b) => a.cmp(b) >= 0 ? a : b);
    rec.rho2 = rho2.toString();
    rec.iso = norms.every(x => x.eq(rho2));
    check(`m=${m} 16 vertices`, verts.length === 16);
    check(`m=${m} vertices iso, rho2 = 3/4+1/m^2`, rec.iso && rho2.eq(F(3, 4).add(F(1, m * m))));
    // predicted box vertices
    const predVerts = [];
    for (const s1 of [1, -1]) for (const s2 of [1, -1]) for (const s3 of [1, -1]) for (const st of [1, -1]) {
      predVerts.push(vadd(vadd(vscale(B1, F(s1, 2)), vscale(B2v, F(s2, 2))), vadd(vscale(B3v, F(s3, 2)), vscale(dm, F(st, 2)))));
    }
    check(`m=${m} vertices == box predictions`, vsetEq(verts, predVerts));
    // f-vector
    const { f } = fvectorFaces(rel, verts);
    rec.f_vector = f;
    check(`m=${m} f == (16,32,24,8)`, f[0] === 16 && f[1] === 32 && f[2] === 24 && f[3] === 8);
    // window for on-sets
    const win = windowDK(m, 4 * m * m);
    const winFrac = win.map(dk => dkToVec(dk, m));
    // onset hist over subsets of rel without opposite pairs
    const hist = { 1: {}, 2: {}, 3: {}, 4: {} };
    for (let S = 1; S < 256; S++) {
      let hasOpp = false;
      for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) if ((S >> i) & 1 && (S >> j) & 1 && vkey(rel[i]) === vkey(vneg(rel[j]))) hasOpp = true;
      if (hasOpp) continue;
      const size = ((S >> 0) & 1) + ((S >> 1) & 1) + ((S >> 2) & 1) + ((S >> 3) & 1) + ((S >> 4) & 1) + ((S >> 5) & 1) + ((S >> 6) & 1) + ((S >> 7) & 1);
      if (size === 0 || size > 4) continue;
      let c = [ZERO, ZERO, ZERO, ZERO];
      for (let i = 0; i < 8; i++) if ((S >> i) & 1) c = vadd(c, rel[i]);
      c = vscale(c, F(1, 2));
      const on = onset(c, winFrac);
      hist[size][on.size] = (hist[size][on.size] || 0) + 1;
    }
    rec.onset_hist = hist;
    const histOK = JSON.stringify(hist[1]) === '{"2":8}' && JSON.stringify(hist[2]) === '{"4":24}' && JSON.stringify(hist[3]) === '{"8":32}' && JSON.stringify(hist[4]) === '{"16":16}';
    check(`m=${m} onset hist {2:8,4:24,8:32,16:16}`, histOK);
    // ach witnesses
    const centers = { 2: vscale(B1, F(1, 2)), 4: vscale(vadd(B1, B2v), F(1, 2)), 8: vscale(vadd(vadd(B1, B2v), B3v), F(1, 2)), 16: vscale(vadd(vadd(vadd(B1, B2v), B3v), dm), F(1, 2)) };
    const ach = {};
    for (const k of [2, 4, 8, 16]) { const on = onset(centers[k], winFrac); ach[k] = on.size; }
    rec.ach_witnesses = ach;
    check(`m=${m} ach witnesses {2,4,8,16}`, ach[2] === 2 && ach[4] === 4 && ach[8] === 8 && ach[16] === 16);
    // Delaunay cells at vertices: on-set 16 = x + box offsets, box graph
    let cellsOK = true;
    const cellTypes = {};
    const offs = [];
    for (const s1 of [1, -1]) for (const s2 of [1, -1]) for (const s3 of [1, -1]) for (const st of [1, -1]) {
      offs.push(vadd(vadd(vscale(B1, F(s1, 2)), vscale(B2v, F(s2, 2))), vadd(vscale(B3v, F(s3, 2)), vscale(dm, F(st, 2)))));
    }
    for (const x of verts) {
      const on = onset(x, winFrac);
      const pred = offs.map(o => vadd(x, o));
      if (on.size !== 16 || !vsetEq(on.set, pred)) cellsOK = false;
      // box graph: each point has exactly 4 neighbors +-b_i, +-(1/m)delta
      for (const p of on.set) {
        let nb = 0;
        for (const g of [B1, B2v, B3v, dm, vneg(B1), vneg(B2v), vneg(B3v), vneg(dm)]) {
          if (on.set.some(q => vkey(q) === vkey(vadd(p, g)))) nb++;
        }
        if (nb !== 4) cellsOK = false;
      }
      const fk = '16,32,24,8';
      cellTypes[fk] = (cellTypes[fk] || 0) + 1;
    }
    rec.cells = cellTypes;
    check(`m=${m} Delaunay cells are 4-boxes {"16,32,24,8":16}`, cellsOK && JSON.stringify(cellTypes) === '{"16,32,24,8":16}');
    // pins
    if (PINS[m] !== undefined) {
      const pinOK = rho2.toString() === PINS[m] && rel.length === 8 && JSON.stringify(f) === '[16,32,24,8]' && ach[2] === 2 && ach[4] === 4 && ach[8] === 8 && ach[16] === 16 && JSON.stringify(cellTypes) === '{"16,32,24,8":16}' && histOK;
      rec.pin = { rho2: rho2.toString(), expected: PINS[m], match: pinOK };
      check(`m=${m} census pin`, pinOK);
    }
    // orthogonal split: even m must be reducible (4-fold rank-1 product) - positive control
    const splitsE = orthSplits(rel);
    rec.orth_splits = splitsE.length;
    check(`m=${m} orthogonal split found (rank-1 product, positive control)`, splitsE.length > 0);
    log.even.push(rec);
  }

  /* ============ D2: odd m ============ */
  const ODD = [3, 5, 7, 9, 11, 13];
  for (const m of ODD) {
    const dm = vscale(DELTA, F(1, m));
    const rec = { m };
    // non-collapse
    rec.b_in_L = [inL(B1, m), inL(B2v, m), inL(B3v, m)];
    check(`m=${m} b_i NOT in L (odd m)`, rec.b_in_L.every(x => !x));
    // rel: predicted 26 = {+-(1/m)d} u {12 mixed-sign roots} u {12 +-((m-1)/(2m)d-(e_i+e_j))}
    const rel = relevant(m);
    rec.rel_count = rel.length;
    const predRel = [dm, vneg(dm)];
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
      const rm = [ZERO, ZERO, ZERO, ZERO]; rm[i] = ONE; rm[j] = ONE.neg();
      predRel.push(rm); predRel.push(vneg(rm)); // mixed-sign roots e_i - e_j
      const rs = [ZERO, ZERO, ZERO, ZERO]; rs[i] = ONE; rs[j] = ONE;
      const v = vsub(vscale(DELTA, F(m - 1, 2 * m)), rs);
      predRel.push(v); predRel.push(vneg(v));
    }
    rec.rel_predicted_match = vsetEq(rel, predRel);
    check(`m=${m} rel == 26 predicted`, rel.length === 26 && rec.rel_predicted_match);
    rec.rel = rel.map(vkey);
    // vertices: predicted 56 in 5 types
    const verts = verticesOf(rel);
    rec.vertex_count = verts.length;
    check(`m=${m} 56 vertices`, verts.length === 56);
    const q4m = F(1, 4 * m), q4m2 = F(1, 4 * m * m);
    const predVerts = [];
    const put1 = (a, b) => { for (let i = 0; i < 4; i++) for (const sg of [1, -1]) { const p = [b, b, b, b]; p[i] = a; predVerts.push(vscale(p, F(sg))); } };
    put1(F(3 * m + 1).mul(q4m), F(-(m - 1)).mul(q4m));            // t1 (8)
    put1(F(3 * m - 1).mul(q4m), F(-(m + 1)).mul(q4m));            // t2 (8)
    put1(F(3 * m * m + 2 * m - 3).mul(q4m2), F(-m * m + 2 * m + 1).mul(q4m2)); // t3 (8)
    put1(F(-3 * m * m + 2 * m + 3).mul(q4m2), F(m * m + 2 * m - 1).mul(q4m2)); // t4 (8)
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {      // t5 (24)
      if (i === j) continue;
      for (const sg of [1, -1]) {
        const p = [F(-(m * m + 1)).mul(q4m2), F(-(m * m + 1)).mul(q4m2), F(-(m * m + 1)).mul(q4m2), F(-(m * m + 1)).mul(q4m2)];
        p[i] = F(3 * m * m - 1).mul(q4m2);
        p[j] = F(-(m * m - 3)).mul(q4m2);
        predVerts.push(vscale(p, F(sg)));
      }
    }
    rec.vertex_types_predicted_match = vsetEq(verts, predVerts);
    check(`m=${m} vertices == 56 predicted (5 types)`, rec.vertex_types_predicted_match);
    const norms = verts.map(vnorm2);
    const rho2 = norms.reduce((a, b) => a.cmp(b) >= 0 ? a : b);
    rec.rho2 = rho2.toString();
    const predRho2 = F(3 * m * m + 1, 4 * m * m);
    check(`m=${m} rho2 == (3m^2+1)/4m^2 = 3/4+1/(4m^2)`, rho2.eq(predRho2));
    const secNorm = F(3 * m * m * m * m - 2 * m * m + 3, 4 * m * m * m * m);
    const nMax = norms.filter(n => n.eq(rho2)).length;
    const nSec = norms.filter(n => n.eq(secNorm)).length;
    rec.iso_max_vertices = nMax; rec.secondary_vertices = nSec;
    rec.secondary_norm2 = secNorm.toString();
    check(`m=${m} 16 iso vertices at rho2`, nMax === 16);
    check(`m=${m} 40 vertices at (3m^4-2m^2+3)/4m^4`, nSec === 40 && nMax + nSec === 56);
    // W-map: y = x - ((m-1)/(4m))*(x.delta)*delta; constraints + norm identity
    const kf = F(m - 1, 4 * m);
    const cW = F(m * m + 1, 2 * m * m);
    const epsW = F(2, m * m);
    let wmapOK = true;
    for (const x of verts) {
      const s = vdot(x, DELTA);
      const y = vsub(x, vscale(DELTA, kf.mul(s)));
      const yd = vdot(y, DELTA);
      for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
        if (y[i].add(y[j]).abs().cmp(cW) > 0) wmapOK = false;   // |y_i+y_j| <= (m^2+1)/2m^2
        if (y[i].sub(y[j]).abs().cmp(ONE) > 0) wmapOK = false;   // |y_i-y_j| <= 1
      }
      if (yd.abs().cmp(epsW) > 0) wmapOK = false;                 // |y.delta| <= 2/m^2
      const nid = vnorm2(y).add(F(m * m - 1, 4).mul(yd).mul(yd)); // |x|^2 = |y|^2 + ((m^2-1)/4)(y.d)^2
      if (!nid.eq(vnorm2(x))) wmapOK = false;
    }
    rec.wmap_ok = wmapOK;
    check(`m=${m} W-map constraints + norm identity`, wmapOK);
    rec.vertices = verts.map(v => vkey(v));
    // f-vector
    const { f, faces } = fvectorFaces(rel, verts);
    rec.f_vector = f;
    const euler = f[0] - f[1] + f[2] - f[3];
    check(`m=${m} f == (56,144,114,26)`, f[0] === 56 && f[1] === 144 && f[2] === 114 && f[3] === 26);
    check(`m=${m} Euler f0-f1+f2-f3 == 0`, euler === 0);
    // window for on-sets
    const win = windowDK(m, 4 * m * m);
    const winFrac = win.map(dk => dkToVec(dk, m));
    // on-set at all vertices
    const vOn = verts.map(x => onset(x, winFrac));
    const sizeHist = {};
    for (const on of vOn) sizeHist[on.size] = (sizeHist[on.size] || 0) + 1;
    rec.vertex_onset_sizes = sizeHist;
    check(`m=${m} vertex on-set sizes {5:40, 8:16}`, JSON.stringify(sizeHist) === '{"5":40,"8":16}');
    // cross-polytope cells exactly at the 16 rho2 vertices
    let crossAtMax = true;
    for (let i = 0; i < verts.length; i++) {
      const isMax = vnorm2(verts[i]).eq(rho2);
      if (isMax !== (vOn[i].size === 8)) crossAtMax = false;
    }
    check(`m=${m} 8-point cells exactly at the 16 rho2 vertices`, crossAtMax);
    // Delaunay cell f-vectors for one representative per on-set size
    const cellTypes = {};
    const seenSizes = new Set();
    for (let i = 0; i < verts.length; i++) {
      const sz = vOn[i].size;
      if (seenSizes.has(sz)) continue;
      seenSizes.add(sz);
      const fv = cellFvector(vOn[i].set);
      cellTypes[sz + ':' + fv.f.join(',')] = sizeHist[sz];
      check(`m=${m} cell(size ${sz}) Euler`, fv.f[0] - fv.f[1] + fv.f[2] - fv.f[3] === 0);
    }
    rec.cells = cellTypes;
    check(`m=${m} cells {5:(5,10,10,5):40, 8:(8,24,32,16):16}`,
      JSON.stringify(cellTypes) === '{"5:5,10,10,5":40,"8:8,24,32,16":16}');
    // face-center onset scan (ach witnesses)
    const faceHist = {};
    const achFound = new Set();
    for (const face of faces) {
      if (face.dim === 0) continue;
      const c = affineHullCenter(face.idxs.map(j => verts[j]));
      const on = onset(c, winFrac);
      const key = face.dim + 'd:' + on.size;
      faceHist[key] = (faceHist[key] || 0) + 1;
      achFound.add(on.size);
    }
    rec.face_center_onset_hist = faceHist;
    rec.ach_witnesses_found = Array.from(achFound).sort((a, b) => a - b);
    // orthogonal split: odd m must be irreducible (no nontrivial orthogonal product)
    const splitsO = orthSplits(rel);
    rec.orth_splits = splitsO.length;
    check(`m=${m} rel irreducible (no nontrivial orthogonal split)`, splitsO.length === 0);
    log.odd.push(rec);
  }

  log.checks = CHECKS; log.failures = FAILURES; log.failed_checks = FAILNAMES;
  fs.writeFileSync('output/log.json', JSON.stringify(log, null, 1) + '\n');
  console.log('checks=' + CHECKS + ' failures=' + FAILURES);
  for (const n of FAILNAMES) console.log('FAIL: ' + n);
  console.log('even m: ' + log.even.map(r => r.m + '->rho2=' + r.rho2).join(' '));
  console.log('odd m: ' + log.odd.map(r => r.m + '->rho2=' + r.rho2 + ',f=' + JSON.stringify(r.f_vector) + ',onset=' + JSON.stringify(r.vertex_onset_sizes)).join(' '));
  process.exitCode = FAILURES > 0 ? 1 : 0;
}
main();
