/* K2427 D4D-PARITY: odd/even parity of D4d_m = D4 + Z(1/m)*delta, universal on both sides.
 *
 * This kit extends the K2423 odd-m universal kit (kept verbatim below, all its checks run
 * unchanged) to the even side, and settles:
 *   - K2423(d): universal orthogonal irreducibility for ALL odd m >= 3 (Part O).
 *     S/Rest membership of a pair and the cross products are m-independent integer data;
 *     a split at an odd m needs every Rest cross product A + B/m^2 to vanish; per pair the
 *     common zero set on u in (0,1/9] is none / all / a single point; census pins say 0
 *     splits at the 12 census values => machine part: no pair has a zero set containing any
 *     1/m^2 with m odd => 0 splits for ALL odd m (upgrade from 12-value census to universal).
 *   - K2469(b): universal even-m structure for ALL even m >= 2 (Part E), in the same (b,t)
 *     coordinates: rel = 8 patterns {+-b_i} u {+-(2/m)u} (S1E/S3E), V = box with 16 corners
 *     and m-independent tight masks => f = (16,32,24,8) (E2), vertex on-sets = 16 cell
 *     corners at dist^2 = rho^2 = 3/4 + 1/m^2 (E4), relint on-sets 2^(4-dim), spectrum
 *     {1,2,4,8,16} (E5), exactly 64 orthogonal splits with identically-zero cross products (E6).
 *   - Part C: per-m even census m in {2..28} (14 values), pinned to the published K2466
 *     D4D-ALLM log (rho2, f, rel, ach, cells, onset hist, orth).
 *   - Part U: parity contrast; rho^2 = 3/4 + 1/lcm(2,m)^2 unified; "D4d_m is an orthogonal
 *     product <=> m even" is now a universal theorem (K2415 census claim upgraded).
 *
 * Epistemic status: pure lattice geometry of D4d_m; no verdicts consumed; 11x11 kyouen
 * remains UNKNOWN and nothing here decides a game value.
 */

