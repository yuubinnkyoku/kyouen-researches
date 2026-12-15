#!/usr/bin/env node
/*
 * D4D-FACE: D4d_m (m odd >= 3) Voronoi cell V_m — universal vertex-completeness,
 * face-lattice, Delaunay-cell and relint-onset kit.  (K item: renumbered in-flight)
 *
 * Family: D4d_m = D4 + Z*(1/m)*delta, m odd >= 3.  Coordinates (beta, j):
 *   beta_k = x.B_k (k=1..3), tau = x.U4, j = tau*m, u = 1/m^2.
 *   Lattice membership (K2423): x in D4d_m <=> beta in Z^3, j in Z, j = b1+b2+b3 (mod 2).
 *   26 relevant patterns: T:(0,0,0;c=+-2) x2, E:(s;0) one zero x12, S:(+-e_i;+-1) x12.
 *   V = V_26 (K2423 S1+S3).  Constraint of pattern p=(b,c) at x=(beta,j):
 *   b.beta + u*j*c <= |b|^2/2 + u*c^2/2.
 *
 * NEW universal theorems proved here (all odd m >= 3):
 *  U1 (== direction, K2423 next-task (b)): the vertex set of V_m is EXACTLY the
 *     56 closed-form points.  C(26,4)=14950 sweep; each det!=0 subset has
 *     solution z(u)=p+u*q affine in u (Cramer on [2b|2c] with rhs |b|^2 + u*c^2);
 *     each remaining constraint is an integer quadratic; leading-coefficient
 *     analysis splits candidates into inf-feasible (must be IDENTICAL to one of
 *     the 56 forms, else concrete falsification at the bound m0) and bounded
 *     (m <= m_max, every odd m checked exactly).  M* := max m_max.
 *  U2 (incidence/face lattice, K2423 next-task (c)): tightness of pattern w at
 *     symbolic vertex v is A*m^2 + B = 0, A = b.beta0 - |b|^2/2 in (1/2)Z,
 *     B = b.b1c + kappa*c - c^2/2.  Lemma BOUND: B <= 2 on the whole grid, so
 *     A<0 gives m^2 = B/|A| <= 2/(1/2) = 4 < 9: NO exceptional m.  The 56x26
 *     incidence matrix is u-independent; the face lattice is u-independent;
 *     f = (56,144,114,26) for ALL odd m (chain-dim DP + per-m affineDim
 *     cross-check on 12 values of m).
 *  U3 (Delaunay cells, K2423 next-task (c)): vertex on-sets u-independent
 *     (same A/B lemma): {0}+4 lattice points (40 vertices, affine rank 5 =>
 *     4-simplex (5,10,10,5)) and {0}+7 (16 vertices, 4 antipodal pairs + rank
 *     4 => 4-cross-polytope (8,24,32,16)).
 *  U4 (relint on-set spectrum, K2423 next-task (a) / K2415 (c)): the barycenter
 *     c_F = avg(vertices of F) lies in relint(F); S(c_F) equals the relint
 *     on-set of F and is u-independent (A^c <= 0 in (1/2k)Z, B^c <= 2; the
 *     exceptional-m search m^2 = B^c/|A^c| is enumerated exactly — none found).
 *     Spectrum over all faces + interior = {1,2,3,4,5,8} for ALL odd m.
 *     Facets: exactly {0,w}.  Reconciles K2466 ach [2,3,4,5,8] with K2415's
 *     projection statistic {1,2,4,5,8}.
 *  U5 (projection statistic, per-m): the published face_center_onset_hist
 *     (K2415/K2423 convention) is reproduced for m in {3..25}, with its
 *     structural explanation: affineHullCenter falls back to the first vertex
 *     when the Gram system is singular (non-simplicial faces), so the
 *     published histogram mixes true projections (edges: {1,4}; triangular
 *     2-faces: 2) with first-vertex on-sets (5/8).  A clean true-projection
 *     histogram (least squares on an independent basis, no fallback) is
 *     reported as a new per-m statistic.
 *
 * Per-m census m in {3,5,...,25}: rel == 26 patterns (rel_keys pins vs K2415
 * published for m<=13), 56 closed forms, rho^2/secondary pins, per-m direct
 * face lattice == universal lattice, vertex on-sets {5:40,8:16}, cells,
 * K2415-convention face hist + ach pins (12 values), sweep per-m vertex
 * set == 56.  Pins: K2415 published census (m=3..13) + K2423 census (m=15..25).
 *
 * Pure JS, no dependencies, deterministic, exact BigInt rationals, no floats.
 * 11x11 empty board: UNKNOWN (unchanged).  verdicts not consumed.
 */
'use strict';
const fs = require('fs');
const crypto = require('crypto');

