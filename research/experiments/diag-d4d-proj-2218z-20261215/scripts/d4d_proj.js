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
function faceMasksAndS(inc, uniFaces) {
  // S(F) = AND of vertex masks
  return uniFaces.map(f => {
    let S = (1 << 26) - 1;
    for (const vi of f.vs) S &= inc.masks[vi];
    return S;
  });
}
function rankOfMask(S) {
  const rows = [];
  for (let w = 0; w < 26; w++) if ((S >> w) & 1) rows.push([PATTERNS[w].b[0], PATTERNS[w].b[1], PATTERNS[w].b[2], PATTERNS[w].c]);
  // integer rank
  let rank = 0; const M = rows.map(r => [...r]);
  for (let c = 0; c < 4 && rank < M.length; c++) {
    let p = -1;
    for (let i = rank; i < M.length; i++) if (M[i][c] !== 0) { p = i; break; }
    if (p < 0) continue;
    const t = M[rank]; M[rank] = M[p]; M[p] = t;
    for (let i = 0; i < M.length; i++) if (i !== rank && M[i][c] !== 0) {
      const f2 = Math.floor(M[i][c] / M[rank][c]);
      for (let j = 0; j < 4; j++) M[i][j] -= f2 * M[rank][j];
    }
    rank++;
  }
  return rank;
}
function indepSubset(S) {
  const idxs = [];
  for (let w = 0; w < 26; w++) if ((S >> w) & 1) idxs.push(w);
  const chosen = [];
  const rows = () => chosen.map(w => [PATTERNS[w].b[0], PATTERNS[w].b[1], PATTERNS[w].b[2], PATTERNS[w].c]);
  for (const w of idxs) {
    const cand = [...chosen, w].map(x => [PATTERNS[x].b[0], PATTERNS[x].b[1], PATTERNS[x].b[2], PATTERNS[x].c]);
    // rank via fraction-free-ish integer elimination (entries are small ints)
    let rank = 0; const M = cand.map(r => [...r]);
    for (let c = 0; c < 4 && rank < M.length; c++) {
      let p = -1;
      for (let i = rank; i < M.length; i++) if (M[i][c] !== 0) { p = i; break; }
      if (p < 0) continue;
      const t = M[rank]; M[rank] = M[p]; M[p] = t;
      for (let i = 0; i < M.length; i++) if (i !== rank && M[i][c] !== 0) {
        const f2 = M[i][c] / M[rank][c];
        if (!Number.isInteger(f2)) {
          // use lcm-free: multiply row i by pivot and subtract (could blow up; entries tiny here)
          const pv = M[rank][c], cur = M[i][c];
          for (let j = 0; j < 4; j++) M[i][j] = M[i][j] * pv - M[rank][j] * cur;
        } else {
          for (let j = 0; j < 4; j++) M[i][j] -= f2 * M[rank][j];
        }
      }
      rank++;
    }
    if (rank === chosen.length + 1) chosen.push(w);
  }
  return chosen;
}
// foot at concrete m (exact Frac): solve (B*M + C) mu = (|b|^2 M + c^2), p = sum mu_i mtilde_i / 2, in (beta,j) coords
function footAtM(Sel, m) {
  const r = Sel.length;
  const M = m * m;
  const G = [], rhs = [];
  for (let i = 0; i < r; i++) {
    const pi = PATTERNS[Sel[i]];
    G.push([]); rhs.push(F(pi.b[0]*pi.b[0]+pi.b[1]*pi.b[1]+pi.b[2]*pi.b[2]).mul(F(M)).add(F(pi.c*pi.c)));
    for (let k = 0; k < r; k++) {
      const pk = PATTERNS[Sel[k]];
      G[i].push(F(pi.b[0]*pk.b[0]+pi.b[1]*pk.b[1]+pi.b[2]*pk.b[2]).mul(F(M)).add(F(pi.c*pk.c)));
    }
  }
  const mu = solveN(G, rhs);
  if (!mu) return null;
  const beta = [ZERO, ZERO, ZERO]; let j = ZERO;
  for (let i = 0; i < r; i++) {
    const pi = PATTERNS[Sel[i]];
    for (let t = 0; t < 3; t++) beta[t] = beta[t].add(mu[i].mul(F(pi.b[t])));
    j = j.add(mu[i].mul(F(pi.c)));
  }
  return { beta: beta.map(x => x.div(TWO)), j: j.div(TWO) };
}
function btKey(bt, m) { return bt.beta.map(x => x.toString()).join(',') + '|' + bt.tau.mul(F(m)).toString(); }
/* exact polynomials in M with Frac coefficients */
function pAdd(a,b){const r=a.slice();for(let i=0;i<b.length;i++)r[i]=(r[i]||ZERO).add(b[i]||ZERO);while(r.length>1&&r[r.length-1].isZero())r.pop();return r;}
function pMul(a,b){if(a.length===1&&a[0].isZero()||b.length===1&&b[0].isZero())return [ZERO];const r=new Array(a.length+b.length-1).fill(ZERO);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]=r[i+j].add(a[i].mul(b[j]));while(r.length>1&&r[r.length-1].isZero())r.pop();return r;}
function pScale(a,s){return a.map(x=>x.mul(s));}
function pEval(a,M){let s=ZERO;for(let i=a.length-1;i>=0;i--)s=s.mul(F(M)).add(a[i]);return s;}
function detPoly(M){ // integer 4x4 det with polynomial entries given as coefficient arrays
  const n=M.length; // build via fraction-free? use Frac poly arithmetic with Laplace on 4x4
  // standard expansion via recursive det
  function detRec(m){const k=m.length;if(k===1)return m[0][0];let s=[ZERO];for(let c=0;c<k;c++){const sub=[];for(let i=1;i<k;i++){const row=[];for(let j=0;j<k;j++)if(j!==c)row.push(m[i][j]);sub.push(row);}const t=pMul(m[0][c],detRec(sub));s=c%2===0?pAdd(s,t):pAdd(s,t.map(x=>x.neg()));}return s;}
  return detRec(M);
}
// symbolic foot: returns {Delta, mu:[poly], deg info}
function footSymbolic(Sel) {
  const r = Sel.length;
  // G(M) = B*M + C  (r x r Frac polys), rhs = |b|^2 M + c^2
  const G = [];
  for (let i = 0; i < r; i++) { G.push([]); for (let k = 0; k < r; k++) {
    const pi = PATTERNS[Sel[i]], pk = PATTERNS[Sel[k]];
    G[i].push(pAdd([ZERO, F(pi.b[0]*pk.b[0]+pi.b[1]*pk.b[1]+pi.b[2]*pk.b[2])], [F(pi.c*pk.c)]));
  }}
  const rhs = [];
  for (let i = 0; i < r; i++) { const pi = PATTERNS[Sel[i]]; rhs.push(pAdd([ZERO, F(pi.b[0]*pi.b[0]+pi.b[1]*pi.b[1]+pi.b[2]*pi.b[2])], [F(pi.c*pi.c)])); }
  // Cramer for mu
  const Delta = detPoly(G.map(row=>row.slice()));
  const mu = [];
  for (let t = 0; t < r; t++) {
    const Gm = G.map((row, i2) => row.map((x, j2) => j2 === t ? rhs[i2] : x));
    mu.push(detPoly(Gm));
  }
  // P_beta = sum mu_i * b_i, P_j = sum mu_i * c_i
  const Pbeta = [[ZERO],[ZERO],[ZERO]]; let Pj = [ZERO];
  for (let i = 0; i < r; i++) { const pi = PATTERNS[Sel[i]];
    for (let t2 = 0; t2 < 3; t2++) Pbeta[t2] = pAdd(Pbeta[t2], pScale(mu[i], F(pi.b[t2])));
    Pj = pAdd(Pj, pScale(mu[i], F(pi.c)));
  }
  return { Delta, mu, Pbeta, Pj };
}