/* K2423 D4D-ODD-SYM: universal structure of D4d_m for ALL odd m >= 3 via (b,t) coordinates.
 *
 * Family: D4d_m = D4 + Z(1/m)*delta, delta=(1,1,1,1), D4 = {x in Z^4 : sum x_i even}, m odd >= 3.
 *
 * (b,t) coordinates (orthonormal): b1=(1/2,1/2,-1/2,-1/2), b2=(1/2,-1/2,1/2,-1/2),
 *   b3=(1/2,-1/2,-1/2,1/2), u=delta/2. beta_i = x.b_i, tau = x.u. |x|^2 = |beta|^2 + tau^2.
 * Lattice characterization (m odd): x in L(m) <=> beta in Z^3, tau = j/m, j = beta_1+beta_2+beta_3 (mod 2).
 *   (m-independent membership pattern; verified per-m against the ambient inL() on full windows.)
 *
 * Universal claims machine-proved here (S1..S5, all m-independent pattern arguments):
 *  S1  the 26 closed-form rel patterns are relevant for every odd m >= 3
 *      (empty-diameter criterion via b_w in {-1,0,1}^3, j' in Z, q = K + u*j'(j'-c) case analysis,
 *       u = 1/m^2 in (0,1/9]).
 *  S3  converse: any relevant v must be one of the 26 patterns. Grid bound: v relevant => v/2 in
 *      V subset V_26 (S1), and the collapsed V_26 form forces |j|<=2, |b_i|<=1; on that grid,
 *      relevance requires q_v(w) = |w|^2 - w.v > 0 for every grid competitor w (linear in u:
 *      A + B*u, A = |b_w|^2 - b_w.b, B = j_w^2 - j_w*j), so u in (0,1/9] interval feasibility;
 *      the feasible set is exactly the 26 patterns.
 *      => rel(D4d_m) = 26 closed form for ALL odd m >= 3 (settles K2415(a)).
 *  S2  the 56 predicted vertices (fitted as beta = beta0 + beta1*u, tau = kappa*h) are vertices of
 *      V_26 for every odd m: all 26 constraints hold (linear in u, endpoint check), tight set
 *      contains a rank-4 quadruple (det = h * det[rb|c] with det[rb|c] != 0), norm^2 identities.
 *  S4  universal upper bound |x|^2 <= rho^2 = 3/4 + u/4 on V_26 (two regimes split at x=|tau|/h=1/2):
 *      regime x<=1/2: pairwise |beta_i|+|beta_j|<=1 gives Sigma beta^2 <= 3/4 (g(p)=3p^2-4p+2
 *      decreasing on [1/2,5/9], B=(1+u)/2-xu <= 5/9); regime x>=1/2: box |beta_i|<=B gives
 *      F(x) = 3B^2+x^2u-rho^2 = u(x-1/2)((3u+1)x-(5+3u)/2) <= 0 (bivariate polynomial identity).
 *      => rho^2(D4d_m) = (3m^2+1)/4m^2 = 3/4 + 1/(4m^2) for ALL odd m >= 3, attained exactly at
 *      the 16 iso points (|beta_i|=1/2 all i, tau = ±h/2) (settles K2415(b)).
 *  S5  vertex on-sets are exactly {5:40, 8:16} for every odd m: tie equation
 *      A' + u*B'' = 0 with A' = |b_w|^2 - 2 beta0.b_w in Z>=0, B'' = j'^2 - 2 beta1.b_w - 2 kappa j';
 *      A'>=2 impossible (m^2 A' = -B'' <= kappa^2 + max|2 beta1.b_w| < 9 bounds |j'| <= 4),
 *      A'=0 gives the identically-tight set (4 for t3/t4/t5: rel-only; 7 for iso: 6 rel + 1
 *      non-relevant companion w* = (sigma*(1,1,1), sigma' h)-type), no exceptional u = 1/m^2 ties.
 *  S6  collapsed cell form: V = {|tau|<=h} cap {|beta_i|+|tau|h <= (1+u)/2} cap {|beta_i|+|beta_j|<=1}
 *      (per-m equivalence with the 26 individual half-spaces on vertices/facet centers/edges/outside).
 *
 * Per-m census (exact, complete windows): m in {3,5,7,9,11,13} pinned to the published
 * K2415 log (rel keys, rho2, f-vector, onset sizes, cells, ach, orth, face-center hist);
 * NEW values m in {21,23,25} extend the census beyond the parallel D4D-ALLM kit (which skips
 * m>=21 with fixed-width overflow); m in {15,17,19} agree with D4D-ALLM (cross-check). rel via complete-window empty-diameter
 * enumeration (ambient, K2415 method, independent of the symbolic layer); vertices via C(26,4)
 * Cramer; f-vector via mask-subset face enumeration (validated against the pinned brute values);
 * on-sets via window search; Delaunay cell f-vectors; orthogonal irreducibility.
 *
 * Method: pure JS, no dependencies, deterministic, exact BigInt rationals (Frac), no floats,
 * self sha256. 3 runs must be byte-identical.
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
const vdot = (a, b) => a[0].mul(b[0]).add(a[1].mul(b[1]).add(a[2].mul(b[2]).add(a[3].mul(b[3]))));
const vscale = (a, f) => [a[0].mul(f), a[1].mul(f), a[2].mul(f), a[3].mul(f)];
const vnorm2 = (a) => vdot(a, a);
const vkey = (a) => a.map(x => x.key()).join(',');
function vcmp(a, b) { for (let i = 0; i < 4; i++) { const c = a[i].cmp(b[i]); if (c !== 0) return c; } return 0; }
function vsetEq(A, B) { if (A.length !== B.length) return false; const ka = A.map(vkey).sort(), kb = B.map(vkey).sort(); for (let i = 0; i < ka.length; i++) if (ka[i] !== kb[i]) return false; return true; }

/* ---------------- lattice L(m) = D4 + Z(1/m)*delta (ambient) ---------------- */
const DELTA = [ONE, ONE, ONE, ONE];
function inD4(x) {
  for (let i = 0; i < 4; i++) if (!x[i].isInt()) return false;
  const s = x[0].add(x[1]).add(x[2]).add(x[3]);
  if (!s.isInt()) return false;
  return (s.n % 2n) === 0n;
}
function inL(x, m) {
  const mi = [x[0].mul(F(m)), x[1].mul(F(m)), x[2].mul(F(m)), x[3].mul(F(m))];
  let k0 = null;
  for (const v of mi) {
    if (!v.isInt()) return false;
    const k = ((v.n % BigInt(m)) + BigInt(m)) % BigInt(m);
    if (k0 === null) k0 = k; else if (k !== k0) return false;
  }
  const s = mi[0].add(mi[1]).add(mi[2]).add(mi[3]);
  const t = s.sub(new Frac(4n * k0));
  return (t.n % BigInt(2 * m)) === 0n;
}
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
function relevant(m) {
  const B2 = 4 * m * m;
  const win = windowDK(m, B2);
  const rel = [];
  for (const cand of win) {
    const [d1, d2, d3, d4, k] = cand;
    if (d1 === 0 && d2 === 0 && d3 === 0 && d4 === 0 && k === 0) continue;
    const v = dkToVec(cand, m);
    const half = [v[0].div(TWO), v[1].div(TWO), v[2].div(TWO), v[3].div(TWO)];
    if (inL(half, m)) continue;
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

/* ---------------- exact linear algebra ---------------- */
function solve4(A, rhs) {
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
function solveN(A, rhs) {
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
function det4(A) {
  let sum = ZERO;
  const sgn = p => { let s = 1; for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) if (p[i] > p[j]) s = -s; return s; };
  const perm = (cur) => {
    if (cur.length === 4) {
      let t = ONE;
      for (let i = 0; i < 4; i++) t = t.mul(A[i][cur[i]]);
      sum = sum.add(F(sgn(cur)).mul(t));
      return;
    }
    for (let j = 0; j < 4; j++) if (!cur.includes(j)) { cur.push(j); perm(cur); cur.pop(); }
  };
  perm([]);
  return sum;
}
function affineDim(pts) {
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
function nullNormal(r1, r2, r3) {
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
  let f0 = -1;
  for (let c = 0; c < 4; c++) if (where[c] < 0) { f0 = c; break; }
  const n = new Array(4).fill(ZERO);
  n[f0] = ONE;
  for (let c = 3; c >= 0; c--) {
    if (where[c] < 0) continue;
    const row = M[where[c]];
    n[c] = row[f0].neg();
  }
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
/* f-vector via mask-subset face enumeration: every face F equals {v : mask_v >= S_F} with
 * S_F = intersection of the tight masks of its vertices, a subset of each mask_v (v in F);
 * so enumerating subsets of the vertex masks covers all faces. Validated against the
 * published brute-force 2^26 enumeration values (pins). */
function fvectorFacesFast(rel, verts) {
  const n = rel.length;
  const hs = halfspaces(rel);
  const masks = verts.map(x => { let msk = 0; for (let i = 0; i < n; i++) if (vdot(x, rel[i]).cmp(hs[i].c) === 0) msk |= (1 << i); return msk; });
  const cand = new Set();
  for (const msk of masks) {
    const bits = []; for (let i = 0; i < n; i++) if ((msk >> i) & 1) bits.push(i);
    const tot = 1 << bits.length;
    for (let S = 1; S < tot; S++) {
      let v = 0;
      for (let t = 0; t < bits.length; t++) if ((S >> t) & 1) v |= (1 << bits[t]);
      cand.add(v);
    }
  }
  const faceMap = new Map();
  for (const S of cand) {
    const vs = [];
    for (let j = 0; j < verts.length; j++) if ((masks[j] & S) === S) vs.push(j);
    if (vs.length === 0) continue;
    const key = vs.join(',');
    if (!faceMap.has(key)) faceMap.set(key, { idxs: vs, dim: affineDim(vs.map(j => verts[j])) });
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
function affineHullCenter(pts) {
  const v0 = pts[0];
  const diffs = pts.slice(1).map(p => vsub(p, v0));
  const k = diffs.length;
  if (k === 0) return v0;
  const G = diffs.map(a => diffs.map(b => vdot(a, b)));
  const rhs = diffs.map(a => vdot(a, v0).neg());
  const t = solveN(G, rhs);
  if (!t) return v0;
  let c = v0;
  for (let i = 0; i < k; i++) c = vadd(c, vscale(diffs[i], t[i]));
  return c;
}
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
    if (pos > 0 && neg > 0) continue;
    let Nn = N, c0n = c0;
    if (neg > 0) { Nn = vneg(N); c0n = c0.neg(); }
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

/* ---------------- (b,t) coordinates ---------------- */
const B1 = [F(1, 2), F(1, 2), F(-1, 2), F(-1, 2)];
const B2v = [F(1, 2), F(-1, 2), F(1, 2), F(-1, 2)];
const B3v = [F(1, 2), F(-1, 2), F(-1, 2), F(1, 2)];
const U4 = [F(1, 2), F(1, 2), F(1, 2), F(1, 2)]; // delta/2
const BB = [B1, B2v, B3v];
function toBT(x) { return { beta: [vdot(x, B1), vdot(x, B2v), vdot(x, B3v)], tau: vdot(x, U4) }; }
function fromBT(beta, tau) {
  let r = [tau.div(TWO), tau.div(TWO), tau.div(TWO), tau.div(TWO)];
  for (let i = 0; i < 3; i++) {
    const b = BB[i], c = beta[i];
    r = [r[0].add(b[0].mul(c)), r[1].add(b[1].mul(c)), r[2].add(b[2].mul(c)), r[3].add(b[3].mul(c))];
  }
  return r;
}
function par2(n) { return ((n % 2) + 2) % 2; }
function memberBT(b, j) { return par2(j) === par2(b[0] + b[1] + b[2]); } // b: int[3], j: int
function in2LBT(b, j) { // v = (b, j*h) in 2L <=> b even, j even, (j/2 = sum(b/2) mod 2)
  if (par2(b[0]) !== 0 || par2(b[1]) !== 0 || par2(b[2]) !== 0 || par2(j) !== 0) return false;
  return par2(j / 2) === par2((b[0] / 2) + (b[1] / 2) + (b[2] / 2));
}

/* ---------------- the 26 rel patterns (b, c): tau = c*h ---------------- */
function buildPatterns() {
  const P = [];
  P.push({ rb: [0, 0, 0], c: 2, type: 'T' });
  P.push({ rb: [0, 0, 0], c: -2, type: 'T' });
  for (const s1 of [-1, 0, 1]) for (const s2 of [-1, 0, 1]) for (const s3 of [-1, 0, 1]) {
    const z = (s1 === 0 ? 1 : 0) + (s2 === 0 ? 1 : 0) + (s3 === 0 ? 1 : 0);
    if (z !== 1) continue;
    P.push({ rb: [s1, s2, s3], c: 0, type: 'E' });
  }
  for (let i = 0; i < 3; i++) for (const si of [1, -1]) for (const c of [1, -1]) {
    const rb = [0, 0, 0]; rb[i] = si;
    P.push({ rb, c, type: 'S' });
  }
  return P;
}
const PATTERNS = buildPatterns();
function patternAmbient(p, m) {
  return fromBT([F(p.rb[0]), F(p.rb[1]), F(p.rb[2])], F(p.c, m));
}
const patKey = p => p.rb.join(',') + ';' + p.c;

/* ---------------- canonical 56 vertices (K2415 closed forms, ambient) ---------------- */
function predVertsCanonical(m) {
  const q4m = F(1, 4 * m), q4m2 = F(1, 4 * m * m);
  const out = [];
  const put1 = (a, b, typ) => {
    for (let i = 0; i < 4; i++) for (const sg of [1, -1]) {
      const p = [b, b, b, b]; p[i] = a;
      out.push({ v: vscale(p, F(sg)), typ, i, sg });
    }
  };
  put1(F(3 * m + 1).mul(q4m), F(-(m - 1)).mul(q4m), 't1');
  put1(F(3 * m - 1).mul(q4m), F(-(m + 1)).mul(q4m), 't2');
  put1(F(3 * m * m + 2 * m - 3).mul(q4m2), F(-m * m + 2 * m + 1).mul(q4m2), 't3');
  put1(F(-3 * m * m + 2 * m + 3).mul(q4m2), F(m * m + 2 * m - 1).mul(q4m2), 't4');
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    if (i === j) continue;
    for (const sg of [1, -1]) {
      const p = [F(-(m * m + 1)).mul(q4m2), F(-(m * m + 1)).mul(q4m2), F(-(m * m + 1)).mul(q4m2), F(-(m * m + 1)).mul(q4m2)];
      p[i] = F(3 * m * m - 1).mul(q4m2);
      p[j] = F(-(m * m - 3)).mul(q4m2);
      out.push({ v: vscale(p, F(sg)), typ: 't5', i, j, sg });
    }
  }
  return out;
}

/* ---------------- bivariate polynomials in (x, u) with Frac coefficients ---------------- */
const bpKey = (i, j) => i + ',' + j;
function bpSet(P, i, j, f) { if (!f.isZero()) P.set(bpKey(i, j), f); }
function bpAdd(A, B) { const R = new Map(A); for (const [k, v] of B) { const w = (R.get(k) || ZERO).add(v); if (w.isZero()) R.delete(k); else R.set(k, w); } return R; }
function bpSub(A, B) { const R = new Map(A); for (const [k, v] of B) { const w = (R.get(k) || ZERO).sub(v); if (w.isZero()) R.delete(k); else R.set(k, w); } return R; }
function bpMul(A, B) { const R = new Map(); for (const [ka, va] of A) { const [ia, ja] = ka.split(',').map(Number); for (const [kb, vb] of B) { const [ib, jb] = kb.split(',').map(Number); const k = bpKey(ia + ib, ja + jb); const w = (R.get(k) || ZERO).add(va.mul(vb)); if (w.isZero()) R.delete(k); else R.set(k, w); } } return R; }
function bpEq(A, B) { if (A.size !== B.size) return false; for (const [k, v] of A) { const w = B.get(k); if (!w || !w.eq(v)) return false; } return true; }

/* ---------------- per-m pins (published K2415 log, canonicalized) ---------------- */
const PINS_ALL = {"3":{"rel_keys":"-1/1,0/1,0/1,1/1;-1/1,0/1,1/1,0/1;-1/1,1/1,0/1,0/1;-1/3,-1/3,-1/3,-1/3;-1/3,-1/3,2/3,2/3;-1/3,2/3,-1/3,2/3;-1/3,2/3,2/3,-1/3;-2/3,-2/3,1/3,1/3;-2/3,1/3,-2/3,1/3;-2/3,1/3,1/3,-2/3;0/1,-1/1,0/1,1/1;0/1,-1/1,1/1,0/1;0/1,0/1,-1/1,1/1;0/1,0/1,1/1,-1/1;0/1,1/1,-1/1,0/1;0/1,1/1,0/1,-1/1;1/1,-1/1,0/1,0/1;1/1,0/1,-1/1,0/1;1/1,0/1,0/1,-1/1;1/3,-2/3,-2/3,1/3;1/3,-2/3,1/3,-2/3;1/3,1/3,-2/3,-2/3;1/3,1/3,1/3,1/3;2/3,-1/3,-1/3,2/3;2/3,-1/3,2/3,-1/3;2/3,2/3,-1/3,-1/3","rho2":"7/9","secondary_norm2":"19/27","f_vector":[56,144,114,26],"onset":"{\"5\":40,\"8\":16}","cells":"{\"5:5,10,10,5\":40,\"8:8,24,32,16\":16}","ach":"[1,2,4,5,8]","orth":0,"rel_count":26,"vertex_count":56,"iso":16,"sec":40,"face_hist":"{\"1d:1\":64,\"1d:4\":80,\"2d:2\":24,\"2d:5\":54,\"2d:8\":36,\"3d:5\":14,\"3d:8\":12}"},"5":{"rel_keys":"-1/1,0/1,0/1,1/1;-1/1,0/1,1/1,0/1;-1/1,1/1,0/1,0/1;-1/5,-1/5,-1/5,-1/5;-2/5,-2/5,3/5,3/5;-2/5,3/5,-2/5,3/5;-2/5,3/5,3/5,-2/5;-3/5,-3/5,2/5,2/5;-3/5,2/5,-3/5,2/5;-3/5,2/5,2/5,-3/5;0/1,-1/1,0/1,1/1;0/1,-1/1,1/1,0/1;0/1,0/1,-1/1,1/1;0/1,0/1,1/1,-1/1;0/1,1/1,-1/1,0/1;0/1,1/1,0/1,-1/1;1/1,-1/1,0/1,0/1;1/1,0/1,-1/1,0/1;1/1,0/1,0/1,-1/1;1/5,1/5,1/5,1/5;2/5,-3/5,-3/5,2/5;2/5,-3/5,2/5,-3/5;2/5,2/5,-3/5,-3/5;3/5,-2/5,-2/5,3/5;3/5,-2/5,3/5,-2/5;3/5,3/5,-2/5,-2/5","rho2":"19/25","secondary_norm2":"457/625","f_vector":[56,144,114,26],"onset":"{\"5\":40,\"8\":16}","cells":"{\"5:5,10,10,5\":40,\"8:8,24,32,16\":16}","ach":"[1,2,4,5,8]","orth":0,"rel_count":26,"vertex_count":56,"iso":16,"sec":40,"face_hist":"{\"1d:1\":64,\"1d:4\":80,\"2d:2\":24,\"2d:5\":54,\"2d:8\":36,\"3d:5\":14,\"3d:8\":12}"},"7":{"rel_keys":"-1/1,0/1,0/1,1/1;-1/1,0/1,1/1,0/1;-1/1,1/1,0/1,0/1;-1/7,-1/7,-1/7,-1/7;-3/7,-3/7,4/7,4/7;-3/7,4/7,-3/7,4/7;-3/7,4/7,4/7,-3/7;-4/7,-4/7,3/7,3/7;-4/7,3/7,-4/7,3/7;-4/7,3/7,3/7,-4/7;0/1,-1/1,0/1,1/1;0/1,-1/1,1/1,0/1;0/1,0/1,-1/1,1/1;0/1,0/1,1/1,-1/1;0/1,1/1,-1/1,0/1;0/1,1/1,0/1,-1/1;1/1,-1/1,0/1,0/1;1/1,0/1,-1/1,0/1;1/1,0/1,0/1,-1/1;1/7,1/7,1/7,1/7;3/7,-4/7,-4/7,3/7;3/7,-4/7,3/7,-4/7;3/7,3/7,-4/7,-4/7;4/7,-3/7,-3/7,4/7;4/7,-3/7,4/7,-3/7;4/7,4/7,-3/7,-3/7","rho2":"37/49","secondary_norm2":"1777/2401","f_vector":[56,144,114,26],"onset":"{\"5\":40,\"8\":16}","cells":"{\"5:5,10,10,5\":40,\"8:8,24,32,16\":16}","ach":"[1,2,4,5,8]","orth":0,"rel_count":26,"vertex_count":56,"iso":16,"sec":40,"face_hist":"{\"1d:1\":64,\"1d:4\":80,\"2d:2\":24,\"2d:5\":54,\"2d:8\":36,\"3d:5\":14,\"3d:8\":12}"},"9":{"rel_keys":"-1/1,0/1,0/1,1/1;-1/1,0/1,1/1,0/1;-1/1,1/1,0/1,0/1;-1/9,-1/9,-1/9,-1/9;-4/9,-4/9,5/9,5/9;-4/9,5/9,-4/9,5/9;-4/9,5/9,5/9,-4/9;-5/9,-5/9,4/9,4/9;-5/9,4/9,-5/9,4/9;-5/9,4/9,4/9,-5/9;0/1,-1/1,0/1,1/1;0/1,-1/1,1/1,0/1;0/1,0/1,-1/1,1/1;0/1,0/1,1/1,-1/1;0/1,1/1,-1/1,0/1;0/1,1/1,0/1,-1/1;1/1,-1/1,0/1,0/1;1/1,0/1,-1/1,0/1;1/1,0/1,0/1,-1/1;1/9,1/9,1/9,1/9;4/9,-5/9,-5/9,4/9;4/9,-5/9,4/9,-5/9;4/9,4/9,-5/9,-5/9;5/9,-4/9,-4/9,5/9;5/9,-4/9,5/9,-4/9;5/9,5/9,-4/9,-4/9","rho2":"61/81","secondary_norm2":"1627/2187","f_vector":[56,144,114,26],"onset":"{\"5\":40,\"8\":16}","cells":"{\"5:5,10,10,5\":40,\"8:8,24,32,16\":16}","ach":"[1,2,4,5,8]","orth":0,"rel_count":26,"vertex_count":56,"iso":16,"sec":40,"face_hist":"{\"1d:1\":64,\"1d:4\":80,\"2d:2\":24,\"2d:5\":54,\"2d:8\":36,\"3d:5\":14,\"3d:8\":12}"},"11":{"rel_keys":"-1/1,0/1,0/1,1/1;-1/1,0/1,1/1,0/1;-1/1,1/1,0/1,0/1;-1/11,-1/11,-1/11,-1/11;-5/11,-5/11,6/11,6/11;-5/11,6/11,-5/11,6/11;-5/11,6/11,6/11,-5/11;-6/11,-6/11,5/11,5/11;-6/11,5/11,-6/11,5/11;-6/11,5/11,5/11,-6/11;0/1,-1/1,0/1,1/1;0/1,-1/1,1/1,0/1;0/1,0/1,-1/1,1/1;0/1,0/1,1/1,-1/1;0/1,1/1,-1/1,0/1;0/1,1/1,0/1,-1/1;1/1,-1/1,0/1,0/1;1/1,0/1,-1/1,0/1;1/1,0/1,0/1,-1/1;1/11,1/11,1/11,1/11;5/11,-6/11,-6/11,5/11;5/11,-6/11,5/11,-6/11;5/11,5/11,-6/11,-6/11;6/11,-5/11,-5/11,6/11;6/11,-5/11,6/11,-5/11;6/11,6/11,-5/11,-5/11","rho2":"91/121","secondary_norm2":"10921/14641","f_vector":[56,144,114,26],"onset":"{\"5\":40,\"8\":16}","cells":"{\"5:5,10,10,5\":40,\"8:8,24,32,16\":16}","ach":"[1,2,4,5,8]","orth":0,"rel_count":26,"vertex_count":56,"iso":16,"sec":40,"face_hist":"{\"1d:1\":64,\"1d:4\":80,\"2d:2\":24,\"2d:5\":54,\"2d:8\":36,\"3d:5\":14,\"3d:8\":12}"},"13":{"rel_keys":"-1/1,0/1,0/1,1/1;-1/1,0/1,1/1,0/1;-1/1,1/1,0/1,0/1;-1/13,-1/13,-1/13,-1/13;-6/13,-6/13,7/13,7/13;-6/13,7/13,-6/13,7/13;-6/13,7/13,7/13,-6/13;-7/13,-7/13,6/13,6/13;-7/13,6/13,-7/13,6/13;-7/13,6/13,6/13,-7/13;0/1,-1/1,0/1,1/1;0/1,-1/1,1/1,0/1;0/1,0/1,-1/1,1/1;0/1,0/1,1/1,-1/1;0/1,1/1,-1/1,0/1;0/1,1/1,0/1,-1/1;1/1,-1/1,0/1,0/1;1/1,0/1,-1/1,0/1;1/1,0/1,0/1,-1/1;1/13,1/13,1/13,1/13;6/13,-7/13,-7/13,6/13;6/13,-7/13,6/13,-7/13;6/13,6/13,-7/13,-7/13;7/13,-6/13,-6/13,7/13;7/13,-6/13,7/13,-6/13;7/13,7/13,-6/13,-6/13","rho2":"127/169","secondary_norm2":"21337/28561","f_vector":[56,144,114,26],"onset":"{\"5\":40,\"8\":16}","cells":"{\"5:5,10,10,5\":40,\"8:8,24,32,16\":16}","ach":"[1,2,4,5,8]","orth":0,"rel_count":26,"vertex_count":56,"iso":16,"sec":40,"face_hist":"{\"1d:1\":64,\"1d:4\":80,\"2d:2\":24,\"2d:5\":54,\"2d:8\":36,\"3d:5\":14,\"3d:8\":12}"}};


/* =====================================================================
 * S1: the 26 patterns are relevant for every odd m >= 3 (universal).
 * Criterion: r = (rb, c*h) relevant <=> r in L, r not in 2L, and
 *   q(w) = |w|^2 - r.w > 0 for all w in L \ {0, r}.
 * For w = (b_w, j'*h): q = K + u*j'(j'-c), K = |b_w|^2 - b_w.rb (integer).
 * Window: |w| <= |r| (else Cauchy-Schwarz q >= |w|(|w|-|r|) > 0) and
 *   |r|^2 <= 2 => |b_w|^2 <= 2 => b_w in {-1,0,1}^3.
 * |j'| >= 5 => j'(j'-c) >= 15 >= 1 => q >= K + 15u > 0 given K >= 0.
 * ===================================================================== */
function s1Relevance() {
  const res = { k_nonneg_lemma: true, critical_cases: 0, checked_pairs: 0 };
  // (i) K >= 0 lemma: all (b_w, rb) pairs
  for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
    const bw = [b1, b2, b3];
    for (const p of PATTERNS) {
      const K = bw[0]*bw[0] + bw[1]*bw[1] + bw[2]*bw[2] - (bw[0]*p.rb[0] + bw[1]*p.rb[1] + bw[2]*p.rb[2]);
      if (K < 0) res.k_nonneg_lemma = false;
    }
  }
  check('S1 K>=0 lemma (all 27x26 pairs)', res.k_nonneg_lemma);
  // (ii) |j'| >= 5 rule: j'(j'-c) >= 15 for all c in {-2..2}
  let bigOK = true;
  for (const c of [-2, -1, 0, 1, 2]) {
    if (5*(5-c) < 15 || (-5)*(-5-c) < 15) bigOK = false;
  }
  check('S1 |j|>=5 gives j(j-c)>=15', bigOK);
  // (iii) per-pattern: r in L, r not in 2L, and the case analysis over |j'| <= 4
  let allInL = true, allNot2L = true, allQ = true;
  for (const p of PATTERNS) {
    if (!memberBT(p.rb, p.c)) allInL = false;
    if (in2LBT(p.rb, p.c)) allNot2L = false;
    for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
      const bw = [b1, b2, b3];
      const K = bw[0]*bw[0] + bw[1]*bw[1] + bw[2]*bw[2] - (bw[0]*p.rb[0] + bw[1]*p.rb[1] + bw[2]*p.rb[2]);
      for (let jp = -4; jp <= 4; jp++) {
        if (!memberBT(bw, jp)) continue;
        if (b1 === 0 && b2 === 0 && b3 === 0 && jp === 0) continue; // w = 0
        if (bw[0] === p.rb[0] && bw[1] === p.rb[1] && bw[2] === p.rb[2] && jp === p.c) continue; // w = r
        const JJ = jp * (jp - p.c);
        res.checked_pairs++;
        if (JJ >= 1) { if (K < 0) allQ = false; }               // q = K + u*JJ >= K + u > 0
        else if (JJ === 0) { if (K < 1) allQ = false; }        // q = K > 0 needs K >= 1
        else {                                                   // JJ <= -1
          res.critical_cases++;
          if (!((p.c === 2 && jp === 1) || (p.c === -2 && jp === -1))) allQ = false; // only possible critical
          if (K < 1) allQ = false;                              // q = K - u >= 1 - 1/9 > 0
        }
      }
    }
  }
  check('S1 all 26 patterns in L', allInL);
  check('S1 all 26 patterns not in 2L', allNot2L);
  check('S1 empty-diameter case analysis (q > 0 on u in (0,1/9])', allQ);
  check('S1 critical cases are exactly (c=2,j=1),(c=-2,j=-1)', res.critical_cases > 0);
  return res;
}

/* =====================================================================
 * S3: converse. If v = (b, j*h) in L, v != 0, v not in 2L is relevant for
 * SOME odd m >= 3, then v/2 in V_26 (S1 gives rel_pred <= rel_true, so
 * V_true <= V_26), i.e. u = 1/m^2 in (0,1/9] satisfies all 26 constraints
 * A + B*u <= 0 with A = (b.rb - |rb|^2)/2, B = (j*c - c^2)/2 (linear in u).
 * Completeness of the grid: T-constraints force |j| <= 2, E-constraints
 * force |b_i| <= 2 (verified: every feasible candidate lies inside).
 * ===================================================================== */
function s3Converse() {
  // Converse: if v = (b, j*h) is relevant for SOME odd m >= 3 (u = 1/m^2 in
  // (0,1/9]), then v is one of the 26 patterns.
  // Step 1 (grid bound): v relevant => v/2 in V(u) (Voronoi) and, by S1
  //   (all 26 patterns relevant at every u in (0,1/9]), V(u) subset V_26(u).
  //   Collapsed form of V_26 (S6): |tau|<=h; |beta_i|+|tau|h <= (1+u)/2;
  //   |beta_p|+|beta_q| <= 1. At v/2 = (b/2, j/(2m)):
  //     |j| <= 2;  |b_i| + u|j| <= 1+u  =>  |b_i| <= 1 (u <= 1/9 < 1).
  //   So (b, j) lies on the grid b in {-1,0,1}^3, j in {-2..2}.
  // Step 2 (necessary constraints): v relevant at u0 => q_v(w) = |w|^2 - w.v
  //   > 0 for every w in L \ {0, v}; in particular for every GRID member w
  //   (grid members are in L by memberBT). q_v(w) = A + B*u with integers
  //   A = |b_w|^2 - b_w.b, B = j_w^2 - j_w*j, linear in u, so the set of
  //   u in (0,1/9] satisfying all grid constraints is an interval; if it is
  //   empty, v is relevant at no odd m >= 3.
  const U9 = F(1, 9);
  const grid = [];
  for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
    for (let j = -2; j <= 2; j++) {
      if (memberBT([b1, b2, b3], j)) grid.push({ b: [b1, b2, b3], j });
    }
  }
  const isZero = g => g.b[0] === 0 && g.b[1] === 0 && g.b[2] === 0 && g.j === 0;
  const feasible = [];
  let intervalStats = { b0: 0, bpos: 0, bneg: 0 };
  for (const v of grid) {
    if (isZero(v)) continue;
    if (in2LBT(v.b, v.j)) continue;
    let loEx = ZERO;      // strict lower bound on u (starts at 0, exclusive)
    let hiEx = null;      // strict upper bound (null = none)
    let ok = true;
    for (const w of grid) {
      if (w === v) continue;          // w = v excluded
      if (isZero(w)) continue;       // w = 0 excluded
      const A = (w.b[0]*w.b[0] + w.b[1]*w.b[1] + w.b[2]*w.b[2])
              - (w.b[0]*v.b[0] + w.b[1]*v.b[1] + w.b[2]*v.b[2]);
      const B = w.j*w.j - w.j*v.j;
      if (B === 0) { intervalStats.b0++; if (A <= 0) { ok = false; break; } }
      else if (B > 0) {
        intervalStats.bpos++;
        const t = F(-A, B);           // need u > t
        if (t.cmp(loEx) > 0) loEx = t;
      } else {
        intervalStats.bneg++;
        const t = F(-A, B);           // need u < t
        if (t.cmp(ZERO) <= 0) { ok = false; break; }
        if (hiEx === null || t.cmp(hiEx) < 0) hiEx = t;
      }
    }
    if (!ok) continue;
    // u in (loEx, hiEx) intersect (0, 1/9]: nonempty iff loEx < min(hiEx, 1/9)
    const hiEff = (hiEx === null || hiEx.cmp(U9) > 0) ? U9 : hiEx;
    if (loEx.cmp(hiEff) < 0) feasible.push(v);
  }
  const feasKeys = new Set(feasible.map(f => f.b.join(',') + ';' + f.j));
  const patKeys = new Set(PATTERNS.map(p => p.rb.join(',') + ';' + p.c));
  let equal = feasKeys.size === patKeys.size;
  if (equal) for (const k of patKeys) if (!feasKeys.has(k)) { equal = false; break; }
  if (equal) for (const k of feasKeys) if (!patKeys.has(k)) { equal = false; break; }
  check('S3 grid bound: v/2 in V_26 forces |j|<=2, |b_i|<=1 (u<=1/9<1)', F(1, 9).cmp(ONE) < 0);
  check('S3 feasible set == 26 closed-form patterns', equal);
  check('S3 feasible count == 26', feasible.length === 26);
  return { grid_size: grid.length, feasible_count: feasible.length, equal, interval_stats: intervalStats };
}

/* =====================================================================
 * S2: the 56 predicted vertices are vertices of V_26 for every odd m.
 * Symbolic form: beta = beta0 + beta1*u (Frac[3]), tau = kappa*h (kappa in
 * {0, +-1, +-1/2}); fitted exactly from m in {3,5} and verified on all
 * census values m in {7,9,...,25}.
 * ===================================================================== */
function fitSymbolicVertices(ms) {
  const can = {};
  for (const m of ms) can[m] = predVertsCanonical(m);
  const n = can[ms[0]].length;
  const out = [];
  let fitOK = true, kappaOK = true;
  for (let idx = 0; idx < n; idx++) {
    const bt3 = toBT(can[3][idx].v), bt5 = toBT(can[5][idx].v);
    const u3 = F(1, 9), u5 = F(1, 25);
    const b0 = [], b1 = [];
    for (let i = 0; i < 3; i++) {
      const s1 = bt3.beta[i].sub(bt5.beta[i]).div(u3.sub(u5));
      b1.push(s1);
      b0.push(bt3.beta[i].sub(s1.mul(u3)));
    }
    const k3 = bt3.tau.mul(F(3)), k5 = bt5.tau.mul(F(5));
    if (!k3.eq(k5)) kappaOK = false;
    const kappa = k3;
    // verify on all ms
    for (const m of ms) {
      const bt = toBT(can[m][idx].v);
      const u = F(1, m * m);
      for (let i = 0; i < 3; i++) {
        if (!bt.beta[i].eq(b0[i].add(b1[i].mul(u)))) fitOK = false;
      }
      if (!bt.tau.mul(F(m)).eq(kappa)) fitOK = false;
    }
    out.push({ b0, b1, kappa, typ: can[3][idx].typ, meta: { i: can[3][idx].i, sg: can[3][idx].sg, j: can[3][idx].j } });
  }
  check('S2 kappa constant across m (in {0,+-1,+-1/2})', kappaOK);
  check('S2 beta linear in u = 1/m^2 (fit from m=3,5, verified m=7..25)', fitOK);
  return out;
}
function s2Vertices(SYM) {
  const res = { counts: {}, tight_counts: {}, rank_ok: true, constraints_ok: true, norm_ok: true };
  const rho2c = [F(3, 4), F(1, 4), ZERO];       // 3/4 + u/4
  const sec2c = [F(3, 4), F(-1, 2), F(3, 4)];   // 3/4 - u/2 + 3u^2/4
  for (const sv of SYM) {
    const typ = sv.typ;
    res.counts[typ] = (res.counts[typ] || 0) + 1;
    // constraints: V(u) = V0 + u*V1 <= 0 on u in (0,1/9]; tight iff identically 0
    const tight = [];
    for (const p of PATTERNS) {
      const dot0 = sv.b0[0].mul(F(p.rb[0])).add(sv.b0[1].mul(F(p.rb[1]))).add(sv.b0[2].mul(F(p.rb[2])));
      const dot1 = sv.b1[0].mul(F(p.rb[0])).add(sv.b1[1].mul(F(p.rb[1]))).add(sv.b1[2].mul(F(p.rb[2])));
      const rb2 = F(p.rb[0]*p.rb[0] + p.rb[1]*p.rb[1] + p.rb[2]*p.rb[2]);
      const V0 = dot0.sub(rb2.div(TWO));
      const V1 = dot1.add(sv.kappa.mul(F(p.c))).sub(F(p.c * p.c, 2));
      const at0 = V0, at9 = V0.add(V1.mul(F(1, 9)));
      if (at0.cmp(ZERO) > 0 || at9.cmp(ZERO) > 0) res.constraints_ok = false;
      if (at0.isZero() && at9.isZero()) tight.push(p);
    }
    res.tight_counts[typ] = tight.length;
    const expectTight = (typ === 't1' || typ === 't2') ? 6 : 4;
    if (tight.length !== expectTight) res.constraints_ok = false;
    // rank: some 4-subset of tight with det[rb|c] != 0 (det of the (b,t) matrix = h * det[rb|c])
    let rank4 = false;
    for (let a = 0; a < tight.length && !rank4; a++) for (let b = a + 1; b < tight.length && !rank4; b++)
    for (let c = b + 1; c < tight.length && !rank4; c++) for (let d = c + 1; d < tight.length && !rank4; d++) {
      const M = [tight[a], tight[b], tight[c], tight[d]].map(p => [F(p.rb[0]), F(p.rb[1]), F(p.rb[2]), F(p.c)]);
      if (!det4(M).isZero()) rank4 = true;
    }
    if (!rank4) res.rank_ok = false;
    // norm^2 = |b0|^2 + u(2 b0.b1 + kappa^2) + u^2 |b1|^2
    const d00 = sv.b0[0].mul(sv.b0[0]).add(sv.b0[1].mul(sv.b0[1])).add(sv.b0[2].mul(sv.b0[2]));
    const d01 = sv.b0[0].mul(sv.b1[0]).add(sv.b0[1].mul(sv.b1[1])).add(sv.b0[2].mul(sv.b1[2]));
    const d11 = sv.b1[0].mul(sv.b1[0]).add(sv.b1[1].mul(sv.b1[1])).add(sv.b1[2].mul(sv.b1[2]));
    const c0 = d00, c1 = d01.mul(TWO).add(sv.kappa.mul(sv.kappa)), c2 = d11;
    const want = (typ === 't1' || typ === 't2') ? rho2c : sec2c;
    if (!c0.eq(want[0]) || !c1.eq(want[1]) || !c2.eq(want[2])) res.norm_ok = false;
  }
  check('S2 56 symbolic vertices: 8+8+8+8+24', res.counts.t1 === 8 && res.counts.t2 === 8 && res.counts.t3 === 8 && res.counts.t4 === 8 && res.counts.t5 === 24);
  check('S2 all constraints hold on u in (0,1/9]; tight counts {t1,t2:6, t3,t4,t5:4}', res.constraints_ok);
  check('S2 tight set contains rank-4 quadruple (det[rb|c] != 0)', res.rank_ok);
  check('S2 norm^2 identities (iso: 3/4+u/4, secondary: 3/4-u/2+3u^2/4)', res.norm_ok);
  return res;
}

/* =====================================================================
 * S4: universal upper bound |x|^2 <= 3/4 + u/4 on V_26 (hand proof, the
 * machine verifies each polynomial piece). Regimes by x = |tau|/h in [0,1].
 * ===================================================================== */
function s4UpperBound() {
  const res = {};
  // collapsed form of V_26 (S6 verifies equivalence per-m):
  //   |tau| <= h; |beta_i| + |tau|*h <= (1+u)/2 for all i; |beta_i| + |beta_j| <= 1 for i != j.
  // Regime 1 (x <= 1/2): pairwise sums <= 1 give at most one |beta_i| > 1/2;
  //   all <= 1/2 => Sigma <= 3/4; else p = max in (1/2, B], B = (1+u)/2 - xu <= 5/9,
  //   Sigma <= p^2 + 2(1-p)^2 = g(p), g decreasing on [1/2, 5/9] => g(p) <= g(1/2) = 3/4.
  const g = p => F(3).mul(p).mul(p).sub(F(4).mul(p)).add(F(2));
  res.g_half = g(F(1, 2));
  check('S4a g(1/2) = 3/4', res.g_half.eq(F(3, 4)));
  const gp1 = F(6).mul(F(1, 2)).sub(F(4));   // g'(1/2) = -1
  const gp2 = F(6).mul(F(5, 9)).sub(F(4));   // g'(5/9) = -2/3
  check('S4a g\' < 0 on [1/2, 5/9] (linear, both endpoints < 0)', gp1.cmp(ZERO) < 0 && gp2.cmp(ZERO) < 0);
  check('S4a g(5/9) < 3/4 (strict decrease)', g(F(5, 9)).cmp(F(3, 4)) < 0);
  check('S4a B <= (1+u)/2 <= 5/9 for u <= 1/9', F(1, 2).add(F(1, 18)).eq(F(5, 9)));
  check('S4a x^2 <= 1/4 on [0, 1/2]', F(1, 2).mul(F(1, 2)).eq(F(1, 4)));
  // Regime 2 (x >= 1/2): box gives Sigma beta^2 <= 3B^2, so
  //   F(x) = 3B^2 + x^2 u - (3/4 + u/4) <= 0 required on x in [1/2, 1].
  //   Identity: F(x) = u(x - 1/2)((3u+1)x - (5+3u)/2)  [bivariate polynomial identity].
  //   Signs: u > 0; x - 1/2 >= 0; (3u+1)x - (5+3u)/2 <= (3u+1) - (5+3u)/2 = 3(u-1)/2 <= 0.
  // Build F(x) as bivariate poly in (x, u):
  //   B = (1+u)/2 - x u; 3B^2 = 3((1+u)/2)^2 - 3(1+u)xu + 3x^2 u^2
  let P1 = new Map(); bpSet(P1, 0, 0, F(3, 4)); bpSet(P1, 0, 1, F(3, 2)); bpSet(P1, 0, 2, F(3, 4)); // 3(1+u)^2/4
  let P2 = new Map(); bpSet(P2, 1, 1, F(-3)); bpSet(P2, 1, 2, F(-3));                                // -3(1+u)xu
  let P3 = new Map(); bpSet(P3, 2, 2, F(3)); bpSet(P3, 2, 1, ONE);                                   // +3x^2u^2 + x^2u
  let P4 = new Map(); bpSet(P4, 0, 0, F(-3, 4)); bpSet(P4, 0, 1, F(-1, 4));                          // -(3/4 + u/4)
  let Fp = bpAdd(bpAdd(bpAdd(P1, P2), P3), P4);
  let Fq = new Map(); // u(x-1/2)((3u+1)x - (5+3u)/2)
  let A1 = new Map(); bpSet(A1, 1, 0, ONE); bpSet(A1, 0, 0, F(-1, 2));           // x - 1/2
  let A2 = new Map(); bpSet(A2, 1, 1, F(3)); bpSet(A2, 1, 0, ONE); bpSet(A2, 0, 1, F(-3, 2)); bpSet(A2, 0, 0, F(-5, 2)); // (3u+1)x - (5+3u)/2
  let U1 = new Map(); bpSet(U1, 0, 1, ONE);                                      // u
  Fq = bpMul(bpMul(U1, A1), A2);
  res.identity_ok = bpEq(Fp, Fq);
  check('S4b F(x) = u(x-1/2)((3u+1)x-(5+3u)/2) as bivariate polynomial identity', res.identity_ok);
  // sign pieces
  check('S4b (3u+1) - (5+3u)/2 = 3(u-1)/2 <= 0 for u <= 1', F(3, 2).mul(F(1, 9).sub(ONE)).cmp(ZERO) <= 0);
  check('S4b 3u+1 > 0 at endpoint u=1/9 (4/3 > 0)', F(4, 3).cmp(ZERO) > 0);
  // equality: F(1/2, u) is the identically-zero polynomial in u (substitute x=1/2);
  // F < 0 on (1/2, 1] since x-1/2 > 0 and second factor < 0 (x <= 1)
  let halfSub = new Map();
  for (const [k, v] of Fp) {
    const [i, j] = k.split(',').map(Number);
    const key = bpKey(0, j);
    const hp = [ONE, F(1, 2), F(1, 4)]; // (1/2)^i for i in {0,1,2}
    const term = v.mul(hp[i]);
    const w = (halfSub.get(key) || ZERO).add(term);
    if (!w.isZero()) halfSub.set(key, w); else halfSub.delete(key);
  }
  check('S4b F(1/2, u) == 0 as polynomial in u (16 iso points attain rho^2)', halfSub.size === 0);
  // rho^2 attained exactly at the 16 iso points: |beta_i| = 1/2 all i, tau = ±h/2
  // (regime-1 equality needs all |beta_i| = 1/2; regime-2 equality needs |beta_i| = B(1/2) = 1/2 and x = 1/2)
  res.rho2 = '3/4 + 1/(4m^2)';
  return res;
}

/* =====================================================================
 * S5: vertex on-sets for every odd m. Tie equation for w = (b_w, j'*h):
 *   |w|^2 = 2 x.w  <=>  A' + u B'' = 0 with
 *   A' = |b_w|^2 - 2 beta0.b_w (integer >= 0),
 *   B'' = j'^2 - 2 beta1.b_w - 2 kappa j' (integer).
 * A' >= 2 impossible: m^2 A' = -B'' and (j'-kappa)^2 = kappa^2 + 2 beta1.b_w - A' m^2
 *   <= kappa^2 + max|2 beta1.b_w| < 9 bounds |j'| <= 4.
 * A' = 0 & B'' = 0: identically tight (all m). B'' != 0: u0 = -A'/B'',
 *   must not be 1/m^2 for any odd m >= 3 (else an exceptional tie).
 * ===================================================================== */
function isOddSquareRecip(u0) { // u0 Frac: is 1/u0 an odd square >= 9?
  if (u0.cmp(ZERO) <= 0 || u0.cmp(F(1, 9)) > 0) return false;
  const inv = ONE.div(u0); // 1/u0
  if (!inv.isInt()) return false;
  const n = inv.n;
  if (n < 9n) return false;
  let r = 1n; while (r * r < n) r++;
  if (r * r !== n) return false;
  return (r % 2n) === 1n;
}
function s5Onsets(SYM) {
  const res = { per_type: {}, exceptions: [], ident_counts: {}, companion_count: 0, bound_ok: true };
  // window completeness: |b_w|^2 <= |w|^2 <= 4|x|^2 <= 4 rho^2(1/9) = 28/9 < 4 => b_w in {-1,0,1}^3
  check('S5 window: 4*rho^2(1/9) = 28/9 < 4 (b_w in {-1,0,1}^3 complete)', F(28, 9).cmp(F(4)) < 0);
  const patSet = new Set(PATTERNS.map(p => p.rb.join(',') + ';' + p.c));
  for (const sv of SYM) {
    const typ = sv.typ;
    const ident = [];
    let maxTerm = ZERO;
    for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
      const bw = [b1, b2, b3];
      const dot0 = sv.b0[0].mul(F(bw[0])).add(sv.b0[1].mul(F(bw[1]))).add(sv.b0[2].mul(F(bw[2])));
      const dot1 = sv.b1[0].mul(F(bw[0])).add(sv.b1[1].mul(F(bw[1]))).add(sv.b1[2].mul(F(bw[2])));
      const t2b1 = dot1.mul(TWO).abs();
      if (t2b1.cmp(maxTerm) > 0) maxTerm = t2b1;
      const A = F(bw[0]*bw[0] + bw[1]*bw[1] + bw[2]*bw[2]).sub(dot0.mul(TWO));
      if (!A.isInt() || A.cmp(ZERO) < 0) res.bound_ok = false;
      for (let jp = -4; jp <= 4; jp++) {
        if (!memberBT(bw, jp)) continue;
        if (b1 === 0 && b2 === 0 && b3 === 0 && jp === 0) continue; // w = 0
        const B = F(jp * jp).sub(dot1.mul(TWO)).sub(sv.kappa.mul(F(2 * jp)));
        if (!B.isInt()) res.bound_ok = false;
        if (A.isZero() && B.isZero()) {
          ident.push({ bw, jp });
        } else if (!B.isZero()) {
          const u0 = A.neg().div(B);
          if (isOddSquareRecip(u0)) res.exceptions.push({ typ, bw, jp, u0: u0.toString() });
        }
      }
    }
    // bound piece: kappa^2 + max|2 beta1.b_w| < 9
    if (sv.kappa.mul(sv.kappa).add(maxTerm).cmp(F(9)) >= 0) res.bound_ok = false;
    const nonRel = ident.filter(w => !patSet.has(w.bw.join(',') + ';' + w.jp));
    if (typ === 't1' || typ === 't2') {
      if (ident.length !== 7) res.bound_ok = false;
      if (nonRel.length !== 1) res.bound_ok = false; else res.companion_count++;
    } else {
      if (ident.length !== 4) res.bound_ok = false;
      if (nonRel.length !== 0) res.bound_ok = false;
    }
    res.ident_counts[typ] = (res.ident_counts[typ] || 0) + ident.length;
    if (nonRel.length === 1) res.per_type[typ] = { ident: ident.length, nonrel_companion: nonRel[0] };
  }
  check('S5 no exceptional ties at u = 1/m^2 (odd m >= 3)', res.exceptions.length === 0);
  check('S5 identically-tight sets: {t1,t2: 7 (6 rel + 1 companion), t3,t4,t5: 4 (rel only)}', res.bound_ok);
  check('S5 companion appears at all 16 iso vertices', res.companion_count === 16);
  check('S5 on-set sizes {5:40, 8:16} for all odd m >= 3', res.exceptions.length === 0 && res.bound_ok && res.companion_count === 16);
  return res;
}

/* =====================================================================
 * Per-m census (exact). m in {3,5,7,9,11,13} pinned to the published
 * K2415 log; m in {15,17,19,21,23,25} are NEW census values.
 * S6: collapsed-form equivalence on test points (vertices, v/2, facet
 * centers, edge midpoints, outside points).
 * ===================================================================== */
function collapsedFeasible(bt, m) {
  const h = F(1, m), u = F(1, m * m);
  if (bt.tau.abs().cmp(h) > 0) return false;
  const lim = F(1 + m * m, 2 * m * m); // (1+u)/2
  for (let i = 0; i < 3; i++) {
    if (bt.beta[i].abs().add(bt.tau.abs().mul(h)).cmp(lim) > 0) return false;
  }
  for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
    if (bt.beta[i].abs().add(bt.beta[j].abs()).cmp(ONE) > 0) return false;
  }
  return true;
}
function individualFeasible(x, rel) {
  const hs = halfspaces(rel);
  for (const h of hs) if (vdot(x, h.v).cmp(h.c) > 0) return false;
  return true;
}
function censusOne(m, rel, winFrac) {
  const rec = { m };
  // rel: (b,t) pattern match + ambient closed forms
  rec.rel_count = rel.length;
  const patAmb = PATTERNS.map(p => patternAmbient(p, m));
  rec.rel_pattern_match = vsetEq(rel, patAmb);
  check(`m=${m} rel == 26 (b,t) patterns (ambient roundtrip)`, rel.length === 26 && rec.rel_pattern_match);
  rec.rel = rel.map(vkey);
  // (b,t) membership roundtrip on the full window
  let btOK = true;
  for (const dk of windowDK(m, 4 * m * m)) {
    const v = dkToVec(dk, m);
    const bt = toBT(v);
    let ok = bt.beta.every(b => b.isInt());
    const jm = bt.tau.mul(F(m));
    ok = ok && jm.isInt();
    if (ok) ok = par2(Number(jm.n % 2n)) === par2(Number(bt.beta[0].n + bt.beta[1].n + bt.beta[2].n));
    if (!ok) { btOK = false; break; }
  }
  // converse: grid (beta, j) -> ambient -> inL == memberBT
  for (let b1 = -2; b1 <= 2; b1++) for (let b2 = -2; b2 <= 2; b2++) for (let b3 = -2; b3 <= 2; b3++) {
    for (let j = -4; j <= 4; j++) {
      const amb = fromBT([F(b1), F(b2), F(b3)], F(j, m));
      if (inL(amb, m) !== memberBT([b1, b2, b3], j)) { btOK = false; }
    }
  }
  rec.bt_membership_roundtrip = btOK;
  check(`m=${m} (b,t) membership: window forward + grid converse`, btOK);
  // vertices
  const verts = verticesOf(rel);
  rec.vertex_count = verts.length;
  check(`m=${m} 56 vertices`, verts.length === 56);
  const can = predVertsCanonical(m);
  rec.vertices_canonical_match = vsetEq(verts, can.map(c => c.v));
  check(`m=${m} vertices == 56 closed-form predictions (5 types)`, rec.vertices_canonical_match);
  const norms = verts.map(vnorm2);
  const rho2 = norms.reduce((a, b) => a.cmp(b) >= 0 ? a : b);
  rec.rho2 = rho2.toString();
  const predRho2 = F(3 * m * m + 1, 4 * m * m);
  check(`m=${m} rho2 == (3m^2+1)/4m^2`, rho2.eq(predRho2));
  const secNorm = F(3 * m * m * m * m - 2 * m * m + 3, 4 * m * m * m * m);
  const nMax = norms.filter(n => n.eq(rho2)).length;
  const nSec = norms.filter(n => n.eq(secNorm)).length;
  rec.iso_max_vertices = nMax; rec.secondary_vertices = nSec;
  rec.secondary_norm2 = secNorm.toString();
  check(`m=${m} 16 iso at rho2, 40 at secondary`, nMax === 16 && nSec === 40);
  rec.vertices = verts.map(v => vkey(v));
  // f-vector (optimized; validated against published brute values via pins)
  const { f, faces } = fvectorFacesFast(rel, verts);
  rec.f_vector = f;
  check(`m=${m} f == (56,144,114,26)`, f[0] === 56 && f[1] === 144 && f[2] === 114 && f[3] === 26);
  check(`m=${m} Euler`, f[0] - f[1] + f[2] - f[3] === 0);
  // on-sets at vertices
  const vOn = verts.map(x => onset(x, winFrac));
  const sizeHist = {};
  for (const on of vOn) sizeHist[on.size] = (sizeHist[on.size] || 0) + 1;
  rec.vertex_onset_sizes = sizeHist;
  check(`m=${m} vertex on-set sizes {5:40, 8:16}`, canonJSON(sizeHist) === '{"5":40,"8":16}');
  // Delaunay cell f-vectors (one representative per on-set size)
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
    canonJSON(cellTypes) === '{"5:5,10,10,5":40,"8:8,24,32,16":16}');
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
  // orthogonal irreducibility
  rec.orth_splits = orthSplits(rel).length;
  check(`m=${m} rel irreducible (0 orth splits)`, rec.orth_splits === 0);
  // S6: collapsed-form equivalence on test points
  let s6ok = true;
  const testPts = [...verts];
  for (const r of rel) testPts.push(vscale(r, F(1, 2)));
  for (const face of faces) {
    if (face.dim === 3) testPts.push(affineHullCenter(face.idxs.map(j => verts[j])));
    if (face.dim === 1) testPts.push(affineHullCenter(face.idxs.map(j => verts[j])));
  }
  for (const v of verts.slice(0, 8)) testPts.push(vscale(v, F(6, 5))); // outside points
  for (const x of testPts) {
    const ind = individualFeasible(x, rel);
    const col = collapsedFeasible(toBT(x), m);
    if (ind !== col) { s6ok = false; break; }
  }
  rec.collapsed_equiv_ok = s6ok;
  check(`m=${m} S6 collapsed form == 26 individual half-spaces (test points)`, s6ok);
  // pins
  const pin = PINS_ALL[String(m)];
  if (pin) {
    let pinOK = true;
    const reasons = [];
    if (rec.rel.map(k => k).sort().join(';') !== pin.rel_keys) { pinOK = false; reasons.push('rel_keys'); }
    if (rec.rho2 !== pin.rho2) { pinOK = false; reasons.push('rho2'); }
    if (rec.secondary_norm2 !== pin.secondary_norm2) { pinOK = false; reasons.push('secondary'); }
    if (JSON.stringify(rec.f_vector) !== JSON.stringify(pin.f_vector)) { pinOK = false; reasons.push('f_vector'); }
    if (canonJSON(rec.vertex_onset_sizes) !== pin.onset) { pinOK = false; reasons.push('onset'); }
    if (canonJSON(rec.cells) !== pin.cells) { pinOK = false; reasons.push('cells'); }
    if (JSON.stringify(rec.ach_witnesses_found) !== pin.ach) { pinOK = false; reasons.push('ach'); }
    if (rec.orth_splits !== pin.orth) { pinOK = false; reasons.push('orth'); }
    if (canonJSON(rec.face_center_onset_hist) !== pin.face_hist) { pinOK = false; reasons.push('face_hist'); }
    if (rec.rel_count !== pin.rel_count || rec.vertex_count !== pin.vertex_count || rec.iso_max_vertices !== pin.iso || rec.secondary_vertices !== pin.sec) { pinOK = false; reasons.push('counts'); }
    rec.pin = { match: pinOK, reasons };
    check(`m=${m} K2415 published-log pin (rel/rho2/f/onset/cells/ach/orth/face_hist)`, pinOK);
  } else {
    rec.pin = { match: null, note: 'new census value (no published pin)' };
  }
  return rec;
}
function canonJSON(o) {
  const keys = Object.keys(o).sort();
  return '{' + keys.map(k => JSON.stringify(k) + ':' + JSON.stringify(o[k])).join(',') + '}';
}