/* ---------------- exact rationals ---------------- */
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
class Frac {
  constructor(n, d = 1n) {
    if (d === 0n) throw new Error('div0');
    if (d < 0n) { n = -n; d = -d; }
    const g = bgcd(n, d) || 1n;
    this.n = n / g; this.d = d / g;
  }
  add(o) { return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Frac(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return o instanceof Frac ? new Frac(this.n * o.n, this.d * o.d) : new Frac(this.n * BigInt(o), this.d); }
  div(o) { return o instanceof Frac ? new Frac(this.n * o.d, this.d * o.n) : new Frac(this.n, this.d * BigInt(o)); }
  neg() { return new Frac(-this.n, this.d); }
  cmp(o) { const l = this.n * o.d, r = o.n * this.d; return l < r ? -1 : (l > r ? 1 : 0); }
  eq(o) { return this.n === o.n && this.d === o.d; }
  isZero() { return this.n === 0n; }
  isInt() { return this.d === 1n; }
  isPos() { return this.n > 0n; }
  isNeg() { return this.n < 0n; }
  abs() { return new Frac(this.n < 0n ? -this.n : this.n, this.d); }
  toString() { return this.n + '/' + this.d; }
}
const F = (n, d) => new Frac(BigInt(n), d === undefined ? 1n : BigInt(d));
const ZERO = F(0), ONE = F(1), TWO = F(2), HALF = F(1, 2);

/* ---------------- Frac[4] vectors ---------------- */
const vadd = (a, b) => a.map((x, i) => x.add(b[i]));
const vsub = (a, b) => a.map((x, i) => x.sub(b[i]));
const vscale = (a, s) => a.map(x => x.mul(s));
const vdot = (a, b) => a.reduce((s, x, i) => s.add(x.mul(b[i])), ZERO);
const vnorm2 = a => vdot(a, a);
const vkey = a => a.map(x => x.toString()).join(',');
function vcmp(a, b) { for (let i = 0; i < 4; i++) { const c = a[i].cmp(b[i]); if (c) return c; } return 0; }
function vsetEq(A, B) {
  if (A.length !== B.length) return false;
  const ka = A.map(vkey).sort(), kb = B.map(vkey).sort();
  return ka.every((k, i) => k === kb[i]);
}

/* ---------------- basis, (beta,tau) coordinates, lattice ---------------- */
const BB = [[F(1, 2), F(1, 2), F(-1, 2), F(-1, 2)], [F(1, 2), F(-1, 2), F(1, 2), F(-1, 2)], [F(1, 2), F(-1, 2), F(-1, 2), F(1, 2)]];
const U4 = [F(1, 2), F(1, 2), F(1, 2), F(1, 2)];
function toBT(x) { return { beta: [vdot(x, BB[0]), vdot(x, BB[1]), vdot(x, BB[2])], tau: vdot(x, U4) }; }
function fromBT(beta, tau) {
  let r = [tau.div(TWO), tau.div(TWO), tau.div(TWO), tau.div(TWO)];
  for (let i = 0; i < 3; i++) { const b = BB[i], c = beta[i]; r = [r[0].add(b[0].mul(c)), r[1].add(b[1].mul(c)), r[2].add(b[2].mul(c)), r[3].add(b[3].mul(c))]; }
  return r;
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

/* ---------------- 26 patterns ---------------- */
const PATTERNS = [];
PATTERNS.push({ b: [0, 0, 0], c: 2, type: 'T' }, { b: [0, 0, 0], c: -2, type: 'T' });
for (let z = 0; z < 3; z++) for (const v1 of [1, -1]) for (const v2 of [1, -1]) {
  const b = [0, 0, 0]; const o = [0, 1, 2].filter(i => i !== z); b[o[0]] = v1; b[o[1]] = v2;
  PATTERNS.push({ b, c: 0, type: 'E' });
}
for (let i = 0; i < 3; i++) for (const sb of [1, -1]) for (const sc of [1, -1]) {
  const b = [0, 0, 0]; b[i] = sb;
  PATTERNS.push({ b, c: sc, type: 'S' });
}
const par2 = x => ((x % 2) + 2) % 2;
function memberBT(b, j) {
  if (!b.every(x => Number.isInteger(x)) || !Number.isInteger(j)) return false;
  return par2(j) === par2(b[0] + b[1] + b[2]);
}
function patternAmbient(p, m) { return fromBT(p.b.map(x => F(x)), F(p.c, m)); }

/* ---------------- published pins (pins.json next to this script) ----------------
 * m=3..13: K2415 published census (via K2423 kit PINS_ALL).
 * m=15..25: K2423 census (diag-d4d-odd-sym log.json; m in {15,17,19} cross-checked
 * vs K2466 D4D-ALLM, m in {21,23,25} new in K2423).
 */
const PINS = JSON.parse(fs.readFileSync(__dirname + '/pins.json', 'utf8'));

/* ---------------- checks ---------------- */
let CHECKS = 0, FAILS = 0; const FAILNAMES = [];
function check(name, ok) { CHECKS++; if (!ok) { FAILS++; FAILNAMES.push(name); } }
function canonJSON(v) {
  if (Array.isArray(v)) return '[' + v.map(canonJSON).join(',') + ']';
  if (v !== null && typeof v === 'object') return '{' + Object.keys(v).sort().map(k => JSON.stringify(k) + ':' + canonJSON(v[k])).join(',') + '}';
  return JSON.stringify(v);
}

/* ---------------- 56 closed-form vertices (K2415/K2423) ---------------- */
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

/* ---------------- symbolic fit: beta = beta0 + b1c*u, j = kappa ---------------- */
function fitSymbolic() {
  const at = m => predVertsCanonical(m).map(r => { const bt = toBT(r.v); return { beta: bt.beta, j: bt.tau.mul(F(m)) }; });
  const A3 = at(3), A5 = at(5);
  const SYM = A3.map((r, idx) => {
    const b0 = [0, 1, 2].map(k => A5[idx].beta[k].mul(F(25)).sub(A3[idx].beta[k].mul(F(9))).div(F(16)));
    const b1c = [0, 1, 2].map(k => A3[idx].beta[k].sub(b0[k]).mul(F(9)));
    return { b0, b1c, kappa: A3[idx].j };
  });
  const meta = predVertsCanonical(3).map(r => ({ typ: r.typ, i: r.i, j: r.j, sg: r.sg }));
  for (let idx = 0; idx < 56; idx++) { SYM[idx].typ = meta[idx].typ; SYM[idx].i = meta[idx].i; SYM[idx].j = meta[idx].j; SYM[idx].sg = meta[idx].sg; }
  let ok = true, kappaOk = true;
  for (const m of [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25]) {
    const Am = at(m);
    for (let idx = 0; idx < 56; idx++) {
      for (let k = 0; k < 3; k++) {
        const pred = SYM[idx].b0[k].add(SYM[idx].b1c[k].div(F(m * m)));
        if (!pred.eq(Am[idx].beta[k])) ok = false;
      }
      if (!SYM[idx].kappa.eq(Am[idx].j)) kappaOk = false;
    }
  }
  check('SYM fit: beta affine in u on m=3..25 (56x3x12)', ok);
  check('SYM fit: j = kappa constant on m=3..25 (56x12)', kappaOk);
  let b0Ok = true, kapOk = true;
  for (const s of SYM) {
    const mag = s.b0.map(x => x.abs ? x.abs() : x);
    if (!(mag[0].eq(HALF) && mag[1].eq(HALF) && mag[2].eq(HALF))) b0Ok = false;
    if (!(s.kappa.isZero() || s.kappa.abs().eq(HALF) || s.kappa.abs().eq(ONE))) kapOk = false;
    for (let k = 0; k < 3; k++) if (s.b1c[k].abs().cmp(ONE) > 0) kapOk = false;
  }
  check('SYM structure: |beta0_i|=1/2, |b1c_i|<=1, kappa in {0,+-1/2,+-1}', b0Ok && kapOk);
  const counts = { t1: 0, t2: 0, t3: 0, t4: 0, t5: 0 };
  for (const s of SYM) counts[s.typ]++;
  check('SYM counts 8+8+8+8+24 = 56', counts.t1 === 8 && counts.t2 === 8 && counts.t3 === 8 && counts.t4 === 8 && counts.t5 === 24);
  return SYM;
}
function symPoint(s, m) {
  const u2 = F(m * m);
  return { beta: [0, 1, 2].map(k => s.b0[k].add(s.b1c[k].div(u2))), j: s.kappa };
}
function symAmbient(s, m) { const p = symPoint(s, m); return fromBT(p.beta, s.kappa.div(F(m))); }
function symKey(s, m) { const p = symPoint(s, m); return p.beta.map(x => x.toString()).join(',') + '|' + p.j.toString(); }

/* ---------------- integer / sqrt helpers ---------------- */
function det4num(M) {
  const a = M;
  return a[0][0] * (a[1][1] * (a[2][2] * a[3][3] - a[2][3] * a[3][2]) - a[1][2] * (a[2][1] * a[3][3] - a[2][3] * a[3][1]) + a[1][3] * (a[2][1] * a[3][2] - a[2][2] * a[3][1]))
    - a[0][1] * (a[1][0] * (a[2][2] * a[3][3] - a[2][3] * a[3][2]) - a[1][2] * (a[2][0] * a[3][3] - a[2][3] * a[3][0]) + a[1][3] * (a[2][0] * a[3][2] - a[2][2] * a[3][0]))
    + a[0][2] * (a[1][0] * (a[2][1] * a[3][3] - a[2][3] * a[3][1]) - a[1][1] * (a[2][0] * a[3][3] - a[2][3] * a[3][0]) + a[1][3] * (a[2][0] * a[3][1] - a[2][1] * a[3][0]))
    - a[0][3] * (a[1][0] * (a[2][1] * a[3][2] - a[2][2] * a[3][1]) - a[1][1] * (a[2][0] * a[3][2] - a[2][2] * a[3][0]) + a[1][2] * (a[2][0] * a[3][1] - a[2][1] * a[3][0]));
}
function isqrtNum(y) { let r = Math.floor(Math.sqrt(Math.max(0, y))); while ((r + 1) * (r + 1) <= y) r++; while (r * r > y) r--; return r; }
function isqrtBig(n) { if (n < 0n) return null; if (n < 2n) return n; let x = (n + 1n) / 2n; while (true) { const y = (x + n / x) / 2n; if (y >= x) break; x = y; } return x; }
// returns odd m >= 3 with m^2 == val, or null
function oddSqrtAtLeast3(val) {
  if (!val.isInt() || val.isNeg()) return null;
  const n = val.n;
  if (n < 9n) return null;
  const r = isqrtBig(n);
  if (r * r !== n) return null;
  if (r < 3n || (r % 2n) !== 1n) return null;
  return Number(r);
}

/* ---------------- U1: C(26,4) sweep (vertex completeness ==) ---------------- */
function sweep(SYM) {
  const MS = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25];
  const keyCache = new Map();
  const keysAt = m => {
    if (keyCache.has(m)) return keyCache.get(m);
    const S = new Set(); for (const s of SYM) S.add(symKey(s, m));
    keyCache.set(m, S); return S;
  };
  const rows = PATTERNS.map(p => ({
    r: [2 * p.b[0], 2 * p.b[1], 2 * p.b[2], 2 * p.c],
    r0: p.b[0] * p.b[0] + p.b[1] * p.b[1] + p.b[2] * p.b[2],
    r1: p.c * p.c
  }));
  const N = 26;
  let detZero = 0, dead = 0, bounded = 0, infIdent = 0, infNonIdent = 0, chosenTightBad = 0;
  const falsifications = [];
  let Mstar = 1;
  const perM = new Map(); for (const m of MS) perM.set(m, new Set());
  const identityMatch = (P, Q, det) => {
    for (let si = 0; si < 56; si++) {
      const s = SYM[si];
      let ok = true;
      for (let t = 0; t < 3; t++) {
        if (!new Frac(BigInt(P[t]), BigInt(det)).eq(s.b0[t])) { ok = false; break; }
        if (!new Frac(BigInt(Q[t]), BigInt(det)).eq(s.b1c[t])) { ok = false; break; }
      }
      if (ok && P[3] === 0 && new Frac(BigInt(Q[3]), BigInt(det)).eq(s.kappa)) return si;
    }
    return -1;
  };
  const evalH = (h, m) => { const m2 = BigInt(m * m); return h[0] * m2 + h[1]; };
  for (let a = 0; a < N; a++) for (let b = a + 1; b < N; b++) for (let c = b + 1; c < N; c++) for (let d = c + 1; d < N; d++) {
    const idx = [a, b, c, d];
    const M = idx.map(i => rows[i].r);
    const det = det4num(M);
    if (det === 0) { detZero++; continue; }
    const sdet = det > 0 ? 1 : -1;
    const P = [], Q = [];
    for (let t = 0; t < 4; t++) {
      const Mp = M.map((row, i2) => row.map((x, j2) => (j2 === t ? rows[idx[i2]].r0 : x)));
      const Mq = M.map((row, i2) => row.map((x, j2) => (j2 === t ? rows[idx[i2]].r1 : x)));
      P.push(det4num(Mp)); Q.push(det4num(Mq));
    }
    const H = [];
    let allInf = true;
    let mmax = Infinity;
    for (let w = 0; w < N; w++) {
      const rr = rows[w];
      // det*2*violation(u) = g0 + u*g1 with (beta, w=u*j) = (P + u*Q)/det:
      // g0 = 2b'.P[0..2] + 2c'.P[3] - det*|b'|^2, g1 = 2b'.Q[0..2] + 2c'.Q[3] - det*c'^2
      const G0 = rr.r[0] * P[0] + rr.r[1] * P[1] + rr.r[2] * P[2] + rr.r[3] * P[3] - det * rr.r0;
      const G1 = rr.r[0] * Q[0] + rr.r[1] * Q[1] + rr.r[2] * Q[2] + rr.r[3] * Q[3] - det * rr.r1;
      const h = [BigInt(sdet * G0), BigInt(sdet * G1)];
      H.push(h);
      if (idx.includes(w)) { if (!(h[0] === 0n && h[1] === 0n)) chosenTightBad++; continue; }
      // feasible at m iff sdet*(g0*m^2 + g1) <= 0
      const inf = h[0] < 0n || (h[0] === 0n && h[1] <= 0n);
      if (!inf) {
        allInf = false;
        let yhi = 0;
        if (h[0] > 0n) { if (h[1] < 0n) yhi = Number((-h[1]) / h[0]); }
        const mw = isqrtNum(yhi);
        if (mw < mmax) mmax = mw;
      }
    }
    if (allInf) {
      const si = identityMatch(P, Q, det);
      if (si >= 0) {
        infIdent++;
        for (const m of MS) perM.get(m).add(symKey(SYM[si], m));
        continue;
      }
      infNonIdent++;
      let yNeed = 1;
      for (let w = 0; w < N; w++) {
        const h = H[w];
        if (h[0] < 0n) { const a1 = -h[0], b1 = h[1] < 0n ? -h[1] : h[1]; const yw = Math.max(1, Math.ceil(Number(b1) / Number(a1))); if (yw > yNeed) yNeed = yw; }
      }
      let m0 = Math.max(3, isqrtNum(yNeed)); if (m0 % 2 === 0) m0++;
      let feas = true;
      for (let w = 0; w < N; w++) if (evalH(H[w], m0) > 0n) { feas = false; break; }
      if (!feas) { check('sweep inf-feasible bound m0 feasibility (subset ' + idx.join(',') + ')', false); continue; }
      const u2 = F(m0 * m0);
      const beta = [0, 1, 2].map(t => new Frac(BigInt(P[t]), BigInt(det)).add(new Frac(BigInt(Q[t]), BigInt(det)).div(u2)));
      const j = new Frac(BigInt(P[3]), BigInt(det)).mul(u2).add(new Frac(BigInt(Q[3]), BigInt(det)));
      const kk = beta.map(x => x.toString()).join(',') + '|' + j.toString();
      if (!keysAt(m0).has(kk)) falsifications.push({ subset: idx, m: m0, beta: beta.map(x => x.toString()), j: j.toString() });
      continue;
    }
    bounded++;
    if (mmax < 3) { dead++; continue; }
    if (mmax > Mstar) Mstar = mmax;
    for (let m = 3; m <= mmax; m += 2) {
      let feas = true;
      for (let w = 0; w < N; w++) {
        if (idx.includes(w)) continue;
        if (evalH(H[w], m) > 0n) { feas = false; break; }
      }
      if (!feas) continue;
      const u2 = F(m * m);
      const beta = [0, 1, 2].map(t => new Frac(BigInt(P[t]), BigInt(det)).add(new Frac(BigInt(Q[t]), BigInt(det)).div(u2)));
      const j = new Frac(BigInt(P[3]), BigInt(det)).mul(u2).add(new Frac(BigInt(Q[3]), BigInt(det)));
      const kk = beta.map(x => x.toString()).join(',') + '|' + j.toString();
      if (!keysAt(m).has(kk)) falsifications.push({ subset: idx, m, beta: beta.map(x => x.toString()), j: j.toString() });
      else if (perM.has(m)) perM.get(m).add(kk);
    }
  }
  check('sweep: chosen-4 constraints identically tight for every det!=0 candidate', chosenTightBad === 0);
  check('sweep: NO inf-feasible non-identity candidates (== direction universal)', infNonIdent === 0);
  check('sweep: NO falsifications (feasible point outside the 56 closed forms)', falsifications.length === 0);
  for (const m of MS) {
    let all56 = true;
    for (const s of SYM) if (!perM.get(m).has(symKey(s, m))) all56 = false;
    check('sweep per-m coverage: all 56 closed forms hit by feasible candidates (m=' + m + ')', all56);
  }
  return { candidates: 14950, det_zero: detZero, dead, bounded, inf_ident: infIdent, inf_nonident: infNonIdent, falsifications, Mstar };
}

/* ---------------- U2: incidence (A*m^2+B tie analysis) ---------------- */
function incidence(SYM) {
  const masks = [];
  const exceptions = [];
  let aIntOK = true, aNonposOK = true, bIntOK = true;
  for (const s of SYM) {
    let msk = 0;
    for (let w = 0; w < 26; w++) {
      const p = PATTERNS[w];
      const A = F(p.b[0]).mul(s.b0[0]).add(F(p.b[1]).mul(s.b0[1])).add(F(p.b[2]).mul(s.b0[2])).sub(F(p.b[0] * p.b[0] + p.b[1] * p.b[1] + p.b[2] * p.b[2], 2));
      const B = F(p.b[0]).mul(s.b1c[0]).add(F(p.b[1]).mul(s.b1c[1])).add(F(p.b[2]).mul(s.b1c[2])).add(s.kappa.mul(F(p.c))).sub(F(p.c * p.c, 2));
      if (!A.mul(TWO).isInt()) aIntOK = false;
      if (!B.mul(TWO).isInt()) bIntOK = false;
      if (A.isPos()) aNonposOK = false;
      if (A.isZero()) { if (B.isZero()) msk |= (1 << w); }
      else {
        const m = oddSqrtAtLeast3(B.div(A.neg()));
        if (m !== null) exceptions.push({ vertex: s.typ, w, m });
      }
    }
    masks.push(msk);
  }
  check('U2 incidence: 2A in Z, 2B in Z (56x26)', aIntOK && bIntOK);
  check('U2 incidence: A <= 0 (56x26, K2423 S5 consistency)', aNonposOK);
  check('U2 incidence: NO exceptional m (56x26 ties)', exceptions.length === 0);
  // every symbolic vertex has an always-tight rank-4 pattern subset
  let rankOK = true;
  for (let vi = 0; vi < 56; vi++) {
    const bits = []; for (let w = 0; w < 26; w++) if ((masks[vi] >> w) & 1) bits.push(w);
    let found = false;
    for (let a = 0; a < bits.length && !found; a++) for (let b = a + 1; b < bits.length && !found; b++) for (let c = b + 1; c < bits.length && !found; c++) for (let d = c + 1; d < bits.length && !found; d++) {
      const M = [bits[a], bits[b], bits[c], bits[d]].map(w => [2 * PATTERNS[w].b[0], 2 * PATTERNS[w].b[1], 2 * PATTERNS[w].b[2], 2 * PATTERNS[w].c]);
      if (det4num(M) !== 0) found = true;
    }
    if (!found) rankOK = false;
  }
  check('U2: every symbolic vertex has an always-tight rank-4 subset (56)', rankOK);
  return { masks, exceptions };
}

/* ---------------- face lattice from masks ---------------- */
function facesFromMasks(masks) {
  const cand = new Set();
  for (const msk of masks) {
    const bits = []; for (let i = 0; i < 26; i++) if ((msk >> i) & 1) bits.push(i);
    const tot = 1 << bits.length;
    for (let S = 1; S < tot; S++) { let v = 0; for (let t = 0; t < bits.length; t++) if ((S >> t) & 1) v |= 1 << bits[t]; cand.add(v); }
  }
  const faceMap = new Map();
  for (const S of cand) {
    const vs = []; for (let j = 0; j < masks.length; j++) if ((masks[j] & S) === S) vs.push(j);
    if (vs.length === 0) continue;
    const key = vs.join(',');
    if (!faceMap.has(key)) faceMap.set(key, vs);
  }
  return [...faceMap.values()];
}
function chainDims(faceList) {
  const faces = faceList.map(vs => ({ vs, n: vs.length, vm: vs.reduce((a, i) => a | (1n << BigInt(i)), 0n), dim: -1 }));
  faces.sort((p, q) => p.n - q.n || (p.vs.join(',') < q.vs.join(',') ? -1 : 1));
  for (const f of faces) {
    if (f.n === 1) { f.dim = 0; continue; }
    let mx = -1;
    for (const g of faces) {
      if (g.n >= f.n) break;
      if ((g.vm & f.vm) === g.vm) { if (g.dim > mx) mx = g.dim; }
    }
    f.dim = mx + 1;
  }
  faces.sort((p, q) => (p.dim - q.dim) || (p.n - q.n) || (p.vs.join(',') < q.vs.join(',') ? -1 : 1));
  return faces;
}

/* ---------------- linear algebra (Frac) ---------------- */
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
        for (let j = 0; j < 4; j++) M[i][j] = M[i][j].sub(f.mul(M[rank][j]));
      }
    }
    rank++;
  }
  return rank;
}
function affineHullCenter(pts) { // K2423 convention: falls back to pts[0] on singular Gram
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
function trueHullCenter(pts) { // least squares on an independent basis (no fallback)
  const v0 = pts[0];
  const basis = [];
  for (let i = 1; i < pts.length && basis.length < 4; i++) {
    const d = vsub(pts[i], v0);
    const rows = [...basis, d];
    // rank of rows:
    let rank = 0;
    const M = rows.map(r => [r[0], r[1], r[2], r[3]]);
    const kk = M.length;
    for (let c = 0; c < 4 && rank < kk; c++) {
      let p = -1;
      for (let ii = rank; ii < kk; ii++) if (!M[ii][c].isZero()) { p = ii; break; }
      if (p < 0) continue;
      const t = M[rank]; M[rank] = M[p]; M[p] = t;
      for (let ii = 0; ii < kk; ii++) {
        if (ii !== rank && !M[ii][c].isZero()) {
          const f = M[ii][c].div(M[rank][c]);
          for (let j = 0; j < 4; j++) M[ii][j] = M[ii][j].sub(f.mul(M[rank][j]));
        }
      }
      rank++;
    }
    if (rank === rows.length) basis.push(d);
  }
  if (basis.length === 0) return v0;
  const G = basis.map(a => basis.map(b => vdot(a, b)));
  const rhs = basis.map(a => vdot(a, v0).neg());
  const t = solveN(G, rhs);
  if (!t) return null;
  let c = v0;
  for (let i = 0; i < basis.length; i++) c = vadd(c, vscale(basis[i], t[i]));
  return c;
}
function nullNormal(a, b, c) {
  const rows = [a, b, c].map(v => v.map(x => x));
  const M = rows.map(r => [r[0], r[1], r[2], r[3]]);
  let rank = 0; const piv = [];
  for (let cc = 0; cc < 4 && rank < 3; cc++) {
    let p = -1;
    for (let i = rank; i < 3; i++) if (!M[i][cc].isZero()) { p = i; break; }
    if (p < 0) continue;
    const t = M[rank]; M[rank] = M[p]; M[p] = t;
    for (let i = 0; i < 3; i++) {
      if (i !== rank && !M[i][cc].isZero()) {
        const f = M[i][cc].div(M[rank][cc]);
        for (let j = 0; j < 4; j++) M[i][j] = M[i][j].sub(f.mul(M[rank][j]));
      }
    }
    piv.push(cc); rank++;
  }
  if (rank < 3) return null;
  // solve M x = 0 with free variable at the non-pivot column
  const free = [0, 1, 2, 3].find(cc => !piv.includes(cc));
  const x = [ZERO, ZERO, ZERO, ZERO];
  x[free] = ONE;
  for (let i = 2; i >= 0; i--) {
    let s = M[i][free].neg();
    for (let j = i + 1; j < 3; j++) s = s.sub(M[i][piv[j]].mul(x[piv[j]]));
    x[piv[i]] = s.div(M[i][piv[i]]);
  }
  return x;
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
    for (const p of pts) { const t = vdot(N, p).sub(c0); const cc = t.isZero() ? 0 : (t.isPos() ? 1 : -1); if (cc > 0) pos++; else if (cc < 0) neg++; }
    if (pos > 0 && neg > 0) continue;
    let Nn = N, c0n = c0;
    if (neg > 0) { Nn = Nn.map(x => x.neg()); c0n = c0n.neg(); }
    let lcm = 1n;
    for (const f of Nn) lcm = lcm * f.d / bgcd(lcm, f.d);
    let ints = Nn.map(f => (f.n * lcm) / f.d);
    let g = 0n; for (const i of ints) g = bgcd(g, i);
    if (g === 0n) g = 1n;
    ints = ints.map(i => i / g);
    const c0i = c0n.mul(new Frac(lcm)).div(new Frac(g));
    const key = ints.join(',') + '|' + c0i.toString();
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
    const vs = []; for (let j = 0; j < n; j++) if ((masks[j] & S) === S) vs.push(j);
    if (vs.length === 0) continue;
    const key = vs.join(',');
    if (faceMap.has(key)) continue;
    faceMap.set(key, affineDim(vs.map(j => pts[j])));
  }
  const f = [0, 0, 0, 0];
  for (const dim of faceMap.values()) if (dim >= 0 && dim <= 3) f[dim]++;
  return { f, facets: nf, euler: f[0] - f[1] + f[2] - f[3] };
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

/* ---------------- U3: vertex on-sets (all lattice points) ---------------- */
function vertexOnsets(SYM) {
  const JP = []; for (let j = -8; j <= 8; j++) JP.push(j);
  const out = [];
  const exceptions = [];
  let maxB = ZERO;
  let bIntOK = true, jRangeOK = true;
  for (const s of SYM) {
    const always = []; // (b, j') integer pairs
    for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
      for (const jp of JP) {
        if (b1 === 0 && b2 === 0 && b3 === 0 && jp === 0) continue;
        if (!memberBT([b1, b2, b3], jp)) continue;
        const A = F(b1).mul(s.b0[0]).add(F(b2).mul(s.b0[1])).add(F(b3).mul(s.b0[2])).sub(F(b1 * b1 + b2 * b2 + b3 * b3, 2));
        const B = F(b1).mul(s.b1c[0]).add(F(b2).mul(s.b1c[1])).add(F(b3).mul(s.b1c[2])).add(s.kappa.mul(F(jp))).sub(F(jp * jp, 2));
        if (!B.mul(TWO).isInt()) bIntOK = false;
        if (B.cmp(maxB) > 0) maxB = B;
        if (A.isZero()) { if (B.isZero()) { always.push([b1, b2, b3, jp]); if (Math.abs(jp) > 4) jRangeOK = false; } }
        else if (A.isNeg()) {
          const m = oddSqrtAtLeast3(B.div(A.neg()));
          if (m !== null) exceptions.push({ vertex: s.typ, b: [b1, b2, b3], jp, m });
        }
      }
    }
    out.push({ s, always });
  }
  check('U3 onsets: 2B in Z on the whole grid', bIntOK);
  check('U3 onsets: always-tie |j\'| <= 4 (grid [-8,8] sufficient)', jRangeOK);
  check('U3 onsets: B <= 2 on the whole grid (lemma BOUND)', maxB.cmp(TWO) <= 0);
  check('U3 onsets: NO exceptional m', exceptions.length === 0);
  const sizeHist = {};
  for (const o of out) { const sz = 1 + o.always.length; sizeHist[sz] = (sizeHist[sz] || 0) + 1; }
  check('U3 onsets: sizes {5:40, 8:16} universal', JSON.stringify(sizeHist) === '{"5":40,"8":16}');
  // cell structure
  let simplexOK = 0, crossOK = 0;
  for (const o of out) {
    const pts = [[0, 0, 0, 0], ...o.always];
    if (pts.length === 5) {
      const M = [1, 2, 3, 4].map(i => pts[i]);
      if (det4num(M) !== 0) simplexOK++;
    } else if (pts.length === 8) {
      const c = [0, 1, 2, 3].map(k => pts.reduce((sm, p) => sm + p[k], 0) / 8);
      // pairing: each p has partner 2c - p in the set
      const key = p => p.join(',');
      const set = new Set(pts.map(key));
      let pairs = 0;
      const used = new Set();
      for (const p of pts) {
        if (used.has(key(p))) continue;
        const q = [0, 1, 2, 3].map(k => 2 * c[k] - p[k]);
        if (set.has(key(q)) && key(q) !== key(p)) { used.add(key(p)); used.add(key(q)); pairs++; }
      }
      if (pairs === 4) {
        // rank of the 4 difference vectors p - c (one per pair)
        const reps = []; const seen2 = new Set();
        for (const p of pts) { if (!used.has(key(p)) || seen2.has(key(p))) continue; const q = [0, 1, 2, 3].map(k => 2 * c[k] - p[k]); seen2.add(key(q)); reps.push(p); }
        const M = reps.map(p => [p[0] - c[0], p[1] - c[1], p[2] - c[2], p[3] - c[3]]);
        if (det4num(M) !== 0) crossOK++;
      }
    }
  }
  check('U3 cells: 40 five-point on-sets are affine rank 5 (4-simplices)', simplexOK === 40);
  check('U3 cells: 16 eight-point on-sets are 4 antipodal pairs + rank 4 (4-cross-polytopes)', crossOK === 16);
  return { out, sizeHist, exceptions, maxB: maxB.toString(), simplexOK, crossOK };
}