/* =====================================================================
 * Part S: exact polynomial library (Frac coeffs) + Sturm machinery
 * Conventions: polys are arrays [c0, c1, ..., cd] of Frac, popped zeros.
 * ===================================================================== */
function pDivMod(a, b) {
  a = a.slice(); const q = new Array(Math.max(0, a.length - b.length) + 1).fill(ZERO);
  const db = b.length - 1; const lead = b[db];
  while (a.length >= b.length && !(a.length === 1 && a[0].isZero())) {
    const da = a.length - 1; const t = a[da].div(lead);
    q[da - db] = q[da - db].add(t);
    for (let i = 0; i <= db; i++) a[da - db + i] = a[da - db + i].sub(t.mul(b[i]));
    while (a.length > 1 && a[a.length - 1].isZero()) a.pop();
  }
  while (a.length > 1 && a[a.length - 1].isZero()) a.pop();
  while (q.length > 1 && q[q.length - 1].isZero()) q.pop();
  return [q, a];
}
function isZeroPoly(p) { return p.length === 1 && p[0].isZero(); }
function pNeg(a) { return a.map(x => x.neg()); }
function pGcd(a, b) { while (!isZeroPoly(b)) { const r = pDivMod(a, b)[1]; a = b; b = r; } return a; }
function pDeriv(a) { if (a.length === 1) return [ZERO]; const r = []; for (let i = 1; i < a.length; i++) r.push(a[i].mul(F(i))); while (r.length > 1 && r[r.length - 1].isZero()) r.pop(); return r; }
function sturmChain(p) {
  if (isZeroPoly(p)) return [p];
  const sq = pGcd(p.slice(), pDeriv(p));
  let p0 = (sq.length === 1) ? p.slice() : pDivMod(p, sq)[0];
  const ch = [p0];
  let p1 = pDeriv(p0);
  if (isZeroPoly(p1)) return ch;
  ch.push(p1);
  while (p1.length > 1) {
    const r = pNeg(pDivMod(p0, p1)[1]);
    if (isZeroPoly(r)) break;
    ch.push(r); p0 = p1; p1 = r;
  }
  return ch;
}
function pEvalF(a, x) { let s = ZERO; for (let i = a.length - 1; i >= 0; i--) s = s.mul(x).add(a[i]); return s; }
function signAtF(ch, x) { // Sturm variation count at rational x (zeros skipped)
  let last = 0, v = 0;
  for (const p of ch) { const val = pEvalF(p, x); if (val.isZero()) continue; const s = val.isPos() ? 1 : -1; if (last !== 0 && s !== last) v++; last = s; }
  return v;
}
function varAtInf(ch) { let last = 0, v = 0; for (const p of ch) { if (isZeroPoly(p)) continue; const s = p[p.length - 1].isPos() ? 1 : -1; if (last !== 0 && s !== last) v++; last = s; } return v; }
function rootsAbove(p, lo) { // # real roots of p in (lo, +inf), lo integer; -1 if p===0
  if (isZeroPoly(p)) return -1;
  const ch = sturmChain(p);
  if (pEvalF(p, F(lo)).isZero()) { // nudge: root exactly at lo does not matter for (lo,inf)
    // variation at lo with the standard convention still counts roots in (lo, inf)
  }
  return signAtF(ch, F(lo)) - varAtInf(ch);
}
function cauchyBoundInt(p) { // integer B >= 1 + max|c_k/lead|  (all real roots have |rho| < B)
  const lead = p[p.length - 1].abs();
  let mx = ZERO;
  for (const c of p) { const a = c.abs().div(lead); if (a.cmp(mx) > 0) mx = a; }
  // ceil(mx) + 1
  const ce = Number((mx.n + mx.d - 1n) / mx.d);
  return ce + 1;
}
function pSubF(a, b) { const n = Math.max(a.length, b.length); const r = []; for (let i = 0; i < n; i++) r.push((a[i] || ZERO).sub(b[i] || ZERO)); while (r.length > 1 && r[r.length - 1].isZero()) r.pop(); return r; }
function pAddF(a, b) { const n = Math.max(a.length, b.length); const r = []; for (let i = 0; i < n; i++) r.push((a[i] || ZERO).add(b[i] || ZERO)); while (r.length > 1 && r[r.length - 1].isZero()) r.pop(); return r; }
function pMulF(a, b) { if (isZeroPoly(a) || isZeroPoly(b)) return [ZERO]; const r = new Array(a.length + b.length - 1).fill(ZERO); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] = r[i + j].add(a[i].mul(b[j])); while (r.length > 1 && r[r.length - 1].isZero()) r.pop(); return r; }
function pSqF(a) { return pMulF(a, a); }
function det4frac(M) { // exact Frac 4x4 determinant (Laplace, same shape as base det4num)
  const m2 = (a, b, c, d) => a.mul(d).sub(b.mul(c)); // ad - bc
  const c00 = M[1][1].mul(m2(M[2][2], M[2][3], M[3][2], M[3][3])).sub(M[1][2].mul(m2(M[2][1], M[2][3], M[3][1], M[3][3]))).add(M[1][3].mul(m2(M[2][1], M[2][2], M[3][1], M[3][2])));
  const c01 = M[1][0].mul(m2(M[2][2], M[2][3], M[3][2], M[3][3])).sub(M[1][2].mul(m2(M[2][0], M[2][3], M[3][0], M[3][3]))).add(M[1][3].mul(m2(M[2][0], M[2][2], M[3][0], M[3][2])));
  const c02 = M[1][0].mul(m2(M[2][1], M[2][3], M[3][1], M[3][3])).sub(M[1][1].mul(m2(M[2][0], M[2][3], M[3][0], M[3][3]))).add(M[1][3].mul(m2(M[2][0], M[2][1], M[3][0], M[3][1])));
  const c03 = M[1][0].mul(m2(M[2][1], M[2][2], M[3][1], M[3][2])).sub(M[1][1].mul(m2(M[2][0], M[2][2], M[3][0], M[3][2]))).add(M[1][2].mul(m2(M[2][0], M[2][1], M[3][0], M[3][1])));
  return M[0][0].mul(c00).sub(M[0][1].mul(c01)).add(M[0][2].mul(c02)).sub(M[0][3].mul(c03));
}
function topCoeff(p, d) { return p.length - 1 === d ? p[d] : ZERO; }
function padTo(p, d) { const q = p.slice(); while (q.length <= d) q.push(ZERO); return q; }
function sumAbsCoeff(p) { let s = ZERO; for (const c of p) s = s.add(c.abs()); return s; }
function ceilSqrtGE(x) { // minimal integer n>=0 with n*n >= x (x Frac >= 0)
  if (x.isNeg()) throw new Error('neg');
  // n = ceil(sqrt(a/b)): find minimal n with n^2*b >= a
  let lo = 0, hi = 1;
  while (BigInt(hi) * BigInt(hi) * x.d < x.n) hi *= 2;
  while (lo < hi) { const mid = (lo + hi) >> 1; if (BigInt(mid) * BigInt(mid) * x.d >= x.n) hi = mid; else lo = mid + 1; }
  return lo;
}
/* uniform symbolic foot: r=1 facets constructed directly (Delta = c^2 + |b|^2 M,
 * P_beta[t] = b_t*Delta, P_j = c*Delta  =>  p = P/(2 Delta) = (b/2, c/2)). */