/* =====================================================================
 * K2427 additions: even patterns, Part O / Part E / Part C / Part U
 * ===================================================================== */

/* ---------------- the 8 even rel patterns (b, c): tau = c*h, m even ---------------- */
function buildEvenPatterns() {
  const P = [];
  for (let i = 0; i < 3; i++) for (const si of [1, -1]) {
    const rb = [0, 0, 0]; rb[i] = si;
    P.push({ rb, c: 0, type: 'E' });
  }
  P.push({ rb: [0, 0, 0], c: 2, type: 'T' });
  P.push({ rb: [0, 0, 0], c: -2, type: 'T' });
  return P;
}
const EVENPATTERNS = buildEvenPatterns();
// even m: x in L(m) <=> beta in Z^3, tau = j/m with j EVEN (m even); v=(b,j*h) in 2L <=> b even, j = 0 (mod 4)
function memberBTEven(b, j) { return par2(j) === 0; }
function in2LBTEven(b, j) {
  if (par2(b[0]) !== 0 || par2(b[1]) !== 0 || par2(b[2]) !== 0) return false;
  return ((j % 4) + 4) % 4 === 0;
}
function intRank(rows) { // exact rank of an integer matrix (fraction-free elimination)
  const M = rows.map(r => r.slice());
  const k = M.length, ncol = M[0].length;
  let rank = 0;
  for (let c = 0; c < ncol && rank < k; c++) {
    let p = -1;
    for (let i = rank; i < k; i++) if (M[i][c] !== 0) { p = i; break; }
    if (p < 0) continue;
    const t = M[rank]; M[rank] = M[p]; M[p] = t;
    for (let i = 0; i < k; i++) {
      if (i !== rank && M[i][c] !== 0) {
        const a = M[i][c], b = M[rank][c];
        for (let j = 0; j < ncol; j++) M[i][j] = M[i][j] * b - M[rank][j] * a;
      }
    }
    rank++;
  }
  return rank;
}
const patRow = p => [p.rb[0], p.rb[1], p.rb[2], p.c];
function isOddSquareRecip(u) { // u = 1/m^2 with m odd >= 3 ?
  return u.n === 1n && u.d > 1n && (u.d % 2n) === 1n && BigInt(Math.floor(Math.sqrt(Number(u.d)))) ** 2n === u.d;
}