/* ---------------- U4: face relint on-sets (barycenters) ---------------- */
function relintOnsets(SYM, faces) {
  const JP = []; for (let j = -8; j <= 8; j++) JP.push(j);
  const exceptions = [];
  const perFace = [];
  let maxB = ZERO;
  let aNonposOK = true, bIntOK = true;
  for (const f of faces) {
    const k = f.vs.length;
    const b0c = [0, 1, 2].map(t2 => SYM[f.vs[0]].b0[t2].div(F(k)));
    const b1c = [0, 1, 2].map(t2 => SYM[f.vs[0]].b1c[t2].div(F(k)));
    for (let i = 1; i < k; i++) for (let t2 = 0; t2 < 3; t2++) { b0c[t2] = b0c[t2].add(SYM[f.vs[i]].b0[t2].div(F(k))); b1c[t2] = b1c[t2].add(SYM[f.vs[i]].b1c[t2].div(F(k))); }
    let kc = SYM[f.vs[0]].kappa.div(F(k));
    for (let i = 1; i < k; i++) kc = kc.add(SYM[f.vs[i]].kappa.div(F(k)));
    const always = [];
    for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
      for (const jp of JP) {
        if (b1 === 0 && b2 === 0 && b3 === 0 && jp === 0) continue;
        if (!memberBT([b1, b2, b3], jp)) continue;
        const A = F(b1).mul(b0c[0]).add(F(b2).mul(b0c[1])).add(F(b3).mul(b0c[2])).sub(F(b1 * b1 + b2 * b2 + b3 * b3, 2));
        const B = F(b1).mul(b1c[0]).add(F(b2).mul(b1c[1])).add(F(b3).mul(b1c[2])).add(kc.mul(F(jp))).sub(F(jp * jp, 2));
        if (A.isPos()) aNonposOK = false;
        if (B.cmp(maxB) > 0) maxB = B;
        if (A.isZero()) { if (B.isZero()) always.push([b1, b2, b3, jp]); }
        else {
          const m = oddSqrtAtLeast3(B.div(A.neg()));
          if (m !== null) exceptions.push({ face: f.vs.join(','), dim: f.dim, b: [b1, b2, b3], jp, m });
        }
      }
    }
    perFace.push({ f, always, size: 1 + always.length });
  }
  check('U4 relint: A^c <= 0 on the whole grid (all faces)', aNonposOK);
  check('U4 relint: B^c <= 2 on the whole grid (lemma BOUND)', maxB.cmp(TWO) <= 0);
  check('U4 relint: NO exceptional m (all faces)', exceptions.length === 0);
  const perDim = {};
  const spectrum = new Set([1]); // interior
  for (const pf of perFace) {
    const key = pf.f.dim + ':' + pf.size;
    perDim[key] = (perDim[key] || 0) + 1;
    spectrum.add(pf.size);
  }
  const spec = [...spectrum].sort((a, b) => a - b);
  check('U4 relint spectrum == {1,2,3,4,5,8}', JSON.stringify(spec) === '[1,2,3,4,5,8]');
  // facets: on-set is exactly {0, w_F}
  let facetOK = true;
  for (const pf of perFace) {
    if (pf.f.dim !== 3) continue;
    if (pf.size !== 2) { facetOK = false; continue; }
    const [b1, b2, b3, jp] = pf.always[0];
    const w = PATTERNS.findIndex(p => p.b[0] === b1 && p.b[1] === b2 && p.b[2] === b3 && p.c === jp);
    if (w < 0) facetOK = false;
  }
  check('U4 relint: every facet on-set is {0, w_F} with w_F a pattern (size 2)', facetOK);
  return { perFace, perDim, spectrum: spec, exceptions, maxB: maxB.toString() };
}