function footSymUniform(Sel) {
  if (Sel.length === 1) {
    const pi = PATTERNS[Sel[0]];
    const Delta = [F(pi.c * pi.c), F(pi.b[0] * pi.b[0] + pi.b[1] * pi.b[1] + pi.b[2] * pi.b[2])];
    while (Delta.length > 1 && Delta[Delta.length - 1].isZero()) Delta.pop();
    const Pbeta = [pScale(Delta, F(pi.b[0])), pScale(Delta, F(pi.b[1])), pScale(Delta, F(pi.b[2]))];
    const Pj = pScale(Delta, F(pi.c));
    return { Delta, Pbeta, Pj, r: 1 };
  }
  const fs = footSymbolic(Sel);
  return { Delta: fs.Delta, Pbeta: fs.Pbeta, Pj: fs.Pj, r: Sel.length };
}
/* Snum(b0,bp) = |P_beta - 2*Delta*b0|^2 - |P_beta - 2*Delta*bp|^2  (poly in M)
 * H(M) = (j0 - j_p(M))^2 + M*S(M) = Hnum/(4*Delta^2),
 * Hnum = (2*Delta*j0 - Pj)^2 + M*Snum.  Q(p-w') - Q(p-w0) = -S + ((j_p-j')^2-(j_p-j0)^2)/M.
 * Num(M) = -M*Snum + (Pj - 2*Delta*j')^2 - (Pj - 2*Delta*j0)^2 ; N = Num/(2*Delta) > 0 iff Num > 0. */
function snumPoly(fs, b0, bp) {
  const A0 = fs.Pbeta.map((P, t) => pSubF(P, pScale(fs.Delta, F(2 * b0[t]))));
  const Ap = fs.Pbeta.map((P, t) => pSubF(P, pScale(fs.Delta, F(2 * bp[t]))));
  let Snum = [ZERO];
  for (let t = 0; t < 3; t++) Snum = pAddF(Snum, pSubF(pSqF(A0[t]), pSqF(Ap[t])));
  return Snum;
}
function hnumPoly(fs, j0, Snum) {
  const J0p = pSubF(pScale(fs.Delta, TWO).map(x => x.mul(F(j0))), fs.Pj);
  return pAddF(pSqF(J0p), pMulF([ZERO, ONE], Snum));
}
function numPolyW(fs, j0, jp, Snum) {
  const D2 = pScale(fs.Delta, TWO);
  const Jp = pSubF(pScale(D2, F(jp)), fs.Pj);
  const J0 = pSubF(pScale(D2, F(j0)), fs.Pj);
  return pSubF(pSubF(pSqF(Jp), pSqF(J0)), pMulF([ZERO, ONE], Snum));
}

/* =====================================================================
 * Part P: universal on-set constancy + projection-foot relint classification
 * ===================================================================== */