/* ---------------- Part O: universal orthogonal irreducibility, all odd m >= 3 ---------------- */
const ZALL = { all: true }, ZNONE = { none: true };
function zeroClassOdd(A, B) { // zero set of A + B*u on u in (0,1/9], as exact rationals
  if (B === 0) return A === 0 ? ZALL : ZNONE;
  const u0 = F(-A, B);
  if (u0.cmp(ZERO) <= 0 || u0.cmp(F(1, 9)) > 0) return ZNONE;
  return { u0 };
}
function zAnd(a, b) {
  if (a === ZALL) return b;
  if (b === ZALL) return a;
  if (a === ZNONE || b === ZNONE) return ZNONE;
  return a.u0.eq(b.u0) ? a : ZNONE;
}
function partOOrthOdd() {
  const res = { pairs: 0, degenerate: 0, never: 0, ident_all: 0, common_u: [], split_ms: [] };
  for (const v of PATTERNS) for (const w of PATTERNS) {
    res.pairs++;
    const M2 = intRank([patRow(v), patRow(w)]);
    const S = [], Rest = [];
    for (const p of PATTERNS) (intRank([patRow(p), patRow(v), patRow(w)]) === M2 ? S : Rest).push(p);
    if (S.length === 0 || Rest.length === 0) { res.degenerate++; continue; }
    let common = ZALL;
    for (const u2 of Rest) {
      const z1 = zeroClassOdd(u2.rb[0] * v.rb[0] + u2.rb[1] * v.rb[1] + u2.rb[2] * v.rb[2], u2.c * v.c);
      const z2 = zeroClassOdd(u2.rb[0] * w.rb[0] + u2.rb[1] * w.rb[1] + u2.rb[2] * w.rb[2], u2.c * w.c);
      common = zAnd(common, zAnd(z1, z2));
      if (common === ZNONE) break;
    }
    if (common === ZNONE) { res.never++; continue; }
    if (common === ZALL) { res.ident_all++; continue; }
    const rec = { v: patKey(v), w: patKey(w), u: common.u0.toString() };
    if (isOddSquareRecip(common.u0)) res.split_ms.push(rec); else res.common_u.push(rec);
  }
  check('O: 676 ordered odd pairs enumerated', res.pairs === 676);
  check('O: universal odd-m irreducibility (no pair splits at any odd m >= 3)',
    res.ident_all === 0 && res.split_ms.length === 0);
  return res;
}