/* ---------------- main ---------------- */
function main() {
  const log = {
    kit: 'diag-d4d-face-2105z-20261215',
    family: 'D4d_m = D4 + Z(1/m)*delta (m odd >= 3), (beta,j) coordinates',
    method: 'exact BigInt rationals; C(26,4) u-symbolic sweep (== direction), A*m^2+B tie analysis with B<=2 lemma, barycenter relint on-sets, per-m census with published pins',
    universal: {}, census: [], checks: 0, failures: 0, failed_checks: []
  };
  const self = fs.readFileSync(__filename, 'utf8');
  log.script_sha256 = crypto.createHash('sha256').update(self).digest('hex');
  log.script_bytes = Buffer.byteLength(self, 'utf8');

  // S0
  let orthOK = true;
  for (let i = 0; i < 3; i++) {
    for (let j = 0; j < 3; j++) if (!vdot(BB[i], BB[j]).eq(i === j ? ONE : ZERO)) orthOK = false;
    if (!vdot(BB[i], U4).eq(ZERO)) orthOK = false;
  }
  if (!vdot(U4, U4).eq(ONE)) orthOK = false;
  check('S0 {b1,b2,b3,u} orthonormal', orthOK);
  const patTypes = { T: 0, E: 0, S: 0 };
  for (const p of PATTERNS) patTypes[p.type]++;
  check('S0 patterns: 2 T + 12 E + 12 S = 26', patTypes.T === 2 && patTypes.E === 12 && patTypes.S === 12);
  log.universal.patterns = PATTERNS.map(p => ({ b: p.b, c: p.c, type: p.type }));

  const SYM = fitSymbolic();
  log.universal.symv = SYM.map(s => ({ typ: s.typ, i: s.i, j: s.j, sg: s.sg, b0: s.b0.map(x => x.toString()), b1c: s.b1c.map(x => x.toString()), kappa: s.kappa.toString() }));

  // U1 sweep
  log.universal.sweep = sweep(SYM);

  // U2 incidence + universal face lattice
  const inc = incidence(SYM);
  log.universal.incidence = { exceptions: inc.exceptions };
  const uniFaces = chainDims(facesFromMasks(inc.masks));
  const fv = [0, 0, 0, 0];
  for (const f of uniFaces) if (f.dim >= 0 && f.dim <= 3) fv[f.dim]++;
  check('U2 universal f-vector == (56,144,114,26)', fv[0] === 56 && fv[1] === 144 && fv[2] === 114 && fv[3] === 26);
  check('U2 universal Euler', fv[0] - fv[1] + fv[2] - fv[3] === 0);
  log.universal.faces = { count: uniFaces.length, f_vector: fv, per_dim: {} };
  for (const f of uniFaces) { const k = f.dim; log.universal.faces.per_dim[k] = (log.universal.faces.per_dim[k] || 0) + 1; }

  // U3 vertex on-sets
  const vons = vertexOnsets(SYM);
  log.universal.vertex_onsets = { size_hist: vons.sizeHist, exceptions: vons.exceptions, maxB: vons.maxB, simplex: vons.simplexOK, cross_polytope: vons.crossOK };

  // U4 relint on-sets
  const rel = relintOnsets(SYM, uniFaces);
  log.universal.relint = { per_dim: rel.perDim, spectrum: rel.spectrum, exceptions: rel.exceptions, maxB: rel.maxB };

  // per-m census
  const MS = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25];
  for (const m of MS) {
    const rec = { m };
    const relm = relevant(m);
    rec.rel_count = relm.length;
    check('m=' + m + ' rel == 26', relm.length === 26);
    const patAmb = PATTERNS.map(p => patternAmbient(p, m));
    rec.rel_pattern_match = vsetEq(relm, patAmb);
    check('m=' + m + ' rel == 26 patterns (ambient roundtrip)', rec.rel_pattern_match);
    rec.rel = relm.map(vkey);
    const pin = PINS[String(m)];
    if (pin && pin.rel_keys) {
      check('m=' + m + ' rel_keys pin (K2415)', rec.rel.slice().sort().join(';') === pin.rel_keys);
    }
    // vertices (symbolic, sorted) == canonical
    const amb = SYM.map(s => symAmbient(s, m));
    const order = amb.map((v, i) => i).sort((x, y) => vcmp(amb[x], amb[y]));
    const verts = order.map(i => amb[i]);
    rec.vertex_count = verts.length;
    check('m=' + m + ' 56 vertices', verts.length === 56);
    const can = predVertsCanonical(m).map(r => r.v);
    rec.vertices_canonical_match = vsetEq(verts, can);
    check('m=' + m + ' vertices == 56 closed forms (canonical)', rec.vertices_canonical_match);
    // norms
    const norms = verts.map(vnorm2);
    const rho2 = norms.reduce((a, b) => a.cmp(b) >= 0 ? a : b);
    rec.rho2 = rho2.toString();
    check('m=' + m + ' rho2 == (3m^2+1)/4m^2', rho2.eq(F(3 * m * m + 1, 4 * m * m)));
    const secNorm = F(3 * m * m * m * m - 2 * m * m + 3, 4 * m * m * m * m);
    const nMax = norms.filter(n => n.eq(rho2)).length;
    const nSec = norms.filter(n => n.eq(secNorm)).length;
    rec.iso_max_vertices = nMax; rec.secondary_vertices = nSec;
    rec.secondary_norm2 = secNorm.toString();
    check('m=' + m + ' 16 iso + 40 secondary', nMax === 16 && nSec === 40);
    if (pin) {
      check('m=' + m + ' rho2 pin', rec.rho2 === pin.rho2);
      check('m=' + m + ' secondary pin', rec.secondary_norm2 === pin.secondary_norm2);
    }
    // per-m feasibility + rank-4 tight subset (S2 cross-check, ambient, pattern-indexed)
    let feasOK = true, rankOKm = true;
    const hsP = patAmb.map(v => vnorm2(v).div(TWO));
    for (let vi = 0; vi < 56; vi++) {
      const tightRows = [];
      for (let w = 0; w < 26; w++) {
        const d = vdot(verts[vi], patAmb[w]).sub(hsP[w]);
        if (d.isPos()) feasOK = false;
        if (d.isZero()) tightRows.push([2 * PATTERNS[w].b[0], 2 * PATTERNS[w].b[1], 2 * PATTERNS[w].b[2], 2 * PATTERNS[w].c]);
      }
      let found = false;
      for (let a = 0; a < tightRows.length && !found; a++) for (let b = a + 1; b < tightRows.length && !found; b++) for (let c = b + 1; c < tightRows.length && !found; c++) for (let d = c + 1; d < tightRows.length && !found; d++) {
        if (det4num([tightRows[a], tightRows[b], tightRows[c], tightRows[d]]) !== 0) found = true;
      }
      if (!found) rankOKm = false;
    }
    check('m=' + m + ' S2 cross-check: all 26 constraints feasible at the 56 vertices', feasOK);
    check('m=' + m + ' S2 cross-check: rank-4 tight subset per vertex', rankOKm);
    // per-m direct face lattice (independent of universal masks)
    const masksM = verts.map(x => { let msk = 0; for (let i = 0; i < 26; i++) if (vdot(x, patAmb[i]).cmp(hsP[i]) === 0) msk |= (1 << i); return msk; });
    const facesM = facesFromMasks(masksM);
    const fM = [0, 0, 0, 0];
    const facesMD = [];
    for (const vs of facesM) { const dim = affineDim(vs.map(j => verts[j])); if (dim >= 0 && dim <= 3) fM[dim]++; facesMD.push({ idxs: vs, dim }); }
    rec.f_vector = fM;
    check('m=' + m + ' per-m direct f == (56,144,114,26)', fM[0] === 56 && fM[1] === 144 && fM[2] === 114 && fM[3] === 26);
    if (pin) check('m=' + m + ' f_vector pin', canonJSON(fM) === canonJSON(pin.f_vector));
    // cross: per-m face vertex sets == universal face vertex sets
    const symIdxToSorted = new Map(); order.forEach((si, pos) => symIdxToSorted.set(si, pos));
    const uniSets = new Set(uniFaces.map(f => f.vs.map(si => symIdxToSorted.get(si)).sort((a, b) => a - b).join(',')));
    const perSets = new Set(facesM.map(vs => vs.slice().sort((a, b) => a - b).join(',')));
    let same = uniSets.size === perSets.size;
    if (same) for (const k2 of perSets) if (!uniSets.has(k2)) { same = false; break; }
    check('m=' + m + ' per-m face vertex sets == universal face vertex sets', same);
    // per-m dims == universal dims
    let dimSame = true;
    const uniBySet = new Map(uniFaces.map(f => [f.vs.map(si => symIdxToSorted.get(si)).sort((a, b) => a - b).join(','), f.dim]));
    for (const fd of facesMD) { const k2 = fd.idxs.slice().sort((a, b) => a - b).join(','); const ud = uniBySet.get(k2); if (ud === undefined || ud !== fd.dim) dimSame = false; }
    check('m=' + m + ' per-m affineDim == universal chain dim (all faces)', dimSame);
    // vertex on-sets per-m (window scan) == universal always-sets
    const win = windowDK(m, 4 * m * m);
    const winFrac = win.map(dk => dkToVec(dk, m));
    const vOnM = verts.map(x => onset(x, winFrac));
    const sizeHistM = {};
    for (const on of vOnM) sizeHistM[on.size] = (sizeHistM[on.size] || 0) + 1;
    rec.vertex_onset_sizes = sizeHistM;
    check('m=' + m + ' vertex on-set sizes {5:40,8:16} (window scan)', JSON.stringify(sizeHistM) === '{"5":40,"8":16}');
    if (pin) check('m=' + m + ' onset pin', canonJSON(sizeHistM) === canonJSON(pin.onset));
    let vonSame = true;
    for (let vi = 0; vi < 56; vi++) {
      const symI = order[vi];
      const uni = [vkey(patternAmbient({ b: [0, 0, 0], c: 0 }, m)), ...vons.out[symI].always.map(p => vkey(patternAmbient({ b: [p[0], p[1], p[2]], c: p[3] }, m)))];
      const got = vOnM[vi].set.map(vkey);
      if (JSON.stringify(uni.slice().sort()) !== JSON.stringify(got.slice().sort())) {
        vonSame = false;
        if (process.env.DBG_VON) { console.error('VONDIFF m=' + m + ' v=' + vi + ' type=' + verts[vi].t); console.error('  uni: ' + JSON.stringify(uni.slice().sort())); console.error('  got: ' + JSON.stringify(got.slice().sort())); }
      }
    }
    check('m=' + m + ' per-m window on-sets == universal always-sets (56 vertices)', vonSame);
    // cells (representatives)
    const cellTypes = {};
    const seenSizes = new Set();
    for (let i = 0; i < verts.length; i++) {
      const sz = vOnM[i].size;
      if (seenSizes.has(sz)) continue;
      seenSizes.add(sz);
      const fv2 = cellFvector(vOnM[i].set);
      cellTypes[sz + ':' + fv2.f.join(',')] = sizeHistM[sz];
      check('m=' + m + ' cell(size ' + sz + ') Euler', fv2.f[0] - fv2.f[1] + fv2.f[2] - fv2.f[3] === 0);
    }
    rec.cells = cellTypes;
    if (pin) check('m=' + m + ' cells pin', canonJSON(cellTypes) === canonJSON(pin.cells));
    // K2423-convention face-center hist (with fallback) + ach
    facesMD.sort((p, q) => (p.dim - q.dim) || (p.idxs.length - q.idxs.length) || (p.idxs.join(',') < q.idxs.join(',') ? -1 : 1));
    const faceHist = {}; const achFound = new Set();
    for (const face of facesMD) {
      if (face.dim === 0) continue;
      const c = affineHullCenter(face.idxs.map(j => verts[j]));
      const on = onset(c, winFrac);
      const k2 = face.dim + 'd:' + on.size;
      faceHist[k2] = (faceHist[k2] || 0) + 1;
      achFound.add(on.size);
    }
    rec.face_center_onset_hist = faceHist;
    rec.ach_witnesses_found = [...achFound].sort((a, b) => a - b);
    if (pin) {
      check('m=' + m + ' face_center_onset_hist pin (K2415 convention)', canonJSON(faceHist) === canonJSON(pin.face_hist));
      check('m=' + m + ' ach pin', canonJSON(rec.ach_witnesses_found) === canonJSON(pin.ach));
    }
    // true projection hist (new statistic)
    const trueHist = {};
    for (const face of facesMD) {
      if (face.dim === 0) continue;
      const c = trueHullCenter(face.idxs.map(j => verts[j]));
      if (!c) continue;
      const on = onset(c, winFrac);
      const k2 = face.dim + 'd:' + on.size;
      trueHist[k2] = (trueHist[k2] || 0) + 1;
    }
    rec.true_projection_onset_hist = trueHist;
    // relint barycenter per-m direct cross-check (m in {3,25})
    if (m === 3 || m === 25) {
      let relSame = true;
      for (const pf of rel.perFace) {
        const kFace = pf.f.vs.length;
        const b0c = [0, 1, 2].map(t2 => SYM[pf.f.vs[0]].b0[t2].div(F(kFace)));
        for (let i = 1; i < kFace; i++) for (let t2 = 0; t2 < 3; t2++) b0c[t2] = b0c[t2].add(SYM[pf.f.vs[i]].b0[t2].div(F(kFace)));
        let kc = SYM[pf.f.vs[0]].kappa.div(F(kFace));
        for (let i = 1; i < kFace; i++) kc = kc.add(SYM[pf.f.vs[i]].kappa.div(F(kFace)));
        const b1c = [0, 1, 2].map(t2 => SYM[pf.f.vs[0]].b1c[t2].div(F(kFace)));
        for (let i = 1; i < kFace; i++) for (let t2 = 0; t2 < 3; t2++) b1c[t2] = b1c[t2].add(SYM[pf.f.vs[i]].b1c[t2].div(F(kFace)));
        const u2 = F(m * m);
        const beta = [0, 1, 2].map(t2 => b0c[t2].add(b1c[t2].div(u2)));
        const cAmb = fromBT(beta, kc.div(F(m)));
        const on = onset(cAmb, winFrac);
        if (on.size !== pf.size) relSame = false;
        const uni = [vkey(patternAmbient({ b: [0, 0, 0], c: 0 }, m)), ...pf.always.map(p => vkey(patternAmbient({ b: [p[0], p[1], p[2]], c: p[3] }, m)))];
        const got = on.set.map(vkey);
        if (JSON.stringify(uni.slice().sort()) !== JSON.stringify(got.slice().sort())) relSame = false;
      }
      check('m=' + m + ' relint barycenter window on-sets == universal sizes (all faces)', relSame);
    }
    rec.pin = pin ? { source: pin.source } : null;
    log.census.push(rec);
  }

  log.checks = CHECKS; log.failures = FAILS; log.failed_checks = FAILNAMES;
  fs.writeFileSync('output/log.json', JSON.stringify(log, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1) + '\n');
  console.log('checks=' + CHECKS + ' failures=' + FAILS);
  for (const n of FAILNAMES) console.log('FAIL: ' + n);
  console.log('universal: sweep det0=' + log.universal.sweep.det_zero + ' dead=' + log.universal.sweep.dead + ' bounded=' + log.universal.sweep.bounded + ' inf_ident=' + log.universal.sweep.inf_ident + ' inf_nonident=' + log.universal.sweep.inf_nonident + ' fals=' + log.universal.sweep.falsifications.length + ' Mstar=' + log.universal.sweep.Mstar);
  console.log('universal: f=' + JSON.stringify(fv) + ' relint=' + JSON.stringify(rel.spectrum) + ' cells 40 simplex + 16 cross');
  console.log('census: ' + log.census.map(r => r.m + ':f=' + JSON.stringify(r.f_vector)).join(' '));
  if (FAILS === 0) console.log('D4DFACE_OK');
  process.exitCode = FAILS > 0 ? 1 : 0;
}
main();