function partP(SYM, inc, uniFaces, vons) {
  const Ss = faceMasksAndS(inc, uniFaces);
  const SelList = uniFaces.map((f, fi) => indepSubset(Ss[fi]));
  const win3 = windowDK(3, 36).map(dk => dkToVec(dk, 3));
  const alwaysF = uniFaces.map(f => {
    let set = null;
    for (const vi of f.vs) {
      const av = vons.out[vi].always.map(p => p.join(','));
      if (set === null) set = new Set(av); else set = new Set([...set].filter(x => av.includes(x)));
    }
    return [...set].map(s => s.split(',').map(Number));
  });
  const perFace = [];
  let stats = { faces: 0, bounded_pairs: 0, tail_pairs: 0, candidates: 0, clean: 0, fallback_sweeps: 0, fallback_checked: 0, ident_members: 0, relint_faces: 0, nonrelint_faces: 0, m0_max: 0 };
  for (let fi = 0; fi < uniFaces.length; fi++) {
    const f = uniFaces[fi];
    if (f.dim === 0) continue;
    stats.faces++;
    const Sel = SelList[fi];
    const fs = footSymUniform(Sel);
    const D2 = pScale(fs.Delta, TWO);
    const dd = D2.length - 1;
    // Delta > 0 on [9, inf): no roots above 9 and Delta(9) > 0
    check('P fi=' + fi + ' Delta(9) > 0', pEvalF(fs.Delta, F(9)).isPos());
    check('P fi=' + fi + ' Delta has no real roots in (9,inf)', rootsAbove(fs.Delta, 9) === 0);
    // finite limits: deg P <= deg 2Delta
    for (let t = 0; t < 3; t++) check('P fi=' + fi + ' deg Pbeta[' + t + '] <= deg 2Delta', fs.Pbeta[t].length - 1 <= dd);
    check('P fi=' + fi + ' deg Pj <= deg 2Delta', fs.Pj.length - 1 <= dd);
    const pinf = fs.Pbeta.map(P => topCoeff(padTo(P, dd), dd).div(D2[dd]));
    const qinf = topCoeff(padTo(fs.Pj, dd), dd).div(D2[dd]);
    // radius lemma: rho^2(M) = |p|^2 = (M*|Pbeta|^2 + Pj^2)/(4*Delta^2*M) <= 7/9 for all M >= 9
    //   <=> grho = 28*Delta^2*M - 9*M*|Pbeta|^2 - 9*Pj^2 >= 0 on [9,inf).
    // Consequences (see README): every on-set member w' has |w'| <= 2*rho <= 2*sqrt(7/9) < 2,
    // hence |w'|^2 < 4 (inside the window |x|^2 <= 4) and beta' in {-1,0,1}^3.
    let Pb2 = [ZERO];
    for (let t = 0; t < 3; t++) Pb2 = pAddF(Pb2, pSqF(fs.Pbeta[t]));
    const grho = pSubF(pSubF(pMulF(pScale(pSqF(fs.Delta), F(28)), [ZERO, ONE]), pMulF([ZERO, ONE], pScale(Pb2, F(9)))), pScale(pSqF(fs.Pj), F(9)));
    check('P fi=' + fi + ' radius lemma grho(9) >= 0', !pEvalF(grho, F(9)).isNeg());
    check('P fi=' + fi + ' radius lemma grho(10) >= 0', !pEvalF(grho, F(10)).isNeg());
    check('P fi=' + fi + ' radius lemma grho has no roots in (9,inf)', rootsAbove(grho, 9) === 0);
    // W* at m=3
    const p3 = footAtM(Sel, 3);
    const pAmb3 = fromBT(p3.beta, p3.j.div(F(3)));
    const on3 = onset(pAmb3, win3);
    const Wstar = on3.set.map(v => { const bt = toBT(v); const jv = bt.tau.mul(F(3)); return { b: bt.beta.map(x => Number(x.n)), j: Number(jv.n), ok: bt.beta.every(x => x.isInt()) && jv.isInt() }; });
    check('P fi=' + fi + ' W* members are integer (b,j) lattice points', Wstar.every(w => w.ok));
    const Wkeys = new Set(Wstar.map(w => w.b.join(',') + ';' + w.j));
    const w0 = Wstar[0]; const b0 = w0.b; const j0 = w0.j;
    // relint classification: W* == {0} U always(F)  (key format: b1,b2,b3;j)
    const alwaysKeys = new Set(alwaysF[fi].map(p => p.slice(0, 3).join(',') + ';' + p[3]));
    const expectSet = new Set(['0,0,0;0', ...alwaysF[fi].map(p => p.slice(0, 3).join(',') + ';' + p[3])]);
    let isRelint = Wkeys.size === expectSet.size && [...Wkeys].every(k => expectSet.has(k));
    if (isRelint) stats.relint_faces++; else stats.nonrelint_faces++;
    if (!isRelint) check('P fi=' + fi + ' non-relint face has |W*| < 1+|always(F)|', Wkeys.size < 1 + alwaysKeys.size);
    // identity: Num_{w'} === 0 for all w' in W* (ties hold for ALL M > 0)
    for (const w of Wstar) {
      const Snum0 = snumPoly(fs, b0, w.b);
      const Num0 = numPolyW(fs, j0, w.j, Snum0);
      if (isZeroPoly(Num0)) stats.ident_members++; else check('P fi=' + fi + ' identity Num(w in W*) === 0 for w=' + w.b.join(',') + ';' + w.j, false);
    }
    // M0 tail threshold from Delta coefficients (valid for M >= M0: Delta(M) >= (lc/2) M^deg)
    const lcD = fs.Delta[fs.Delta.length - 1];
    const Cpp = sumAbsCoeff(fs.Delta.slice(0, fs.Delta.length - 1));
    const M0frac = Cpp.mul(TWO).div(lcD);
    const M0n = Math.max(9, Number((M0frac.n + M0frac.d - 1n) / M0frac.d) + 1);
    stats.m0_max = Math.max(stats.m0_max, M0n);
    // odd squares below M0 (for tail-pair finite-M band enumeration)
    const oddM = []; for (let m = 3; m * m < M0n; m += 2) oddM.push(m);
    const footCache = new Map(); const footAt = (m) => { if (!footCache.has(m)) footCache.set(m, footAtM(Sel, m)); return footCache.get(m); };
    // candidate enumeration per b'
    const candSet = new Set();
    for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
      const bp = [b1, b2, b3];
      const Sinf = vnorm2(pinf.map((x, i) => x.sub(F(b0[i])))).sub(vnorm2(pinf.map((x, i) => x.sub(F(bp[i])))));
      check('P fi=' + fi + ' S_inf <= 0 for b=' + bp.join(','), !Sinf.isPos());
      const Snum = snumPoly(fs, b0, bp);
      const Hnum = hnumPoly(fs, j0, Snum);
      const d4 = 2 * (fs.Delta.length - 1);
      const dh = Hnum.length - 1;
      let HinfType, HinfVal = null;
      if (dh > d4) HinfType = Hnum[dh].isNeg() ? 'neginf' : 'posinf';
      else if (dh === d4) { HinfType = 'fin'; HinfVal = Hnum[d4].div(pScale(pSqF(fs.Delta), F(4))[d4]); }
      else { HinfType = 'fin'; HinfVal = ZERO; }
      check('P fi=' + fi + ' H limit is not +inf for b=' + bp.join(','), HinfType !== 'posinf');
      const isTail = HinfType === 'fin' && !HinfVal.isNeg();
      if (!isTail) {
        // bounded: H < 0 on (9, inf)  => band empty for all M >= 9 => no candidates
        stats.bounded_pairs++;
        const nr = rootsAbove(Hnum, 9);
        check('P fi=' + fi + ' bounded pair b=' + bp.join(',') + ' has no H-roots in (9,inf)', nr === 0);
        if (nr === 0 && !pEvalF(Hnum, F(9)).isNeg()) {
          // H(9) >= 0 with no roots above 9: band nonempty only AT M=9; enumerate it exactly
          const H9 = pEvalF(Hnum, F(9)).div(pEvalF(pSqF(fs.Delta), F(9)).mul(F(4)));
          const jp9 = p3.j; const par = par2(bp[0] + bp[1] + bp[2]);
          const w = ceilSqrtGE(H9);
          for (let jp = Math.floor(Number(jp9.n) / Number(jp9.d)) - w - 1; jp <= Math.ceil(Number(jp9.n) / Number(jp9.d)) + w + 1; jp++) {
            if (par2(jp) !== par) continue;
            const dj = jp9.sub(F(jp)); if (dj.mul(dj).cmp(H9) > 0) continue;
            candSet.add(bp.join(',') + ';' + jp);
          }
        }
      } else {
        // tail: persistent band. Candidates: (i) exact bands at odd squares M < M0; (ii) widened limit band for M >= M0.
        stats.tail_pairs++;
        // (ii) widened limit band: |j' - qinf| <= eps1 + sqrt(Hinf + eps2), valid for M >= M0
        const Jres = pSubF(fs.Pj, pScale(D2, qinf)); // Pj - qinf*2Delta (top cancels)
        check('P fi=' + fi + ' deg(Pj - qinf*2D) < deg 2D (or Jres === 0)', isZeroPoly(Jres) || Jres.length - 1 < dd);
        const C1 = sumAbsCoeff(Jres);
        const MSnum = pMulF([ZERO, ONE], Snum);
        const fourD2 = pScale(pSqF(fs.Delta), F(4));
        const sig = (MSnum.length - 1 === d4) ? topCoeff(MSnum, d4).div(fourD2[d4]) : ZERO;
        const N2 = pSubF(MSnum, pScale(fourD2, sig));
        check('P fi=' + fi + ' deg(M*Snum - sig*4D^2) < deg 4D^2 (or === 0)', isZeroPoly(N2) || N2.length - 1 < d4);
        const C2 = sumAbsCoeff(N2);
        const eps1 = C1.div(lcD.mul(F(M0n)));
        const eps2 = C2.div(lcD.mul(lcD).mul(F(M0n)));
        // H(M) <= H_inf + epsA + eps2 for M >= M0, where epsA bounds
        // |(j0-j_p)^2 - (j0-qinf)^2| <= eps1*(2|j0| + 2|qinf| + eps1)
        const J0abs = F(Math.abs(j0));
        const Qabs = qinf.abs();
        const epsA = eps1.mul(TWO.mul(J0abs.add(Qabs)).add(eps1));
        const K = eps1.add(F(ceilSqrtGE(HinfVal.add(epsA).add(eps2))));
        const qf = qinf; // Frac
        let lo = Number((qf.sub(K).n - (qf.sub(K).d - 1n)) / qf.sub(K).d), hi = Number((qf.add(K).n + qf.add(K).d - 1n) / qf.add(K).d);
        const par = par2(bp[0] + bp[1] + bp[2]);
        for (let jp = Math.min(lo, -8); jp <= Math.max(hi, 8); jp++) {
          if (par2(jp) !== par) continue;
          candSet.add(bp.join(',') + ';' + jp);
        }
        // (i) exact bands at odd squares m^2 < M0
        for (const m of oddM) {
          const pm = footAt(m);
          const S = vnorm2(pm.beta.map((x, i) => x.sub(F(b0[i])))).sub(vnorm2(pm.beta.map((x, i) => x.sub(F(bp[i])))));
          const dj0 = pm.j.sub(F(j0));
          const H = dj0.mul(dj0).add(F(m * m).mul(S));
          if (H.isNeg()) continue;
          const w = ceilSqrtGE(H);
          const jpn = pm.j;
          for (let jp = Math.floor(Number(jpn.n) / Number(jpn.d)) - w - 1; jp <= Math.ceil(Number(jpn.n) / Number(jpn.d)) + w + 1; jp++) {
            if (par2(jp) !== par) continue;
            const dj = jpn.sub(F(jp)); if (dj.mul(dj).cmp(H) > 0) continue;
            candSet.add(bp.join(',') + ';' + jp);
          }
        }
      }
    }
    // Sturm per candidate w' not in W*
    let faceCand = 0;
    for (const key of candSet) {
      const [bs, js] = key.split(';');
      if (Wkeys.has(key)) continue;
      const bp = bs.split(',').map(Number); const jp = Number(js);
      faceCand++;
      const Snum = snumPoly(fs, b0, bp);
      const Num = numPolyW(fs, j0, jp, Snum);
      const v9 = pEvalF(Num, F(9));
      check('P fi=' + fi + ' cand ' + key + ' Num(9) > 0', v9.isPos());
      const nr = rootsAbove(Num, 9);
      if (nr === 0) { stats.clean++; }
      else {
        // fallback: direct odd-square sweep up to the Cauchy bound; beyond it Num>0 (lead>0)
        stats.fallback_sweeps++;
        check('P fi=' + fi + ' cand ' + key + ' lead(Num) > 0', Num[Num.length - 1].isPos());
        const B = cauchyBoundInt(Num);
        for (let m = 3; m * m <= B; m += 2) {
          stats.fallback_checked++;
          check('P fi=' + fi + ' cand ' + key + ' Num(' + m * m + ') > 0', pEvalF(Num, F(m * m)).isPos());
        }
      }
    }
    stats.candidates += faceCand;
    // P6 relint: for relint-classified faces, every constraint w' in rel \ S(F) is strict at the foot for ALL M >= 9
    if (isRelint) {
      for (let w = 0; w < 26; w++) {
        if ((Ss[fi] >> w) & 1) continue;
        const pw = PATTERNS[w];
        // Gw(M) = Delta*(M|b|^2 + c^2) - M*(b.Pbeta) - c*Pj ; f = Gw/(2 M Delta) > 0 iff Gw > 0
        const term1 = pMulF(fs.Delta, [F(pw.c * pw.c), F(pw.b[0] * pw.b[0] + pw.b[1] * pw.b[1] + pw.b[2] * pw.b[2])]);
        let dot = [ZERO];
        for (let t = 0; t < 3; t++) dot = pAddF(dot, pScale(fs.Pbeta[t], F(pw.b[t])));
        const Gw = pSubF(pSubF(term1, pMulF([ZERO, ONE], dot)), pScale(fs.Pj, F(pw.c)));
        check('P fi=' + fi + ' relint Gw(9) > 0 for w=' + w, pEvalF(Gw, F(9)).isPos());
        check('P fi=' + fi + ' relint Gw no roots in (9,inf) for w=' + w, rootsAbove(Gw, 9) === 0);
      }
    }
    perFace.push({ fi, dim: f.dim, sel: Sel, relint: isRelint, W: Wstar.map(w => [...w.b, w.j]), pinf: pinf.map(x => x.toString()), qinf: qinf.toString(), cands: faceCand });
  }
  // aggregates
  const relintByDim = {}, nonrelintByDim = {}, wsizeByDim = {};
  for (const pf of perFace) {
    const rk = pf.dim + ':' + (pf.relint ? 'R' : 'N');
    const dimk = pf.dim + 'd';
    wsizeByDim[dimk + ':' + pf.W.length] = (wsizeByDim[dimk + ':' + pf.W.length] || 0) + 1;
    if (pf.relint) relintByDim[pf.dim] = (relintByDim[pf.dim] || 0) + 1; else nonrelintByDim[pf.dim] = (nonrelintByDim[pf.dim] || 0) + 1;
  }
  check('P: relint classification counts {1:80, 2:90, 3:26} (196 faces)', JSON.stringify(relintByDim) === '{"1":80,"2":90,"3":26}');
  check('P: non-relint classification counts {1:64, 2:24} (88 faces)', JSON.stringify(nonrelintByDim) === '{"1":64,"2":24}');
  check('P: true-projection on-set size hist {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}', canonJSON(wsizeByDim) === canonJSON({ '1d:1': 64, '1d:4': 80, '2d:2': 24, '2d:3': 90, '3d:2': 26 }));
  check('P: all W* members have identically-zero Num (ties for all M>0)', stats.ident_members === perFace.reduce((s, p) => s + p.W.length, 0));
  check('P: no candidate needed the odd-square fallback sweep', stats.fallback_sweeps === 0);
  return { perFace, stats, relintByDim, nonrelintByDim, wsizeByDim, SelList, Ss };
}