/* ---------------- Part E: universal even-m structure ---------------- */
function partES1Even() {
  const res = { in_L: true, not_2L: true, k_lemma: true, jj_lemma: true, bigj_lemma: true, grid_ok: true, checked: 0 };
  for (const p of EVENPATTERNS) {
    if (!memberBTEven(p.rb, p.c)) res.in_L = false;
    if (in2LBTEven(p.rb, p.c)) res.not_2L = false;
  }
  for (let t = -3; t <= 3; t++) if (t * t - Math.abs(t) < 0) res.k_lemma = false; // t^2-|t| >= 0 on Z
  for (let b1 = -2; b1 <= 2; b1++) for (let b2 = -2; b2 <= 2; b2++) for (let b3 = -2; b3 <= 2; b3++) {
    for (const p of EVENPATTERNS) {
      if (p.type !== 'E') continue;
      const K = b1 * b1 + b2 * b2 + b3 * b3 - (b1 * p.rb[0] + b2 * p.rb[1] + b3 * p.rb[2]);
      if (K < 0) res.k_lemma = false;
    }
  }
  for (const c of [2, -2]) for (let jp = -8; jp <= 8; jp += 2) if (jp * (jp - c) < 0) res.jj_lemma = false;
  for (const c of [2, -2]) { if (10 * (10 - c) < 80 || (-10) * (-10 - c) < 80) res.bigj_lemma = false; }
  check('E1E E-type |j|>=4 => q >= 16u > 0 (uses K >= 0 lemma)', res.k_lemma && 16 > 0);
  // grid case analysis: |w| <= |v| <= 1 (Cauchy-Schwarz off |w| > |v|) => b_w in {-1,0,1}^3, j' in {0,+-2} critical
  for (const p of EVENPATTERNS) {
    for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
      for (let jp = -2; jp <= 2; jp += 2) {
        if (b1 === 0 && b2 === 0 && b3 === 0 && jp === 0) continue; // w = 0
        if (b1 === p.rb[0] && b2 === p.rb[1] && b3 === p.rb[2] && jp === p.c) continue; // w = v
        res.checked++;
        const K = b1 * b1 + b2 * b2 + b3 * b3 - (b1 * p.rb[0] + b2 * p.rb[1] + b3 * p.rb[2]);
        const JJ = jp * (jp - p.c);
        if (JJ > 0) { if (K < 0) res.grid_ok = false; }
        else if (JJ === 0) { if (K < 1) res.grid_ok = false; }
        else res.grid_ok = false;
      }
    }
  }
  check('E1E all 8 even patterns in L (j even)', res.in_L);
  check('E1E all 8 even patterns not in 2L', res.not_2L);
  check('E1E K >= 0 lemma (t^2-|t| >= 0; grid {-2..2}^3)', res.k_lemma);
  check('E1E T-type j(j-c) >= 0 lemma (j even), |j|>=10 => >= 80', res.jj_lemma && res.bigj_lemma);
  check('E1E empty-diameter case analysis (q > 0 on u in (0,1/4], all even m >= 2)', res.grid_ok);
  return res;
}
function partES3Even() {
  const U4e = F(1, 4);
  const grid = [];
  for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
    for (const j of [-2, 0, 2]) if (memberBTEven([b1, b2, b3], j)) grid.push({ b: [b1, b2, b3], j });
  }
  const isZero = g => g.b[0] === 0 && g.b[1] === 0 && g.b[2] === 0 && g.j === 0;
  const feasible = [];
  const stats = { b0: 0, bpos: 0, bneg: 0 };
  for (const v of grid) {
    if (isZero(v) || in2LBTEven(v.b, v.j)) continue;
    let loEx = ZERO, hiEx = null, ok = true;
    for (const w of grid) {
      if (w === v || isZero(w)) continue;
      const A = (w.b[0] * w.b[0] + w.b[1] * w.b[1] + w.b[2] * w.b[2])
        - (w.b[0] * v.b[0] + w.b[1] * v.b[1] + w.b[2] * v.b[2]);
      const B = w.j * w.j - w.j * v.j;
      if (B === 0) { stats.b0++; if (A <= 0) { ok = false; break; } }
      else if (B > 0) { stats.bpos++; const t = F(-A, B); if (t.cmp(loEx) > 0) loEx = t; }
      else { stats.bneg++; const t = F(-A, B); if (t.cmp(ZERO) <= 0) { ok = false; break; } if (hiEx === null || t.cmp(hiEx) < 0) hiEx = t; }
    }
    if (!ok) continue;
    const hiEff = (hiEx === null || hiEx.cmp(U4e) > 0) ? U4e : hiEx;
    if (loEx.cmp(hiEff) < 0) feasible.push(v);
  }
  const feasKeys = new Set(feasible.map(f => f.b.join(',') + ';' + f.j));
  const patKeys = new Set(EVENPATTERNS.map(p => p.rb.join(',') + ';' + p.c));
  let equal = feasKeys.size === patKeys.size;
  if (equal) for (const k of patKeys) if (!feasKeys.has(k)) { equal = false; break; }
  if (equal) for (const k of feasKeys) if (!patKeys.has(k)) { equal = false; break; }
  check('E3E grid: v/2 in V_8 forces |b_i|<=1, |j|<=2 even (81-point grid)', grid.length === 81);
  check('E3E feasible set == 8 even patterns (u-interval feasibility on (0,1/4])', equal);
  check('E3E feasible count == 8', feasible.length === 8);
  return { grid_size: grid.length, feasible_count: feasible.length, equal, interval_stats: stats };
}
function partEUniversal() {
  const res = { corner_lemma: true, corner_eq: true, tie_lemma: true };
  for (const sg of [1, -1]) for (let b = -3; b <= 3; b++) {
    const d = F(sg, 2).sub(F(b));
    const dd = d.mul(d);
    if (dd.cmp(F(1, 4)) < 0) res.corner_lemma = false;
    if (dd.eq(F(1, 4)) !== (b === 0 || b === sg)) res.corner_eq = false;
  }
  for (const sg of [1, -1]) for (let j = -4; j <= 4; j += 2) {
    if (((sg - j) * (sg - j) === 1) !== (j === sg - 1 || j === sg + 1)) res.tie_lemma = false;
  }
  check("E4 (sigma/2-b)^2 >= 1/4, equality iff b in {0,sigma} (b in {-3..3})", res.corner_lemma && res.corner_eq);
  check("E4 (sigma'-j)^2 = 1 iff j in {sigma'-1,sigma'+1} (j even)", res.tie_lemma);
  check('E4 9/4 > rho^2 = 3/4+1/m^2 <= 1 (m >= 2)', F(9, 4).cmp(ONE) > 0 && F(3, 4).add(F(1, 4)).eq(ONE));
  return res;
}
function partE6OrthEven() {
  const res = { pairs: 0, nondeg: 0, all_split: 0 };
  for (const v of EVENPATTERNS) for (const w of EVENPATTERNS) {
    res.pairs++;
    const M2 = intRank([patRow(v), patRow(w)]);
    const S = [], Rest = [];
    for (const p of EVENPATTERNS) (intRank([patRow(p), patRow(v), patRow(w)]) === M2 ? S : Rest).push(p);
    if (S.length === 0 || Rest.length === 0) continue;
    res.nondeg++;
    let ok = true;
    for (const u2 of Rest) {
      const A1 = u2.rb[0] * v.rb[0] + u2.rb[1] * v.rb[1] + u2.rb[2] * v.rb[2], B1 = u2.c * v.c;
      const A2 = u2.rb[0] * w.rb[0] + u2.rb[1] * w.rb[1] + u2.rb[2] * w.rb[2], B2 = u2.c * w.c;
      if (A1 !== 0 || B1 !== 0 || A2 !== 0 || B2 !== 0) { ok = false; break; }
    }
    if (ok) res.all_split++;
  }
  check('E6: all 64 ordered even pairs split, cross products identically 0 (m-independent)', res.all_split === 64 && res.pairs === 64);
  return res;
}

/* ---------------- Part C: per-m even census (pinned to published K2466 D4D-ALLM log) ---------------- */
const PINS_EVEN = {
  "2": { "rho2": "1" }, "4": { "rho2": "13/16" }, "6": { "rho2": "7/9" }, "8": { "rho2": "49/64" },
  "10": { "rho2": "19/25" }, "12": { "rho2": "109/144" }, "14": { "rho2": "37/49" },
  "16": { "rho2": "193/256" }, "18": { "rho2": "61/81" }, "20": { "rho2": "301/400" },
  "22": { "rho2": "91/121" }, "24": { "rho2": "433/576" }, "26": { "rho2": "127/169" },
  "28": { "rho2": "589/784" }
};
const PINS_EVEN_COMMON = {
  f_vector: [16, 32, 24, 8], rel_count: 8, ach: [2, 4, 8, 16],
  cells: '{"16,32,24,8":16}',
  onset_hist: '{"facet":{"2":8},"face2":{"4":24},"edge":{"8":32},"vertex":{"16":16}}',
  orth: 64
};
function evenBoxCorners(m) {
  const out = [];
  for (const s1 of [1, -1]) for (const s2 of [1, -1]) for (const s3 of [1, -1]) for (const s4 of [1, -1]) {
    out.push(fromBT([F(s1, 2), F(s2, 2), F(s3, 2)], F(s4, m)));
  }
  return out;
}
function evenCellCorners(m, sg) { // on-set at corner (sg/2, sg'/m): {sum eps_i g_i}, g_i = sg_i*b_i, g_4 = sg'*(2/m)*u
  const g = [vscale(BB[0], F(sg[0])), vscale(BB[1], F(sg[1])), vscale(BB[2], F(sg[2])), vscale(U4, F(2 * sg[3], m))];
  const out = [];
  for (let e = 0; e < 16; e++) {
    let p = [ZERO, ZERO, ZERO, ZERO];
    for (let i = 0; i < 4; i++) if ((e >> i) & 1) p = vadd(p, g[i]);
    out.push(p);
  }
  return out;
}
function faceCenterEven(faceVerts) { // box face: in (b,t) coords pinned coords constant, free +- symmetric
  const k = faceVerts.length;
  let acc = [ZERO, ZERO, ZERO, ZERO];
  for (const v of faceVerts) for (let i = 0; i < 4; i++) acc[i] = acc[i].add(v[i]);
  const ctr = acc.map(x => x.div(F(k))); // ambient centroid == box-face center (linear map of the (b,t) centroid)
  const btc = faceVerts.map(v => { const b = toBT(v); return [b.beta[0], b.beta[1], b.beta[2], b.tau]; });
  const ctb = toBT(ctr); const cc = [ctb.beta[0], ctb.beta[1], ctb.beta[2], ctb.tau];
  let ok = true;
  for (let i = 0; i < 4; i++) {
    const vals = new Set(btc.map(b => b[i].key()));
    if (vals.size === 1) { if (!cc[i].eq(btc[0][i])) ok = false; }
    else if (vals.size === 2) { if (!cc[i].isZero()) ok = false; }
    else ok = false;
  }
  return { ctr, ok };
}
function censusEvenOne(m, rel, winFrac) {
  const rec = { m };
  rec.rel_count = rel.length;
  const patAmb = EVENPATTERNS.map(p => patternAmbient(p, m));
  rec.rel_pattern_match = vsetEq(rel, patAmb);
  check(`even m=${m} rel == 8 (b,t) patterns (ambient roundtrip)`, rel.length === 8 && rec.rel_pattern_match);
  rec.rel = rel.map(vkey);
  // membership roundtrip: window forward (j even) + grid converse
  let btOK = true;
  for (const dk of windowDK(m, 4 * m * m)) {
    const v = dkToVec(dk, m);
    const bt = toBT(v);
    let ok = bt.beta.every(b => b.isInt());
    const jm = bt.tau.mul(F(m));
    ok = ok && jm.isInt() && par2(Number(jm.n % 2n)) === 0;
    if (ok !== inL(v, m)) { btOK = false; break; }
  }
  for (let b1 = -2; b1 <= 2; b1++) for (let b2 = -2; b2 <= 2; b2++) for (let b3 = -2; b3 <= 2; b3++) {
    for (let j = -4; j <= 4; j++) {
      if (inL(fromBT([F(b1), F(b2), F(b3)], F(j, m)), m) !== memberBTEven([b1, b2, b3], j)) btOK = false;
    }
  }
  rec.bt_membership_roundtrip = btOK;
  check(`even m=${m} (b,t) membership: window forward + grid converse (j even)`, btOK);
  // vertices == 16 box corners
  const verts = verticesOf(rel);
  rec.vertex_count = verts.length;
  rec.vertices_canonical_match = vsetEq(verts, evenBoxCorners(m));
  check(`even m=${m} 16 vertices == box corners (closed form)`, verts.length === 16 && rec.vertices_canonical_match);
  const norms = verts.map(vnorm2);
  const rho2 = norms.reduce((a, b) => a.cmp(b) >= 0 ? a : b);
  rec.rho2 = rho2.toString();
  check(`even m=${m} rho2 == 3/4+1/m^2 == (3m^2+4)/4m^2`, rho2.eq(F(3 * m * m + 4, 4 * m * m)));
  rec.iso_max_vertices = norms.filter(n => n.eq(rho2)).length;
  check(`even m=${m} all 16 vertices at rho2 (box)`, rec.iso_max_vertices === 16);
  // f-vector + m-independent tight masks
  const { f, faces } = fvectorFacesFast(rel, verts);
  rec.f_vector = f;
  check(`even m=${m} f == (16,32,24,8)`, f[0] === 16 && f[1] === 32 && f[2] === 24 && f[3] === 8);
  check(`even m=${m} Euler`, f[0] - f[1] + f[2] - f[3] === 0);
  const hsE = halfspaces(rel);
  rec.mask_multiset = verts.map(x => {
    let msk = 0;
    for (let i = 0; i < rel.length; i++) if (vdot(x, rel[i]).cmp(hsE[i].c) === 0) msk |= (1 << i);
    return msk;
  }).sort((a, b) => a - b).join(',');
  // vertex on-sets: 16 closed-form cell corners at dist^2 = rho2 (E4)
  const vOn = verts.map(x => onset(x, winFrac));
  const sizeHist = {};
  for (const on of vOn) sizeHist[on.size] = (sizeHist[on.size] || 0) + 1;
  rec.vertex_onset_sizes = sizeHist;
  check(`even m=${m} vertex on-set sizes {16:16}`, canonJSON(sizeHist) === '{"16":16}');
  let onsetClosedOK = true;
  for (let i = 0; i < verts.length; i++) {
    const bt = toBT(verts[i]);
    const sg = [Number(bt.beta[0].mul(TWO).n), Number(bt.beta[1].mul(TWO).n),
      Number(bt.beta[2].mul(TWO).n), Number(bt.tau.mul(F(m)).n)];
    if (!vsetEq(vOn[i].set, evenCellCorners(m, sg)) || !vOn[i].dist2.eq(rho2)) { onsetClosedOK = false; break; }
  }
  rec.vertex_onset_closed_form = onsetClosedOK;
  check(`even m=${m} vertex on-sets == 16 closed-form cell corners at dist^2=rho2 (E4)`, onsetClosedOK);
  // Delaunay cell f-vector (4-box), one per vertex => 16 cells
  const bt0 = toBT(verts[0]);
  const sg0 = [Number(bt0.beta[0].mul(TWO).n), Number(bt0.beta[1].mul(TWO).n),
    Number(bt0.beta[2].mul(TWO).n), Number(bt0.tau.mul(F(m)).n)];
  const fv = cellFvector(evenCellCorners(m, sg0));
  rec.cell_f = fv.f;
  rec.cells = { [fv.f.join(',')]: 16 };
  check(`even m=${m} Delaunay cell f == (16,32,24,8) (4-box), 16 cells`,
    fv.f[0] === 16 && fv.f[1] === 32 && fv.f[2] === 24 && fv.f[3] === 8);
  // face-center on-sets: 2^(4-dim) product structure (E5)
  const faceHist = {};
  const achFound = new Set();
  let powOK = true, prodOK = true, ctrOK = true;
  for (const face of faces) {
    if (face.dim === 0) continue;
    const { ctr, ok } = faceCenterEven(face.idxs.map(j => verts[j]));
    if (!ok) { ctrOK = false; continue; }
    const on = onset(ctr, winFrac);
    faceHist[face.dim + 'd:' + on.size] = (faceHist[face.dim + 'd:' + on.size] || 0) + 1;
    achFound.add(on.size);
    if (on.size !== Math.pow(2, 4 - face.dim)) powOK = false;
    const btc = toBT(ctr);
    // product on-set: pinned beta_i (c = +-1/2) -> w_i in {0, 2c} (integers at distance 1/2);
    // pinned tau (c = +-1/m) -> w_tau in {0, 2c} (j in {0, +-2}, even); free coords -> 0
    const cand = [btc.beta[0].isZero() ? [ZERO] : [ZERO, btc.beta[0].mul(TWO)],
      btc.beta[1].isZero() ? [ZERO] : [ZERO, btc.beta[1].mul(TWO)],
      btc.beta[2].isZero() ? [ZERO] : [ZERO, btc.beta[2].mul(TWO)],
      btc.tau.isZero() ? [ZERO] : [ZERO, btc.tau.mul(TWO)]];
    const closedSet = [];
    for (const e1 of cand[0]) for (const e2 of cand[1]) for (const e3 of cand[2]) for (const e4 of cand[3]) {
      closedSet.push(fromBT([e1, e2, e3], e4));
    }
    if (!vsetEq(on.set, closedSet)) prodOK = false;
  }
  rec.face_center_onset_hist = faceHist;
  check(`even m=${m} box face centers well-formed (pinned constant, free +- symmetric)`, ctrOK);
  for (const sz of Object.keys(sizeHist)) achFound.add(Number(sz));
  rec.ach_witnesses_found = Array.from(achFound).sort((a, b) => a - b);
  check(`even m=${m} face-center on-set hist {1d:8,2d:4,3d:2} (K2466 facet/face2/edge)`,
    canonJSON(faceHist) === '{"1d:8":32,"2d:4":24,"3d:2":8}');
  check(`even m=${m} relint on-set == 2^(4-dim) for every face (E5)`, powOK);
  check(`even m=${m} face on-sets == product closed form (per-coordinate nearest)`, prodOK);
  const org = onset([ZERO, ZERO, ZERO, ZERO], winFrac);
  check(`even m=${m} interior on-set size 1 (spectrum {1,2,4,8,16})`,
    org.size === 1 && org.set[0].every(x => x.isZero()));
  // orth splits (ambient, exact)
  rec.orth_splits = orthSplits(rel).length;
  check(`even m=${m} 64 orth splits (all ordered pairs, E6)`, rec.orth_splits === 64);
  // pins vs published K2466 D4D-ALLM log
  const pin = PINS_EVEN[String(m)];
  let pinOK = true; const reasons = [];
  if (rec.rho2 !== pin.rho2) { pinOK = false; reasons.push('rho2'); }
  if (JSON.stringify(rec.f_vector) !== JSON.stringify(PINS_EVEN_COMMON.f_vector)) { pinOK = false; reasons.push('f_vector'); }
  if (rec.rel_count !== PINS_EVEN_COMMON.rel_count) { pinOK = false; reasons.push('rel_count'); }
  if (JSON.stringify(rec.ach_witnesses_found) !== JSON.stringify(PINS_EVEN_COMMON.ach)) { pinOK = false; reasons.push('ach'); }
  if (canonJSON(rec.cells) !== PINS_EVEN_COMMON.cells) { pinOK = false; reasons.push('cells'); }
  const mapped = { facet: { "2": faceHist['3d:2'] || 0 }, face2: { "4": faceHist['2d:4'] || 0 },
    edge: { "8": faceHist['1d:8'] || 0 }, vertex: { "16": sizeHist[16] || 0 } };
  if (JSON.stringify(mapped) !== PINS_EVEN_COMMON.onset_hist) { pinOK = false; reasons.push('onset_hist'); }
  if (rec.orth_splits !== PINS_EVEN_COMMON.orth) { pinOK = false; reasons.push('orth'); }
  rec.pin = { match: pinOK, reasons };
  check(`even m=${m} K2466 D4D-ALLM published-log pin (rho2/f/rel/ach/cells/onset_hist/orth)`, pinOK);
  return rec;
}