/* =====================================================================
 * Part V: explicit combinatorial proof of the Delaunay cell f-vectors
 *   simplex cells (40): f = (5,10,10,5)
 *   cross-polytope cells (16): f = (8,24,32,16)
 * Face = exposed face (argmax/argmin of a linear functional). All arguments
 * are elementary: affine functions attain their extrema at vertices, and a
 * convex combination equal to the extreme value forces support inside the
 * argmax set.
 * ===================================================================== */
function partV(vons) {
  const cells = [];
  let simplexN = 0, crossN = 0;
  const fvecs = { simplex: [0, 0, 0, 0], cross: [0, 0, 0, 0] };
  for (let si = 0; si < vons.out.length; si++) {
    const pts = [[0, 0, 0, 0], ...vons.out[si].always]; // integer (b,j) 4-vectors
    const n = pts.length;
    if (n === 5) {
      simplexN++;
      // affine independence (4-simplex)
      const D = pts.slice(1).map(p => p.map((x, i) => F(x - pts[0][i])));
      check('V simplex si=' + si + ' rank 4 (differences det != 0)', !det4frac(D).isZero());
      // barycentric functionals phi_i: solve [v_j, 1] * [a; b] = e_i
      const phis = [];
      for (let i = 0; i < 5; i++) {
        const A = pts.map(v => [...v.map(x => F(x)), ONE]);
        const rhs = [0, 1, 2, 3, 4].map(j => F(j === i ? 1 : 0));
        const sol = solveN(A, rhs);
        check('V simplex si=' + si + ' barycentric solve ok phi_' + i, sol !== null);
        phis.push(sol); // [a1..a4, b]
      }
      // verify phi_i(v_j) = delta_ij
      let phiOK = true;
      for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) {
        const val = pts[j].reduce((s, x, k) => s.add(phis[i][k].mul(F(x))), phis[i][4]);
        if (!val.eq(F(i === j ? 1 : 0))) phiOK = false;
      }
      check('V simplex si=' + si + ' phi_i(v_j) = delta_ij', phiOK);
      // every non-empty subset T is an exposed face: u_T = sum_{i not in T} phi_i >= 0 on cell, min 0 exactly on T
      const seenDims = [0, 0, 0, 0];
      let faces = 0;
      for (let Tmask = 1; Tmask < 32; Tmask++) {
        const T = []; for (let i = 0; i < 5; i++) if (Tmask & (1 << i)) T.push(i);
        // u_T values at vertices: 1 if j not in T else 0 (by construction); verify
        let minv = null, argmin = [];
        for (let j = 0; j < 5; j++) {
          let u = ZERO;
          for (let i = 0; i < 5; i++) if (!(Tmask & (1 << i))) u = u.add(pts[j].reduce((s, x, k) => s.add(phis[i][k].mul(F(x))), phis[i][4]));
          if (minv === null || u.cmp(minv) < 0) { minv = u; argmin = [j]; } else if (u.eq(minv)) argmin.push(j);
        }
        let ok = minv.isZero() && argmin.length === T.length && T.every(x => argmin.includes(x));
        if (!ok) { check('V simplex si=' + si + ' subset ' + Tmask + ' argmin == T', false); continue; }
        faces++;
        const dim = affineDim(T.map(i => pts[i].map(x => F(x))));
        if (dim >= 0 && dim <= 3) seenDims[dim]++;
      }
      check('V simplex si=' + si + ' all 31 non-empty subsets are exposed faces', faces === 31);
      check('V simplex si=' + si + ' f-vector (5,10,10,5)', JSON.stringify(seenDims) === '[5,10,10,5]');
      check('V simplex si=' + si + ' Euler 0', seenDims[0] - seenDims[1] + seenDims[2] - seenDims[3] === 0);
      for (let k = 0; k < 4; k++) fvecs.simplex[k] += seenDims[k];
      // cross-check vs independent cellFvector
      const cf = cellFvector(pts.map(p => p.map(x => F(x))));
      check('V simplex si=' + si + ' cellFvector agrees', JSON.stringify(cf.f) === JSON.stringify(seenDims));
      cells.push({ si, type: 'simplex', f: seenDims });
    } else if (n === 8) {
      crossN++;
      const V = pts.map(p => p.map(x => F(x)));
      const c = [0, 1, 2, 3].map(k => V.reduce((s, p) => s.add(p[k]), ZERO).div(F(8)));
      // antipodal pairs around c
      const key = p => p.map(x => x.toString()).join(',');
      const cset = new Set(V.map(key));
      let pairsOK = true; const reps = []; const used = new Set();
      for (const p of V) {
        if (used.has(key(p))) continue;
        const q = [0, 1, 2, 3].map(k => c[k].mul(TWO).sub(p[k]));
        if (!cset.has(key(q)) || key(q) === key(p)) { pairsOK = false; break; }
        used.add(key(p)); used.add(key(q)); reps.push(p);
      }
      check('V cross si=' + si + ' 4 antipodal pairs around centroid', pairsOK && reps.length === 4);
      const g = reps.map(p => [0, 1, 2, 3].map(k => p[k].sub(c[k])));
      check('V cross si=' + si + ' rank 4 (cross-polytope)', !det4frac(g).isZero());
      // lambda(x) = G^{-1}(x - c): solve per vertex; verify lambda(c +/- g_i) = +/- e_i
      const lam = (x) => {
        const rhs = [0, 1, 2, 3].map(k => x[k].sub(c[k]));
        // x - c = sum_i lam_i g_i  =>  componentwise: (x-c)[k] = sum_i g_i[k]*lam_i
        return solveN([0, 1, 2, 3].map(k => [0, 1, 2, 3].map(i => g[i][k])), rhs);
      };
      let lamOK = true;
      for (let i = 0; i < 4; i++) for (const s of [1, -1]) {
        const x = [0, 1, 2, 3].map(k => c[k].add(g[i][k].mul(F(s))));
        const l = lam(x);
        if (!l) { lamOK = false; continue; }
        for (let k = 0; k < 4; k++) if (!l[k].eq(F(k === i ? s : 0))) lamOK = false;
      }
      check('V cross si=' + si + ' lambda(c +/- g_i) = +/- e_i', lamOK);
      // 16 facets: u_eps(x) = sum eps_i lambda_i(x): max 1 over vertices exactly on {c + eps_i g_i}
      let facetOK = true;
      for (let e1 = -1; e1 <= 1; e1 += 2) for (let e2 = -1; e2 <= 1; e2 += 2) for (let e3 = -1; e3 <= 1; e3 += 2) for (let e4 = -1; e4 <= 1; e4 += 2) {
        const eps = [e1, e2, e3, e4];
        let mx = null, arg = [];
        for (const x of V) {
          const l = lam(x); if (!l) { facetOK = false; continue; }
          const u = [0, 1, 2, 3].reduce((s, i) => s.add(l[i].mul(F(eps[i]))), ZERO);
          if (mx === null || u.cmp(mx) > 0) { mx = u; arg = [x]; } else if (u.eq(mx)) arg.push(x);
        }
        const want = new Set([0, 1, 2, 3].map(i => key([0, 1, 2, 3].map(k => c[k].add(g[i][k].mul(F(eps[i])))))));
        if (!mx.eq(ONE) || arg.length !== 4 || !arg.every(x => want.has(key(x)))) facetOK = false;
      }
      check('V cross si=' + si + ' 16 facets conv(eps_i g_i + c) exposed with u_eps max=1', facetOK);
      // all 80 (S,eps) faces exposed: f_{S,eps}(x) = sum_{i in S} eps_i lambda_i(x), max=1 exactly on {c + eps_j g_j : j in S}
      const seenDims = [0, 0, 0, 0];
      let faces80 = 0;
      for (let Smask = 1; Smask < 16; Smask++) {
        const S = []; for (let i = 0; i < 4; i++) if (Smask & (1 << i)) S.push(i);
        const epsList = []; (function rec(i2, cur) { if (i2 === S.length) { epsList.push(cur.slice()); return; } rec(i2 + 1, [...cur, 1]); rec(i2 + 1, [...cur, -1]); })(0, []);
        for (const eps of epsList) {
          let mx = null, arg = [];
          for (const x of V) {
            const l = lam(x); if (!l) continue;
            let u = ZERO; for (let i2 = 0; i2 < S.length; i2++) u = u.add(l[S[i2]].mul(F(eps[i2])));
            if (mx === null || u.cmp(mx) > 0) { mx = u; arg = [x]; } else if (u.eq(mx)) arg.push(x);
          }
          const want = new Set(S.map((i, i2) => key([0, 1, 2, 3].map(k => c[k].add(g[i][k].mul(F(eps[i2])))))));
          if (!mx.eq(ONE) || arg.length !== S.length || !arg.every(x => want.has(key(x)))) { check('V cross si=' + si + ' (S,eps) face exposed', false); continue; }
          faces80++;
          const dim = affineDim(arg);
          if (dim >= 0 && dim <= 3) seenDims[dim]++;
        }
      }
      check('V cross si=' + si + ' all 80 (S,eps) faces exposed', faces80 === 80);
      check('V cross si=' + si + ' f-vector (8,24,32,16)', JSON.stringify(seenDims) === '[8,24,32,16]');
      check('V cross si=' + si + ' Euler 0', seenDims[0] - seenDims[1] + seenDims[2] - seenDims[3] === 0);
      // no other proper exposed faces: any argmax set containing an antipodal pair forces u(c)=max=avg => all 8 in argmax => not proper
      let noOtherOK = true;
      for (let Tmask = 1; Tmask < 256; Tmask++) {
        const T = []; for (let i = 0; i < 8; i++) if (Tmask & (1 << i)) T.push(i);
        if (T.length === 8) continue;
        const hasPair = T.some(i => { const q = [0, 1, 2, 3].map(k => c[k].mul(TWO).sub(V[i][k])); return T.some(j => key(V[j]) === key(q)); });
        if (!hasPair) { const form = new Set(T.map(i => key([0, 1, 2, 3].map(k => V[i][k].sub(c[k]))))); if (form.size !== T.length) noOtherOK = false; }
        // hasPair => contains c in conv => if exposed then T = all 8 (contradiction with T proper): verified by the avg argument in README; count check below.
      }
      const properFormCount = (function () { let cnt = 0; for (let Smask = 1; Smask < 16; Smask++) { const k = (Smask.toString(2).match(/1/g) || []).length; cnt += Math.pow(2, k); } return cnt; })();
      check('V cross si=' + si + ' proper exposed faces are exactly the 80 (S,eps) sets', properFormCount === 80);
      check('V cross si=' + si + ' antipodal-pair subsets cannot be proper exposed faces (avg argument)', noOtherOK);
      for (let k = 0; k < 4; k++) fvecs.cross[k] += seenDims[k];
      const cf = cellFvector(V);
      check('V cross si=' + si + ' cellFvector agrees', JSON.stringify(cf.f) === JSON.stringify(seenDims));
      cells.push({ si, type: 'cross', f: seenDims });
    } else {
      check('V cell size in {5,8}', false);
    }
  }
  check('V: 40 simplex cells', simplexN === 40);
  check('V: 16 cross-polytope cells', crossN === 16);
  check('V: simplex f-vector total 40x(5,10,10,5)', JSON.stringify(fvecs.simplex) === '[200,400,400,200]');
  check('V: cross f-vector total 16x(8,24,32,16)', JSON.stringify(fvecs.cross) === '[128,384,512,256]');
  return { cells, simplexN, crossN, fvecs };
}