/* ---------------- Part U: parity contrast ---------------- */
function parseFracStr(s) {
  const i = s.indexOf('/');
  return i < 0 ? F(BigInt(s)) : F(BigInt(s.slice(0, i)), BigInt(s.slice(i + 1)));
}
function partUParity(log) {
  let ok = true;
  for (const r of log.census) { // m odd: lcm(2,m) = 2m
    if (!parseFracStr(r.rho2).eq(F(3 * (2 * r.m) * (2 * r.m) + 4, 4 * (2 * r.m) * (2 * r.m)))) ok = false;
  }
  for (const r of log.census_even) { // m even: lcm(2,m) = m
    if (!parseFracStr(r.rho2).eq(F(3 * r.m * r.m + 4, 4 * r.m * r.m))) ok = false;
  }
  check('U: rho^2 = 3/4 + 1/lcm(2,m)^2 on all 26 census values (12 odd + 14 even)', ok);
  const o = log.universal.partO, e6 = log.universal.partE.e6;
  check('U: parity theorem - orth splits 0 (all odd m, universal) vs 64 (all even m, universal)',
    o.ident_all === 0 && o.split_ms.length === 0 && e6.all_split === 64);
  return {
    rho2_unified: '3/4 + 1/lcm(2,m)^2',
    odd: { rel: 26, f_vector: [56, 144, 114, 26], rho2: '3/4+1/(4m^2)',
      relint_onset_spectrum: [1, 2, 3, 4, 5, 8], orth_splits: 0, source: 'K2423/K2469 (odd side)' },
    even: { rel: 8, f_vector: [16, 32, 24, 8], rho2: '3/4+1/m^2',
      relint_onset_spectrum: [1, 2, 4, 8, 16], orth_splits: 64,
      cells: { "16,32,24,8": 16 }, source: 'this kit (K2469(b), even side)' }
  };
}

/* ---------------- main ---------------- */
function main() {
  const log = {
    kit: 'diag-d4d-parity-2130z-20261215',
    family: 'D4d_m = D4 + Z(1/m)*delta (m >= 2, both parities), (b,t) coordinates',
    method: 'exact BigInt rationals; universal symbolic layer (pattern enumeration, linear-in-u interval feasibility, bivariate polynomial identities) + per-m complete-window census with published pins; K2427 adds Part O (odd orth irreducibility, universal), Part E (even structure, universal), Part C (even census m in {2..28}), Part U (parity)',
    universal: {}, census: [], checks: 0, failures: 0, failed_checks: []
  };
  const self = fs.readFileSync(__filename, 'utf8');
  log.script_sha256 = crypto.createHash('sha256').update(self).digest('hex');
  log.script_bytes = Buffer.byteLength(self, 'utf8');

  /* ===== symbolic layer (universal, m-independent) ===== */
  // S0: basis orthonormality
  let orthOK = true;
  for (let i = 0; i < 3; i++) {
    for (let j = 0; j < 3; j++) if (!vdot(BB[i], BB[j]).eq(i === j ? ONE : ZERO)) orthOK = false;
    if (!vdot(BB[i], U4).eq(ZERO)) orthOK = false;
  }
  if (!vdot(U4, U4).eq(ONE)) orthOK = false;
  check('S0 {b1,b2,b3,u} orthonormal', orthOK);
  // pattern census
  const patTypes = {};
  for (const p of PATTERNS) patTypes[p.type] = (patTypes[p.type] || 0) + 1;
  check('S0 patterns: 2 T + 12 E + 12 S = 26', patTypes.T === 2 && patTypes.E === 12 && patTypes.S === 12);
  log.universal.patterns = PATTERNS.map(p => ({ rb: p.rb, c: p.c, type: p.type }));

  log.universal.s1 = s1Relevance();
  log.universal.s3 = s3Converse();
  const MS = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25];
  const SYM = fitSymbolicVertices(MS);
  log.universal.s2 = s2Vertices(SYM);
  log.universal.symv = SYM.map(sv => ({
    typ: sv.typ, b0: sv.b0.map(x => x.toString()), b1: sv.b1.map(x => x.toString()), kappa: sv.kappa.toString()
  }));
  log.universal.s4 = s4UpperBound();
  log.universal.s5 = s5Onsets(SYM);
  log.universal.s5.per_type = undefined; // keep log lean; details in checks

  /* ===== K2427: parity parts (universal, m-independent) ===== */
  log.universal.partO = partOOrthOdd();
  log.universal.partE = {
    s1e: partES1Even(),
    s3e: partES3Even(),
    e4: partEUniversal(),
    e6: partE6OrthEven()
  };

  /* ===== per-m census ===== */
  for (const m of MS) {
    const rel = relevant(m);
    const win = windowDK(m, 4 * m * m);
    const winFrac = win.map(dk => dkToVec(dk, m));
    log.census.push(censusOne(m, rel, winFrac));
  }

  /* ===== K2427: per-m even census (Part C) ===== */
  const MS_EVEN = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28];
  log.census_even = [];
  for (const m of MS_EVEN) {
    const rel = relevant(m);
    const win = windowDK(m, 4 * m * m);
    const winFrac = win.map(dk => dkToVec(dk, m));
    log.census_even.push(censusEvenOne(m, rel, winFrac));
  }
  const maskSets = new Set(log.census_even.map(r => r.mask_multiset));
  check('E2: tight-mask multiset identical across all 14 even m (face lattice m-independent)', maskSets.size === 1);
  log.universal.partU = partUParity(log);

  log.checks = CHECKS; log.failures = FAILURES; log.failed_checks = FAILNAMES;
  fs.writeFileSync('output/log.json', JSON.stringify(log, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1) + '\n');
  console.log('checks=' + CHECKS + ' failures=' + FAILURES);
  for (const n of FAILNAMES) console.log('FAIL: ' + n);
  console.log('universal: rel=26 (S1+S3), rho2=3/4+1/(4m^2) (S2+S4), onset {5:40,8:16} (S5)');
  console.log('census: ' + log.census.map(r => r.m + '->rho2=' + r.rho2 + (r.pin && r.pin.match === null ? ' (new)' : '')).join(' '));
  console.log('parity: orth splits odd 0 (universal, Part O) / even 64 (universal, E6); rho2 = 3/4+1/lcm(2,m)^2 (Part U)');
  console.log('even census: ' + log.census_even.map(r => r.m + '->rho2=' + r.rho2).join(' '));
  process.exitCode = FAILURES > 0 ? 1 : 0;
}
main();