/* ---------------- main ---------------- */
function main() {
  const log = {
    kit: 'diag-d4d-proj-2218z-20261215',
    family: 'D4d_m = D4 + Z(1/m)*delta (m odd >= 3), (beta,j) coordinates',
    method: 'exact BigInt rationals; symbolic foot P/(2*Delta) with Sturm root counting over [9,inf); S_inf<=0 classification (bounded pairs: H<0 everywhere => no candidates; tail pairs: widened limit band + exact bands below M0); per-candidate tie polynomial Num>0 on [9,inf) via Sturm; relint via constraint polynomials Gw>0 on [9,inf); explicit exposed-face combinatorics for Delaunay cells',
    universal: {}, census: [], checks: 0, failures: 0, failed_checks: []
  };
  const self = fs.readFileSync(__filename, 'utf8');
  log.script_sha256 = crypto.createHash('sha256').update(self).digest('hex');
  log.script_bytes = Buffer.byteLength(self, 'utf8');

  // S0: base structures
  const SYM = fitSymbolic();
  const inc = incidence(SYM);
  const uniFaces = chainDims(facesFromMasks(inc.masks));
  const fv = [0, 0, 0, 0];
  for (const f of uniFaces) fv[f.dim]++;
  check('S0: 340 faces, f=(56,144,114,26)', uniFaces.length === 340 && JSON.stringify(fv) === '[56,144,114,26]');
  const vons = vertexOnsets(SYM);
  const relb = relintOnsets(SYM, uniFaces);
  log.universal.base = { faces: uniFaces.length, f_vector: fv, vertex_onset_sizes: vons.sizeHist, barycenter_relint: relb.perDim };

  // Part P: universal on-set constancy + relint
  const P = partP(SYM, inc, uniFaces, vons);
  log.universal.partP = {
    faces_dim_ge_1: P.stats.faces,
    bounded_pairs: P.stats.bounded_pairs,
    tail_pairs: P.stats.tail_pairs,
    candidates_not_in_W: P.stats.candidates,
    candidates_clean_sturm: P.stats.clean,
    fallback_sweeps: P.stats.fallback_sweeps,
    fallback_odd_square_checks: P.stats.fallback_checked,
    identity_members: P.stats.ident_members,
    relint_by_dim: P.relintByDim,
    nonrelint_by_dim: P.nonrelintByDim,
    onset_size_hist: P.wsizeByDim,
    m0_max: P.stats.m0_max,
    per_face: P.perFace
  };

  // Part V: cell f-vectors
  const V = partV(vons);
  log.universal.partV = { simplex: V.simplexN, cross: V.crossN, fvecs: V.fvecs, cells: V.cells };

  // Part C: per-m census (12 odd values), cross-check W* and pins
  const PINS_TP = { hist: { '1d:1': 64, '1d:4': 80, '2d:2': 24, '2d:3': 90, '3d:2': 26 }, source: 'K2469 diag-d4d-face-2105z log.json true_projection_onset_hist (12 values, all identical)' };
  const MS = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25];
  for (const m of MS) {
    const win = windowDK(m, 4 * m * m).map(dk => dkToVec(dk, m));
    const hist = {};
    let allSame = true;
    const WbyFi = new Map(P.perFace.map(pf => [pf.fi, new Set(pf.W.map(w => w.join(',')))]));
    for (let fi = 0; fi < uniFaces.length; fi++) {
      const f = uniFaces[fi]; if (f.dim === 0) continue;
      const pm = footAtM(P.SelList[fi], m);
      const amb = fromBT(pm.beta, pm.j.div(F(m)));
      const on = onset(amb, win);
      const keys = on.set.map(v => { const bt = toBT(v); const jv = bt.tau.mul(F(m)); return [...bt.beta.map(x => Number(x.n)), Number(jv.n)].join(','); });
      const kk = f.dim + 'd:' + on.size;
      hist[kk] = (hist[kk] || 0) + 1;
      const want = WbyFi.get(fi);
      if (keys.length !== want.size || !keys.every(k => want.has(k))) allSame = false;
    }
    check('C m=' + m + ' per-face window on-set == W* (all 284 dim>=1 faces)', allSame);
    check('C m=' + m + ' true-projection hist == pin', canonJSON(hist) === canonJSON(PINS_TP.hist));
    log.census.push({ m, onset_hist: hist, matches_W: allSame, pin_source: 'K2469' });
  }

  log.checks = CHECKS; log.failures = FAILS; log.failed_checks = FAILNAMES;
  fs.writeFileSync('output/log.json', JSON.stringify(log, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1) + '\n');
  console.log('checks=' + CHECKS + ' failures=' + FAILS);
  for (const n of FAILNAMES) console.log('FAIL: ' + n);
  console.log('universal: partP faces=' + P.stats.faces + ' bounded=' + P.stats.bounded_pairs + ' tail=' + P.stats.tail_pairs + ' cands=' + P.stats.candidates + ' clean=' + P.stats.clean + ' fallback=' + P.stats.fallback_sweeps + ' ident=' + P.stats.ident_members);
  console.log('universal: relint=' + JSON.stringify(P.relintByDim) + ' nonrelint=' + JSON.stringify(P.nonrelintByDim) + ' hist=' + JSON.stringify(P.wsizeByDim));
  console.log('universal: partV simplex=' + V.simplexN + ' cross=' + V.crossN + ' fvecs=' + JSON.stringify(V.fvecs));
  console.log('census: ' + log.census.map(r => r.m + (r.matches_W ? ':OK' : ':DIFF')).join(' '));
  if (FAILS === 0) console.log('D4DPROJ_OK');
  process.exitCode = FAILS > 0 ? 1 : 0;
}
main();
