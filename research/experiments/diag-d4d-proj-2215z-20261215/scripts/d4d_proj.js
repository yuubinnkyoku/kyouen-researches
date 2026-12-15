#!/usr/bin/env node
/*
 * D4D-PROJ: D4d_m (m odd >= 3) — universal true-projection statistic (K2469 next-task (a))
 * and explicit combinatorial proof of the Delaunay cell f-vectors (K2469 next-task (c)).
 * (K item: provisional, renumbered in-flight)
 *
 * Family: D4d_m = D4 + Z*(1/m)*delta, m odd >= 3.  Coordinates (beta, j):
 *   beta_k = x.B_k (k=1..3), tau = x.U4, j = tau*m, u = 1/m^2, M = m^2.
 *   Lattice membership (K2423): x in D4d_m <=> beta in Z^3, j in Z, j = b1+b2+b3 (mod 2).
 *   Metric: |x|^2 = |beta|^2 + j^2/M.
 *   26 relevant patterns: T:(0,0,0;c=+-2) x2, E:(s;0) one zero x12, S:(+-e_i;+-1) x12.
 *   Constraint of pattern p=(b,c) at x=(beta,j): b.beta + c*j/M <= |b|^2/2 + c^2/(2M).
 *   56 closed-form vertices (K2415/K2423): beta = b0 + b1c/M, j = kappa (K2469 SYM).
 *
 * NEW universal theorems proved here (all odd m >= 3):
 *  P1 (true projection, K2469(a)): for every face F of V_m with dim >= 1 (284 faces),
 *     the foot of 0 on aff(F) is the exact rational function foot(M) = (Nbeta/(M*D), Nj/D)
 *     of M = m^2 (normal equations solved by Cramer over Frac[M]; the basis is chosen by
 *     the numeric ambient rank at the test instance m=3 — the symbolic (b0,b1c,kappa)
 *     rank can exceed dim, e.g. rank 3 on the 90 quadrilaterals — and independence at
 *     every odd m is exact because D = det(Gtil) >= 0 by the sum-of-squares identity
 *     x^T Gtil x = |M*B0x+B1x|^2 + M|Kx|^2 and D has no integer root that is an odd
 *     square >= 9 — rational root theorem, exact).
 *     For each of the 26 patterns the violation at the foot is the polynomial
 *     V_p(M) = 2*b.Nbeta + 2*c*Nj - D*(M|b|^2 + c^2) (degree <= 8), and V_p === 0
 *     <=> p is tight at the foot for ALL odd m; T_F = mask(F) EXACTLY on all 284
 *     faces (686 identically-tight incidences, 0 extras).
 *     THEOREM (universal true-projection on-set): for every odd m >= 3 the on-set of
 *     the foot is the SAME integer (b, j') tuple set W_F (read off exactly at m=3):
 *       (0) vertex norm: 4M^2|v|^2 <= 3M^2+M for all 56 symbolic vertices (degree
 *           <= 1, the 16 t1/t2 vertices identically tight), so the foot satisfies
 *           |x*| <= rho < 1 and |beta*_k| < 1 at every odd m;
 *       (1) |j*| <= J0 = 2 at every odd m (Nj <= J0*D and -Nj <= J0*D);
 *       (2) beta-nearest reference: some r = (b, j) in W_F with |j| <= 2 has
 *           delta'(b, b') = |beta*-b|^2 - |beta*-b'|^2 <= 0 for all 26 grid b' != b
 *           at every odd m (M*D*delta' = M*D*(|b|^2-|b'|^2) - 2*Nbeta.(b-b')); the
 *           ambient-first member fails on 99/284 faces, so r is selected per face;
 *       (3) containment: any lattice point at least as close to x* as r has |b'| <= 1
 *           (else |x*-w'|^2 >= (2-|beta*_k|)^2 > 1 > rho^2 >= |x*|^2 >= d*^2) and
 *           |j'| <= |j*| + s <= 2*J0+2 = 6 with s^2 = (j*-j)^2 + M*delta' — the
 *           argmin set lies in the grid |b'| <= 1, |j'| <= 6 at every odd m;
 *       (4) pair polynomials: every non-W_F grid point is strictly farther than r at
 *           every odd m, and all W_F members tie identically; hence on-set = W_F.
 *     Classification (universal): 80 edges / 90 quads / 26 facets: W_F = S(F) =
 *     {0} u always(F), foot in relint(F) (T_F = mask(F), all other V_p < 0 at every
 *     odd m); 64 edges: W_F = {w}, w a non-zero pattern (16 T-type, 48 S-type), foot
 *     strictly outside V; 24 triangles: W_F = {w, w+(0,0,0,+-2)}, b a unit vector,
 *     both members S-patterns, foot strictly outside V on the w--w' bisector facet.
 *     Histogram {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26} for ALL odd m >= 3.
 *     This CORRECTS the earlier draft design (G_min within V, on-set = S(G_min),
 *     "64 edges on-set {0}", "24 triangles {0, w_H}"): e.g. the foot of edge (0,16)
 *     lies on the T_F hyperplanes but strictly outside V, in the interior of the
 *     cell of the non-zero lattice point (0,0,0,2); the on-set is the argmin over
 *     the WHOLE lattice, not the relint always-set of a minimal face.
 *     Cross-checks: foot(M) evaluated at m in {3,25} == per-m least-squares foot; direct
 *     window on-sets of the feet == W_F at m in {3,25}.
 *  V1 (cell combinatorics, K2469(c)): explicit exposed-face proofs for both Delaunay cell
 *     types on the M-independent integer (b,j') data of the vertex on-sets:
 *     5-point cells (40): affine rank 5 + barycentric functionals lambda_i (exact 5x5
 *     solve) expose every nonempty subset (phi_S = sum_{i not in S} lambda_i is 0 exactly
 *     on S), so the face lattice is all 31 subsets, f = (5,10,10,5);
 *     8-point cells (16): centroid + 4 antipodal pairs + rank 4, dual basis g*_i (exact
 *     4x4 solve), each of the 80 sign vectors eps exposes F_eps = {c+eps_i g_i: eps_i != 0}
 *     via phi_eps = sum eps_i g*_i (value |eps|_1 exactly on F_eps); completeness by
 *     independent facet enumeration (16 facets == the full-sign faces) and full lattice
 *     from facet masks == exactly the 80 eps-faces, f = (8,24,32,16).
 *  Re-derived with pins (regression vs K2469/K2423 published values): SYM fit, incidence
 *     A/B lemma (B <= 2), universal face lattice (56,144,114,26), vertex on-sets {5:40,8:16},
 *     relint spectrum {1,2,3,4,5,8}, per-m census at m in {3,25} (rho^2, secondary norm,
 *     f-vector, face vertex sets, K2415-convention mixed face hist with fallback, cells).
 *  New small lemma: no two of the 56 symbolic vertices coincide at any odd m >= 3
 *     (pairwise beta-coincidence forces M = -(b1c-b1c')/(b0-b0'), never an odd square >= 9).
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

/* ---------------- published pins (embedded) ---------------- */
const PINS = {
  m3: {
    rho2: '7/9', secondary_norm2: '19/27', f_vector: [56, 144, 114, 26],
    onset: { '5': 40, '8': 16 }, cells: { '5:5,10,10,5': 40, '8:8,24,32,16': 16 },
    face_hist_mixed: { '1d:1': 64, '1d:4': 80, '2d:2': 24, '2d:5': 54, '2d:8': 36, '3d:5': 14, '3d:8': 12 },
    source: 'K2415 published census (via K2469 pins.json)'
  },
  m25: {
    rho2: '469/625', secondary_norm2: '292657/390625', f_vector: [56, 144, 114, 26],
    onset: { '5': 40, '8': 16 }, cells: { '5:5,10,10,5': 40, '8:8,24,32,16': 16 },
    face_hist_mixed: { '1d:1': 64, '1d:4': 80, '2d:2': 24, '2d:5': 54, '2d:8': 36, '3d:5': 14, '3d:8': 12 },
    source: 'K2423 census (via K2469 pins.json)'
  },
  true_hist: { '1d:1': 64, '1d:4': 80, '2d:2': 24, '2d:3': 90, '3d:2': 26 },
  relint_per_dim: { '0:5': 40, '0:8': 16, '1:4': 144, '2:3': 114, '3:2': 26 },
  relint_spectrum: [1, 2, 3, 4, 5, 8]
};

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

/* ---------------- symbolic fit: beta = b0 + b1c/M, j = kappa ---------------- */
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
  check('SYM fit: beta affine in 1/M on m=3..25 (56x3x12)', ok);
  check('SYM fit: j = kappa constant on m=3..25 (56x12)', kappaOk);
  let b0Ok = true, kapOk = true;
  for (const s of SYM) {
    const mag = s.b0.map(x => x.abs());
    if (!(mag[0].eq(HALF) && mag[1].eq(HALF) && mag[2].eq(HALF))) b0Ok = false;
    if (!(s.kappa.isZero() || s.kappa.abs().eq(HALF) || s.kappa.abs().eq(ONE))) kapOk = false;
    for (let k = 0; k < 3; k++) if (s.b1c[k].abs().cmp(ONE) > 0) kapOk = false;
  }
  check('SYM structure: |b0_i|=1/2, |b1c_i|<=1, kappa in {0,+-1/2,+-1}', b0Ok && kapOk);
  const counts = { t1: 0, t2: 0, t3: 0, t4: 0, t5: 0 };
  for (const s of SYM) counts[s.typ]++;
  check('SYM counts 8+8+8+8+24 = 56', counts.t1 === 8 && counts.t2 === 8 && counts.t3 === 8 && counts.t4 === 8 && counts.t5 === 24);
  // NEW pairwise-distinctness lemma: no two symbolic vertices coincide at any odd m >= 3.
  // beta_k coincidence forces (b0-b0')*M + (b1c-b1c') = 0; with kappa equal, M* = -(b1c-b1c')/(b0-b0').
  let coincidences = 0;
  for (let i = 0; i < 56; i++) for (let j = i + 1; j < 56; j++) {
    if (!SYM[i].kappa.eq(SYM[j].kappa)) continue;
    let mStar = null, possible = true;
    for (let k = 0; k < 3; k++) {
      const a = SYM[i].b0[k].sub(SYM[j].b0[k]);
      const b = SYM[i].b1c[k].sub(SYM[j].b1c[k]);
      if (a.isZero() && b.isZero()) continue;
      if (a.isZero() || b.isZero()) { possible = false; break; }
      const Mst = b.div(a.neg());
      if (mStar === null) mStar = Mst; else if (!mStar.eq(Mst)) { possible = false; break; }
    }
    if (possible && mStar !== null) {
      const m = oddSqrtAtLeast3(mStar);
      if (m !== null) coincidences++;
    }
  }
  check('SYM pairwise distinct at every odd m >= 3 (no coincident vertices)', coincidences === 0);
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
function affineHullCenter(pts) { // K2423/K2415 convention: falls back to pts[0] on singular Gram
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

/* ---------------- U2: incidence (A*M+B tie analysis) ---------------- */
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

/* ---------------- U3: vertex on-sets (all lattice points) ---------------- */
function vertexOnsets(SYM) {
  const JP = []; for (let j = -8; j <= 8; j++) JP.push(j);
  const out = [];
  const exceptions = [];
  let maxB = ZERO;
  let bIntOK = true, jRangeOK = true;
  for (const s of SYM) {
    const always = [];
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
  return { out, sizeHist, exceptions, maxB: maxB.toString() };
}

/* ---------------- U4: face relint on-sets (barycenters) ---------------- */
function relintOnsets(SYM, faces) {
  const JP = []; for (let j = -8; j <= 8; j++) JP.push(j);
  const exceptions = [];
  const perFace = [];
  let maxB = ZERO;
  let aNonposOK = true;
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
  const spectrum = new Set([1]);
  for (const pf of perFace) {
    const key = pf.f.dim + ':' + pf.size;
    perDim[key] = (perDim[key] || 0) + 1;
    spectrum.add(pf.size);
  }
  const spec = [...spectrum].sort((a, b) => a - b);
  check('U4 relint spectrum == {1,2,3,4,5,8}', JSON.stringify(spec) === '[1,2,3,4,5,8]');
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

/* ---------------- Frac polynomials in M (= m^2) ---------------- */
function pTrim(a) { let n = a.length; while (n > 0 && a[n - 1].isZero()) n--; return a.slice(0, n); }
function pIsZ(a) { return a.length === 0; }
function pConst(c) { return pTrim([c]); }
function pMonomial(c, k) { const r = new Array(k + 1).fill(ZERO); r[k] = c; return pTrim(r); }
function pAdd(a, b) { const n = Math.max(a.length, b.length); const r = []; for (let i = 0; i < n; i++) r.push((a[i] || ZERO).add(b[i] || ZERO)); return pTrim(r); }
function pSub(a, b) { const n = Math.max(a.length, b.length); const r = []; for (let i = 0; i < n; i++) r.push((a[i] || ZERO).sub(b[i] || ZERO)); return pTrim(r); }
function pMul(a, b) { if (!a.length || !b.length) return []; const r = new Array(a.length + b.length - 1).fill(null); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) { const t = a[i].mul(b[j]); r[i + j] = r[i + j] === null ? t : r[i + j].add(t); } return pTrim(r); }
function pMulF(a, s) { return pTrim(a.map(x => x.mul(s))); }
function pEval(a, M) { let r = ZERO; for (let i = a.length - 1; i >= 0; i--) r = r.mul(M).add(a[i]); return r; }
function pDeg(a) { return a.length - 1; }
function pDet1(m) { return m[0][0].slice(); }
function pDet2(m) { return pSub(pMul(m[0][0], m[1][1]), pMul(m[0][1], m[1][0])); }
function pDet3(m) {
  return pTrim(pAdd(pSub(pMul(m[0][0], pSub(pMul(m[1][1], m[2][2]), pMul(m[1][2], m[2][1]))),
    pMul(m[0][1], pSub(pMul(m[1][0], m[2][2]), pMul(m[1][2], m[2][0])))),
    pMul(m[0][2], pSub(pMul(m[1][0], m[2][1]), pMul(m[1][1], m[2][0])))));
}
function pDet(m) { if (m.length === 1) return pDet1(m); if (m.length === 2) return pDet2(m); if (m.length === 3) return pDet3(m); throw new Error('pDet size ' + m.length); }
function pDetCol(m, col, repl) { return pDet(m.map((row, i) => row.map((x, j) => j === col ? repl[i].slice() : x))); }

/* ---------------- exact root / sign analysis over odd squares M = m^2 >= 9 ---------------- */
function fracFloor(f) { return f.n >= 0n ? f.n / f.d : -((-f.n + f.d - 1n) / f.d); }
/* integer roots of a Frac poly that are odd squares >= 9 (exceptional m), via the
 * rational root theorem on the denominator-cleared integer core (powers of M stripped). */
function oddSquareRoots(a) {
  if (pIsZ(a)) return { identicallyZero: true, intRoots: 0, oddSquares: [] };
  let L = 1n;
  for (const c of a) L = L * c.d / bgcd(L, c.d);
  const ints = a.map(c => c.n * (L / c.d));
  let s = 0; while (s < ints.length && ints[s] === 0n) s++;
  const core = ints.slice(s);
  if (core.length <= 1) return { identicallyZero: false, intRoots: 0, oddSquares: [] };
  const a0 = core[0] < 0n ? -core[0] : core[0];
  if (a0 > 1000000000000n) throw new Error('oddSquareRoots: |a0| too large ' + a0);
  const roots = new Set();
  const lim = isqrtBig(a0);
  for (let i = 1n; i <= lim; i++) {
    if (a0 % i !== 0n) continue;
    for (const r of [i, a0 / i]) {
      for (const sg of [1n, -1n]) {
        const cand = r * sg;
        let v = 0n; for (let k = core.length - 1; k >= 0; k--) v = v * cand + core[k];
        if (v === 0n) roots.add(cand.toString());
      }
    }
  }
  const oddSq = [];
  for (const k of roots) { const m = oddSqrtAtLeast3(new Frac(BigInt(k))); if (m !== null) oddSq.push(m); }
  return { identicallyZero: false, intRoots: roots.size, oddSquares: oddSq.sort((x, y) => x - y) };
}
/* claim: a(m^2) < 0 for every odd m >= 3, where a is not identically zero and has no
 * odd-square root (so it suffices to prove <= 0).  Leading-coefficient dominance for
 * M >= M0, exact evaluation below. */
function signNegativeAtOddSquares(a) {
  if (pIsZ(a)) return { ok: true, identicallyZero: true, M0: '0', checked: 0 };
  const d = pDeg(a); const lead = a[d];
  if (d === 0) return lead.isNeg() ? { ok: true, M0: '0', checked: 0 } : { ok: false, M0: '0', checked: 0 };
  if (lead.isPos()) return { ok: false, M0: 'inf', checked: 0 };
  let cmax = ZERO; for (const c of a) if (c.abs().cmp(cmax) > 0) cmax = c.abs();
  const bound = cmax.mul(F(d)).div(lead.abs());
  const M0 = fracFloor(bound) + 1n;
  let checked = 0;
  for (let m = 3; ; m += 2) {
    const M = BigInt(m * m);
    if (M >= M0) break;
    checked++;
    const v = pEval(a, new Frac(M));
    if (!v.isNeg()) return { ok: false, M0: M0.toString(), checked, m };
  }
  return { ok: true, M0: M0.toString(), checked };
}

/* ---------------- Part P: foot of 0 on aff(F) as rational functions of M ---------------- */
function mkRankTracker() {
  const ech = [];
  const reduce = row => {
    let v = row.slice();
    for (const e of ech) {
      const pi = e.findIndex(x => !x.isZero());
      if (pi < 0 || v[pi].isZero()) continue;
      const f = v[pi].div(e[pi]);
      v = v.map((x, i) => x.sub(f.mul(e[i])));
    }
    return v;
  };
  return {
    test(row) { return reduce(row).some(x => !x.isZero()); },
    add(row) { const v = reduce(row); if (v.some(x => !x.isZero())) { ech.push(v); return true; } return false; }
  };
}
/* foot of 0 on aff(F): normal equations on a basis of the ambient span.
 * Vertices: v = (b0 + b1c/M, kappa) in (beta, j) coordinates, metric |x|^2 = |beta|^2 + j^2/M.
 * BASIS SELECTION: the (b0,b1c,kappa) rows of a face can have rank > dim (e.g. the 90
 * quadrilateral 2-faces have symbolic rank 3, facets rank 4) because the ambient affine
 * dependence at fixed m is m-dependent; so the basis is selected by the NUMERIC ambient
 * rank at the test instance m=3 (row = (db0 + db1c/9, dkap)), which equals the face
 * dimension, and independence at EVERY odd m >= 3 is then guaranteed exactly by the
 * denominator check (D has no odd-square root; D(9) != 0 is itself an odd-square check).
 * Gtil_ij = M^2*<d_i,d_j> = M^2*(db0_i.db0_j) + M*(db0_i.db1_j + db1_i.db0_j + dk_i.dk_j) + (db1_i.db1_j)
 * rhs_i    = M^2*<d_i,v0>  = M^2*(db0_i.b0_0) + M*(db0_i.b1c_0 + db1_i.b0_0 + dk_i.k0) + (db1_i.b1c_0)
 * t = -adj(Gtil)*rhs/det(Gtil);  foot = v0 + sum t_i d_i:
 *   beta_foot = Nbeta/(M*D), Nbeta_k = M*D*b0_0[k] + D*b1c_0[k] + sum_i P_i*(M*db0_i[k] + db1_i[k])
 *   j_foot    = Nj/D,        Nj     = D*k0 + sum_i P_i*dk_i                          */
function footRational(SYM, vs) {
  const v0 = SYM[vs[0]];
  const tr = mkRankTracker();
  const db0 = [], db1 = [], dkap = [];
  let totalIndep = 0;
  for (let t = 1; t < vs.length; t++) {
    const s = SYM[vs[t]];
    const r0 = [0, 1, 2].map(k => s.b0[k].sub(v0.b0[k]));
    const r1 = [0, 1, 2].map(k => s.b1c[k].sub(v0.b1c[k]));
    const rk = s.kappa.sub(v0.kappa);
    const row = [r0[0].add(r1[0].div(F(9))), r0[1].add(r1[1].div(F(9))), r0[2].add(r1[2].div(F(9))), rk];
    if (tr.test(row)) {
      totalIndep++;
      if (db0.length < 4) { tr.add(row); db0.push(r0); db1.push(r1); dkap.push(rk); }
    }
  }
  const d = db0.length;
  const G = [], rhs = [];
  for (let i = 0; i < d; i++) {
    const row = [];
    for (let j = 0; j < d; j++) {
      const c2 = vdot(db0[i], db0[j]);
      const c1 = vdot(db0[i], db1[j]).add(vdot(db1[i], db0[j])).add(dkap[i].mul(dkap[j]));
      const c0 = vdot(db1[i], db1[j]);
      row.push(pAdd(pAdd(pMonomial(c2, 2), pMonomial(c1, 1)), pConst(c0)));
    }
    G.push(row);
    const r2 = vdot(db0[i], v0.b0);
    const r1 = vdot(db0[i], v0.b1c).add(vdot(db1[i], v0.b0)).add(dkap[i].mul(v0.kappa));
    const r0 = vdot(db1[i], v0.b1c);
    rhs.push(pAdd(pAdd(pMonomial(r2, 2), pMonomial(r1, 1)), pConst(r0)));
  }
  const D = pDet(G);
  /* normal equations: G t = -rhs, so t_i = -(adj G * rhs)_i / D = -P_i/D with
   * P_i = det(G with column i replaced by rhs); we fold the minus into P. */
  const P = []; for (let i = 0; i < d; i++) P.push(pMulF(pDetCol(G, i, rhs), F(-1)));
  const Nbeta = [0, 1, 2].map(k => {
    let acc = pAdd(pMul(pMonomial(ONE, 1), pMulF(D, v0.b0[k])), pMulF(D, v0.b1c[k]));
    for (let i = 0; i < d; i++) acc = pAdd(acc, pAdd(pMul(pMonomial(ONE, 1), pMulF(P[i], db0[i][k])), pMulF(P[i], db1[i][k])));
    return acc;
  });
  let Nj = pMulF(D, v0.kappa);
  for (let i = 0; i < d; i++) Nj = pAdd(Nj, pMulF(P[i], dkap[i]));
  // orthogonality: <foot, d_i> * M^2 * D = M*(Nbeta.db0_i) + (Nbeta.db1_i) + M*(Nj*dk_i) === 0
  const orth = [];
  for (let i = 0; i < d; i++) {
    let o = pMul(pMonomial(ONE, 1), pMulF(pAdd(pMulF(Nbeta[0], db0[i][0]), pAdd(pMulF(Nbeta[1], db0[i][1]), pMulF(Nbeta[2], db0[i][2]))), ONE));
    o = pAdd(o, pAdd(pMulF(Nbeta[0], db1[i][0]), pAdd(pMulF(Nbeta[1], db1[i][1]), pMulF(Nbeta[2], db1[i][2]))));
    o = pAdd(o, pMul(pMonomial(ONE, 1), pMulF(Nj, dkap[i])));
    orth.push(o);
  }
  return { D, Nbeta, Nj, orth, d, totalIndep, db0, db1, dkap, v0, vs };
}
/* violation polynomial of pattern p at the foot, scaled by 2*M*D (> 0 for M >= 9):
 * V_p = 2*b.Nbeta + 2*c*Nj - D*(M*|b|^2 + c^2) */
function violationPoly(fr, p) {
  let acc = pMulF(fr.Nbeta[0], F(2 * p.b[0]));
  for (let k = 1; k < 3; k++) acc = pAdd(acc, pMulF(fr.Nbeta[k], F(2 * p.b[k])));
  acc = pAdd(acc, pMulF(fr.Nj, F(2 * p.c)));
  const q = pAdd(pMul(pMonomial(ONE, 1), pMulF(fr.D, F(p.b[0] * p.b[0] + p.b[1] * p.b[1] + p.b[2] * p.b[2]))), pMulF(fr.D, F(p.c * p.c)));
  return pSub(acc, q);
}
/* evaluate the rational foot at a concrete odd m */
function footAtM(fr, m) {
  const M = F(m * m);
  const Dv = pEval(fr.D, M);
  if (Dv.isZero()) return null;
  const beta = fr.Nbeta.map(N => pEval(N, M).div(M.mul(Dv)));
  const j = pEval(fr.Nj, M).div(Dv);
  return { beta, j };
}

/* ---------------- Part P main analysis ---------------- */
/* sign analysis: a(m^2) <= 0 for every odd m >= 3 (equality allowed) */
function signNonPositiveAtOddSquares(a) {
  if (pIsZ(a)) return { ok: true, identicallyZero: true, M0: '0', checked: 0 };
  const d = pDeg(a); const lead = a[d];
  if (d === 0) return lead.isPos() ? { ok: false, M0: '0', checked: 0 } : { ok: true, M0: '0', checked: 0 };
  if (lead.isPos()) return { ok: false, M0: 'inf', checked: 0 };
  let cmax = ZERO; for (const c of a) if (c.abs().cmp(cmax) > 0) cmax = c.abs();
  const bound = cmax.mul(F(d)).div(lead.abs());
  const M0 = fracFloor(bound) + 1n;
  let checked = 0;
  for (let m = 3; ; m += 2) {
    const M = BigInt(m * m);
    if (M >= M0) break;
    checked++;
    const v = pEval(a, new Frac(M));
    if (v.isPos()) return { ok: false, M0: M0.toString(), checked, m };
  }
  return { ok: true, M0: M0.toString(), checked };
}
/* pair comparison |x*-w|^2 - |x*-w'|^2 scaled by M*D (> 0 at every odd m):
 * pair = M*D*(|b|^2-|b'|^2) + D*(j^2-j'^2) - 2*Nbeta.(b-b') - 2*Nj*(j-j') */
function pairPoly(fr, w, wp) {
  const db2 = (w[0] * w[0] + w[1] * w[1] + w[2] * w[2]) - (wp[0] * wp[0] + wp[1] * wp[1] + wp[2] * wp[2]);
  const dj2 = w[3] * w[3] - wp[3] * wp[3];
  let acc = pMul(pMonomial(ONE, 1), pMulF(fr.D, F(db2)));
  acc = pAdd(acc, pMulF(fr.D, F(dj2)));
  acc = pAdd(acc, pMulF(pAdd(pAdd(pMulF(fr.Nbeta[0], F(w[0] - wp[0])), pMulF(fr.Nbeta[1], F(w[1] - wp[1]))), pMulF(fr.Nbeta[2], F(w[2] - wp[2]))), F(-2)));
  acc = pAdd(acc, pMulF(fr.Nj, F(-2 * (w[3] - wp[3]))));
  return acc;
}
function tupleKey(t) { return t.join(','); }
function tupleSort(W) { return W.slice().sort((p, q) => (p[0] - q[0]) || (p[1] - q[1]) || (p[2] - q[2]) || (p[3] - q[3])); }
function tupleEq(A, B) { const a = tupleSort(A).map(tupleKey), b = tupleSort(B).map(tupleKey); return a.length === b.length && a.every((k, i) => k === b[i]); }

function partP(SYM, masks, faces, rel) {
  const relintByKey = new Map(rel.perFace.map(pf => [pf.f.vs.join(','), pf]));
  const win3frac = windowDK(3, 36).map(dk => dkToVec(dk, 3));
  const J0 = 2; // proven per face below: |j*| <= J0 at EVERY odd m
  const R = 2 * J0 + 2; // universal candidate-grid radius in j' (containment proof)
  const records = [];
  let identTight = 0, tightExtra = 0;
  let maxM0 = 0n, maxChecked = 0;
  let refNonFirst = 0, outsideV = 0, insideV = 0;
  /* vertex-norm bound: 4M^2|v|^2 <= 3M^2+M at every odd m for each of the 56 symbolic
   * vertices, i.e. |v|^2 <= rho^2 = 3/4 + 1/(4M) < 1 (the published K2415/K2423 rho^2).
   * The M^2 coefficient 4|b0|^2-3 vanishes identically (|b0_i| = 1/2), so every
   * polynomial has degree <= 1; the 16 t1/t2 vertices are identically zero (iso-max).
   * Consequence used in the containment proof: the foot x* of 0 on aff(F) satisfies
   * |x*| <= rho < 1 at every odd m (x* is the closest point of aff(F) to 0, and every
   * vertex of F lies in aff(F)), hence |beta*_k| <= |x*| < 1. */
  let vnOK = true, vnDegOK = true, vnZero = 0;
  for (const s of SYM) {
    const c2 = vnorm2(s.b0).mul(F(4)).sub(F(3));
    if (!c2.isZero()) vnDegOK = false;
    const c1 = vdot(s.b0, s.b1c).mul(F(8)).add(s.kappa.mul(s.kappa).mul(F(4)).sub(ONE));
    const c0 = vnorm2(s.b1c).mul(F(4));
    const poly = pAdd(pMonomial(c2, 2), pAdd(pMonomial(c1, 1), pConst(c0)));
    const sg = signNonPositiveAtOddSquares(poly);
    if (!sg.ok) vnOK = false;
    if (pIsZ(poly)) vnZero++;
    const M0v = BigInt(sg.M0 === 'inf' ? '999999999999' : sg.M0);
    if (M0v > maxM0) maxM0 = M0v;
    if (sg.checked > maxChecked) maxChecked = sg.checked;
  }
  check('P1 vertex norm: 4M^2|v|^2 <= 3M^2+M at every odd m, degree <= 1 (56 vertices)', vnOK && vnDegOK);
  check('P1 vertex norm: exactly 16 vertices identically tight (t1/t2 iso-max)', vnZero === 16);
  for (const f of faces) {
    if (f.dim < 1) continue;
    const fr = footRational(SYM, f.vs);
    check('P1 foot basis spans aff(F) (dim ' + f.dim + ' face ' + f.vs.length + 'v)', fr.totalIndep === fr.d && fr.d === f.dim);
    for (let i = 0; i < fr.d; i++) check('P1 foot orthogonality <foot,d_i> === 0 (face ' + f.vs.join(',') + ' i=' + i + ')', pIsZ(fr.orth[i]));
    const drr = oddSquareRoots(fr.D);
    check('P1 denominator D has no odd-square root (face ' + f.vs.join(',') + ')', drr.oddSquares.length === 0);
    // identically-tight patterns: T_F (superset of mask(F) checked; extras reported)
    let mskAnd = (1 << 26) - 1; for (const vi of f.vs) mskAnd &= masks[vi];
    const tight = [], extra = [];
    for (let w = 0; w < 26; w++) {
      if (pIsZ(violationPoly(fr, PATTERNS[w]))) {
        tight.push(w);
        if ((mskAnd >> w) & 1) identTight++; else extra.push(w);
      }
    }
    let tightSup = true;
    for (let w = 0; w < 26; w++) if (((mskAnd >> w) & 1) && !tight.includes(w)) tightSup = false;
    check('P1 identically-tight set T_F contains mask(F) (face ' + f.vs.join(',') + ')', tightSup);
    tightExtra += extra.length;
    // j* bound: |j*| <= J0 at every odd m  (Nj <= J0*D and -Nj <= J0*D)
    const s3 = signNonPositiveAtOddSquares(pSub(fr.Nj, pMulF(fr.D, F(J0))));
    const s4 = signNonPositiveAtOddSquares(pSub(pMulF(fr.Nj, F(-1)), pMulF(fr.D, F(J0))));
    check('P1 |j*| <= ' + J0 + ' at every odd m (face ' + f.vs.join(',') + ')', s3.ok && s4.ok);
    const M0c = BigInt(s3.M0 === 'inf' ? '999999999999' : s3.M0), M0d = BigInt(s4.M0 === 'inf' ? '999999999999' : s4.M0);
    if (M0c > maxM0) maxM0 = M0c; if (M0d > maxM0) maxM0 = M0d;
    if (s3.checked > maxChecked) maxChecked = s3.checked; if (s4.checked > maxChecked) maxChecked = s4.checked;
    // empirical on-set W_F at m=3 (integer (b, j') tuples)
    const fm3 = footAtM(fr, 3);
    const amb3 = fromBT(fm3.beta, fm3.j.div(F(3)));
    const on3 = onset(amb3, win3frac);
    const W = [];
    let wIntOK = true;
    for (const v of on3.set) {
      if (!inL(v, 3)) wIntOK = false;
      const bt = toBT(v);
      const jp = bt.tau.mul(F(3));
      if (!bt.beta[0].isInt() || !bt.beta[1].isInt() || !bt.beta[2].isInt() || !jp.isInt()) wIntOK = false;
      W.push([Number(bt.beta[0].n), Number(bt.beta[1].n), Number(bt.beta[2].n), Number(jp.n)]);
    }
    check('P1 empirical on-set at m=3 consists of lattice points (face ' + f.vs.join(',') + ')', wIntOK);
    const inGrid = t => Math.abs(t[0]) <= 1 && Math.abs(t[1]) <= 1 && Math.abs(t[2]) <= 1 && Math.abs(t[3]) <= R;
    check('P1 empirical on-set inside the universal candidate grid |b|<=1, |j|<=' + R + ' (face ' + f.vs.join(',') + ')', W.every(inGrid));
    check('P1 empirical on-set members have |j| <= 2 (face ' + f.vs.join(',') + ')', W.every(t => Math.abs(t[3]) <= 2));
    /* beta-nearest lemma + reference selection.  For a lattice point w = (b, j) and a
     * grid beta b' != b, delta'(b,b') = |beta*-b|^2 - |beta*-b'|^2 satisfies
     * M*D*delta' = M*D*(|b|^2-|b'|^2) - 2*Nbeta.(b-b').  A member r = (b, j) of W_F is
     * a valid reference when |j(r)| <= 2 and delta'(b, b') <= 0 at EVERY odd m for all
     * 26 grid b' != b.  Containment: any lattice point w' at least as close to x* as r
     * has |b'| <= 1 (else |x*-w'|^2 >= (2-|beta*_k|)^2 > 1 > rho^2 >= |x*|^2 >= d*^2,
     * since |beta*_k| <= |x*| <= rho < 1 by the vertex-norm bound), and then
     * pair(r, w') >= 0 confines j' to [j*-s, j*+s] with s^2 = (j*-j)^2 + M*delta', so
     * s <= |j*-j| and |j'| <= |j*| + |j*-j| <= 2*J0 + 2 = R.  Hence the argmin set is
     * contained in the grid at every odd m.  (The reference cannot be fixed to W_F[0]:
     * on 30 faces the ambient-first member is the origin and |beta*_k| > 1/2 occurs.) */
    let ref = null, refIdx = -1;
    for (let wi = 0; wi < W.length && ref === null; wi++) {
      const cand = W[wi];
      if (Math.abs(cand[3]) > 2) continue;
      let ok = true;
      for (let b1 = -1; b1 <= 1 && ok; b1++) for (let b2 = -1; b2 <= 1 && ok; b2++) for (let b3 = -1; b3 <= 1 && ok; b3++) {
        if (b1 === cand[0] && b2 === cand[1] && b3 === cand[2]) continue;
        const db2 = (cand[0] * cand[0] + cand[1] * cand[1] + cand[2] * cand[2]) - (b1 * b1 + b2 * b2 + b3 * b3);
        let nbDot = pMulF(fr.Nbeta[0], F(cand[0] - b1));
        nbDot = pAdd(nbDot, pMulF(fr.Nbeta[1], F(cand[1] - b2)));
        nbDot = pAdd(nbDot, pMulF(fr.Nbeta[2], F(cand[2] - b3)));
        const poly = pSub(pMul(pMonomial(ONE, 1), pMulF(fr.D, F(db2))), pMulF(nbDot, TWO));
        const sg = signNonPositiveAtOddSquares(poly);
        if (!sg.ok) { ok = false; continue; }
        const M0b = BigInt(sg.M0 === 'inf' ? '999999999999' : sg.M0);
        if (M0b > maxM0) maxM0 = M0b;
        if (sg.checked > maxChecked) maxChecked = sg.checked;
      }
      if (ok) { ref = cand; refIdx = wi; }
    }
    check('P1 beta-nearest reference exists in W_F (face ' + f.vs.join(',') + ')', ref !== null);
    if (refIdx > 0) refNonFirst++;
    // universal pair proofs: reference r; every non-member grid point strictly farther at every odd m
    const wKeys = new Set(W.map(tupleKey));
    let pairOK = true, pairCount = 0;
    for (let b1 = -1; b1 <= 1; b1++) for (let b2 = -1; b2 <= 1; b2++) for (let b3 = -1; b3 <= 1; b3++) {
      const par = (((b1 + b2 + b3) % 2) + 2) % 2;
      for (let jp = -R; jp <= R; jp++) {
        if ((((jp % 2) + 2) % 2) !== par) continue;
        const wp = [b1, b2, b3, jp];
        if (wKeys.has(tupleKey(wp))) continue;
        const pp = pairPoly(fr, ref, wp);
        pairCount++;
        if (pIsZ(pp)) { pairOK = false; continue; }
        const sg = signNegativeAtOddSquares(pp);
        if (!sg.ok) pairOK = false;
        const M0p = BigInt(sg.M0 === 'inf' ? '999999999999' : sg.M0);
        if (M0p > maxM0) maxM0 = M0p;
        if (sg.checked > maxChecked) maxChecked = sg.checked;
      }
    }
    check('P1 all ' + pairCount + ' non-on-set grid points strictly farther at every odd m (face ' + f.vs.join(',') + ')', pairOK);
    // ties within W_F are identities
    let tieOK = true;
    for (let i = 0; i < W.length; i++) for (let j2 = i + 1; j2 < W.length; j2++) if (!pIsZ(pairPoly(fr, W[i], W[j2]))) tieOK = false;
    check('P1 on-set members tie identically (face ' + f.vs.join(',') + ')', tieOK);
    /* foot location w.r.t. V at every odd m (corrected P1(ii)):
     * (a) 0 in W_F: the foot lies in relint(F) — T_F == mask(F) exactly (extras empty)
     *     and every non-tight pattern is strictly violated at every odd m
     *     (V_p <= 0 by dominance, no odd-square root), so the tight set at every
     *     odd m is exactly the facet set of F;
     * (b) 0 not in W_F: the foot lies strictly outside V — the origin is strictly
     *     farther than the on-set at every odd m. */
    const has0 = W.some(t => t[0] === 0 && t[1] === 0 && t[2] === 0 && t[3] === 0);
    if (has0) {
      insideV++;
      let locOK = extra.length === 0;
      for (let w = 0; w < 26; w++) {
        if (tight.includes(w)) continue;
        const vp = violationPoly(fr, PATTERNS[w]);
        const sg = signNonPositiveAtOddSquares(vp);
        if (!sg.ok) { locOK = false; continue; }
        const rt = oddSquareRoots(vp);
        if (rt.oddSquares.length > 0) locOK = false;
        const M0l = BigInt(sg.M0 === 'inf' ? '999999999999' : sg.M0);
        if (M0l > maxM0) maxM0 = M0l;
        if (sg.checked > maxChecked) maxChecked = sg.checked;
      }
      check('P1 foot in relint(F): T_F == mask(F), all non-tight V_p < 0 at every odd m (face ' + f.vs.join(',') + ')', locOK);
    } else {
      outsideV++;
      const pp = pairPoly(fr, [0, 0, 0, 0], W[0]); // M*D*(|x*|^2 - d*^2) > 0 <=> origin strictly farther
      const sg = signNegativeAtOddSquares(pMulF(pp, F(-1)));
      check('P1 foot strictly outside V at every odd m (origin strictly farther, face ' + f.vs.join(',') + ')', !pIsZ(pp) && sg.ok);
      const M0o = BigInt(sg.M0 === 'inf' ? '999999999999' : sg.M0);
      if (M0o > maxM0) maxM0 = M0o;
      if (sg.checked > maxChecked) maxChecked = sg.checked;
    }
    records.push({ face: f.vs, dim: f.dim, tight, extra, W, size: W.length, ref, refIdx });
  }
  // histogram
  const hist = {};
  for (const r of records) { const k = r.dim + 'd:' + r.size; hist[k] = (hist[k] || 0) + 1; }
  check('P1 universal true-projection histogram == {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}', canonJSON(hist) === canonJSON(PINS.true_hist));
  // structural classification (universal: on-set(m) == W_F at every odd m by the
  // beta-nearest/containment/pair machinery above; empirical W_F vs relint always-sets)
  //   80 edges, 90 quads, 26 facets: W_F == S(F) = {0} u always(F)  (foot in relint(F));
  //   64 edges: W_F == {w}, w a non-zero pattern (16 T-type, 48 S-type), foot outside V;
  //   24 triangles: W_F == {w, w + (0,0,0,+-2)}, b a unit vector, both S-patterns,
  //     0 not in W_F (foot outside V, on the w--w' bisector facet).
  const ZERO_T = [0, 0, 0, 0];
  const isZeroT = t => t[0] === 0 && t[1] === 0 && t[2] === 0 && t[3] === 0;
  const patOf = t => PATTERNS.find(p => p.b[0] === t[0] && p.b[1] === t[1] && p.b[2] === t[2] && p.c === t[3]);
  let edgeOwn = 0, edgeSingle = 0, edgeSingleT = 0, edgeSingleS = 0, triPair = 0, quadOwn = 0, facetOwn = 0, other = 0;
  const singleHist = {};
  for (const r of records) {
    const pf = relintByKey.get(r.face.join(','));
    const S = tupleSort([ZERO_T, ...pf.always]);
    const own = tupleEq(tupleSort(r.W), S);
    if (r.dim === 1 && r.size === 4) { if (own) edgeOwn++; else other++; }
    else if (r.dim === 1 && r.size === 1) {
      edgeSingle++;
      const k = tupleKey(r.W[0]); singleHist[k] = (singleHist[k] || 0) + 1;
      const p = patOf(r.W[0]);
      if (p && p.type === 'T') edgeSingleT++;
      else if (p && p.type === 'S') edgeSingleS++;
      else other++;
    }
    else if (r.dim === 2 && r.size === 2) {
      const [u, v] = r.W;
      const pu = patOf(u), pv = patOf(v);
      const triOK = !isZeroT(u) && !isZeroT(v)
        && u[0] === v[0] && u[1] === v[1] && u[2] === v[2]
        && (u[0] * u[0] + u[1] * u[1] + u[2] * u[2]) === 1
        && Math.abs(v[3] - u[3]) === 2 && Math.abs(u[3]) === 1
        && !!pu && pu.type === 'S' && !!pv && pv.type === 'S';
      if (triOK) triPair++; else other++;
    }
    else if (r.dim === 2 && r.size === 3) { if (own) quadOwn++; else other++; }
    else if (r.dim === 3 && r.size === 2) { if (own) facetOwn++; else other++; }
    else other++;
  }
  check('P1 classes: 80 edges own relint (W_F == S(F), foot in relint)', edgeOwn === 80);
  check('P1 classes: 64 edges single-point on-set, w a non-zero pattern (16 T + 48 S, foot outside V)', edgeSingle === 64 && edgeSingleT === 16 && edgeSingleS === 48);
  check('P1 classes: 24 triangles W_F == {w, w+(0,0,0,+-2)}, unit b, both S-patterns, 0 not in W_F', triPair === 24);
  check('P1 classes: 90 quads own relint (W_F == S(F), foot in relint)', quadOwn === 90);
  check('P1 classes: 26 facets own relint (W_F == S(F), foot in relint)', facetOwn === 26);
  check('P1 classes: no unclassified faces', other === 0);
  check('P1 classes: 196 faces foot in relint (80+90+26), 88 faces foot outside V (64+24)', insideV === 196 && outsideV === 88);
  return { records, hist, identTight, tightExtra, edgeSingleHist: singleHist, maxM0: maxM0.toString(), maxChecked, J0, refNonFirst, outsideV, insideV, vnZero };
}

/* ---------------- Part V: explicit combinatorics of the Delaunay cells ---------------- */
function det3f(m) {
  return m[0][0].mul(m[1][1].mul(m[2][2]).sub(m[1][2].mul(m[2][1])))
    .sub(m[0][1].mul(m[1][0].mul(m[2][2]).sub(m[1][2].mul(m[2][0]))))
    .add(m[0][2].mul(m[1][0].mul(m[2][1]).sub(m[1][1].mul(m[2][0]))));
}
function det4f(a) {
  let s = ZERO;
  for (let j0 = 0; j0 < 4; j0++) {
    const sub = [1, 2, 3].map(r => [0, 1, 2, 3].filter(cc => cc !== j0).map(cc => a[r][cc]));
    const term = a[0][j0].mul(det3f(sub));
    s = (j0 % 2 === 0) ? s.add(term) : s.sub(term);
  }
  return s;
}
function facetsOf(pts) { // pts: Frac[4] vectors; supporting hyperplanes through 4-subsets
  const n = pts.length;
  const facets = []; const seenF = new Set();
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) for (let d = c + 1; d < n; d++) {
    const p1 = pts[a], p2 = pts[b], p3 = pts[c], p4 = pts[d];
    const N = nullNormal(vsub(p2, p1), vsub(p3, p1), vsub(p4, p1));
    if (!N) continue;
    const c0 = vdot(N, p1);
    let pos = 0, neg = 0;
    for (const p of pts) { const t = vdot(N, p).sub(c0); if (t.isZero()) { } else if (t.isPos()) pos++; else neg++; }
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
  return facets;
}
function latticeFromFacets(pts, facets) { // all nonempty intersections of facet vertex sets
  const n = pts.length;
  const masks = pts.map((p, i) => { let msk = 0; for (let j = 0; j < facets.length; j++) if (facets[j].vertsOn.includes(i)) msk |= (1 << j); return msk; });
  const faceSet = new Set();
  for (let S = 1; S < (1 << facets.length); S++) {
    const vs = []; for (let j = 0; j < n; j++) if ((masks[j] & S) === S) vs.push(j);
    if (vs.length === 0) continue;
    faceSet.add(vs.join(','));
  }
  return faceSet;
}
function cellFvector(pts) { // ambient Frac[4] vectors of a Delaunay cell; f-vector via the facet lattice
  const facets = facetsOf(pts);
  const lat = latticeFromFacets(pts, facets);
  const f = [0, 0, 0, 0];
  for (const k of lat) { const vs = k.split(',').map(Number); const dim = affineDim(vs.map(j => pts[j])); if (dim >= 0 && dim <= 3) f[dim]++; }
  return { f, facet_count: facets.length, face_count: lat.size };
}
function partV(vons) {
  const summary = { simplex: 0, cross: 0, simplex_f: [0, 0, 0, 0], cross_f: [0, 0, 0, 0], simplex_subsets_exposed: 0, cross_epsfaces_exposed: 0 };
  for (let vi = 0; vi < vons.out.length; vi++) {
    const o = vons.out[vi];
    const pts = [[0, 0, 0, 0], ...o.always];
    const P = pts.map(p => p.map(x => F(x)));
    if (pts.length === 5) {
      const M4 = [1, 2, 3, 4].map(i => pts[i].map((x, k) => x - pts[0][k]));
      check('V1 simplex affine rank 5 (cell ' + vi + ')', det4num(M4) !== 0);
      // barycentric functionals lambda_i: [p_j | 1] w = e_i
      const A = pts.map(p => [...p.map(x => F(x)), ONE]);
      const ws = [];
      let wsOK = true;
      for (let i = 0; i < 5; i++) {
        const e = [0, 1, 2, 3, 4].map(k => F(k === i ? 1 : 0));
        const w = solveN(A, e);
        if (!w) { wsOK = false; ws.push(null); continue; }
        for (let j = 0; j < 5; j++) { const val = w.reduce((s, x, k) => s.add(x.mul(A[j][k])), ZERO); if (!val.eq(e[j])) wsOK = false; }
        ws.push(w);
      }
      check('V1 simplex barycentric functionals exact (cell ' + vi + ')', wsOK);
      // every nonempty subset is exposed: phi_S = sum_{i not in S} lambda_i is 0 on S, 1 off S
      let exposed = 0;
      const byCard = [0, 0, 0, 0, 0];
      for (let S = 1; S < 32; S++) {
        let phi = [ZERO, ZERO, ZERO, ZERO, ZERO];
        for (let i = 0; i < 5; i++) if (!((S >> i) & 1)) phi = phi.map((x, k) => x.add(ws[i][k]));
        let ok = true;
        for (let j = 0; j < 5; j++) {
          const val = phi.reduce((s, x, k) => s.add(x.mul(A[j][k])), ZERO);
          const expect = ((S >> j) & 1) ? ZERO : ONE;
          if (!val.eq(expect)) ok = false;
        }
        if (ok) exposed++;
        let card = 0; for (let i = 0; i < 5; i++) if ((S >> i) & 1) card++;
        byCard[card - 1]++;
      }
      check('V1 simplex: all 31 nonempty subsets exposed by explicit functionals (cell ' + vi + ')', exposed === 31);
      check('V1 simplex subset counts C(5,k) (cell ' + vi + ')', byCard[0] === 5 && byCard[1] === 10 && byCard[2] === 10 && byCard[3] === 5 && byCard[4] === 1);
      // completeness: independent facet enumeration + lattice from facet masks == 31 subsets
      const facets = facetsOf(P);
      check('V1 simplex facet count == 5 (cell ' + vi + ')', facets.length === 5);
      const lat = latticeFromFacets(P, facets);
      const exp = new Set();
      for (let S = 1; S < 31; S++) { const vs = []; for (let i = 0; i < 5; i++) if ((S >> i) & 1) vs.push(i); exp.add(vs.join(',')); }
      let latOK = lat.size === 30;
      if (latOK) for (const k of lat) if (!exp.has(k)) latOK = false;
      check('V1 simplex lattice from facets == all 30 proper nonempty subsets (cell ' + vi + ')', latOK && exp.size === 30);
      // f-vector by affineDim
      const f = [0, 0, 0, 0];
      for (const k of lat) { const vs = k.split(',').map(Number); const dim = affineDim(vs.map(j => P[j])); if (dim >= 0 && dim <= 3) f[dim]++; }
      check('V1 simplex f == (5,10,10,5) (cell ' + vi + ')', f[0] === 5 && f[1] === 10 && f[2] === 10 && f[3] === 5);
      summary.simplex++; summary.simplex_subsets_exposed += exposed;
      for (let k = 0; k < 4; k++) summary.simplex_f[k] += f[k];
    } else if (pts.length === 8) {
      // centroid, antipodal pairs, rank 4
      const c = [0, 1, 2, 3].map(k => P.reduce((s, p) => s.add(p[k]), ZERO).div(F(8)));
      const kOf = p => vkey(p);
      const setM = new Map(P.map(p => [kOf(p), p]));
      const used = new Set();
      const pairs = [];
      let pairOK = true;
      for (const p of P) {
        if (used.has(kOf(p))) continue;
        const q = [0, 1, 2, 3].map(k => c[k].mul(TWO).sub(p[k]));
        if (kOf(q) === kOf(p) || !setM.has(kOf(q))) { pairOK = false; break; }
        used.add(kOf(p)); used.add(kOf(q));
        pairs.push([p, q]);
      }
      check('V1 cross: 4 antipodal pairs around the centroid (cell ' + vi + ')', pairOK && pairs.length === 4);
      const reps = pairs.map(pr => pr[0]);
      const g = reps.map(p => vsub(p, c));
      check('V1 cross: rank 4 (cell ' + vi + ')', !det4f(g.map(r => r.slice())).isZero());
      // dual basis g*_i: A x = e_i with rows g_j
      const A = g.map(r => r.slice());
      const gs = [];
      let gsOK = true;
      for (let i = 0; i < 4; i++) {
        const e = [0, 1, 2, 3].map(k => F(k === i ? 1 : 0));
        const x = solveN(A, e);
        if (!x) { gsOK = false; gs.push(null); continue; }
        for (let j = 0; j < 4; j++) { const val = g[j].reduce((s, xv, k) => s.add(xv.mul(x[k])), ZERO); if (!val.eq(e[j])) gsOK = false; }
        gs.push(x);
      }
      check('V1 cross dual basis exact (cell ' + vi + ')', gsOK);
      // vertex sign structure: vertex 2i = c + g_i, vertex 2i+1 = c - g_i
      const vertSign = new Map(); // vertex key -> [pairIndex, sign]
      for (let i = 0; i < 4; i++) { vertSign.set(kOf(vadd(c, g[i])), [i, 1]); vertSign.set(kOf(vsub(c, g[i])), [i, -1]); }
      let vsOK = P.length === vertSign.size;
      for (const p of P) if (!vertSign.has(kOf(p))) vsOK = false;
      check('V1 cross: 8 vertices == {c +- g_i} (cell ' + vi + ')', vsOK);
      // 80 eps-faces exposed by phi_eps = sum eps_i g*_i
      let exposed = 0;
      const epsFaces = [];
      for (let e = 0; e < 81; e++) {
        if (e === 40) continue; // zero vector
        const eps = [0, 1, 2, 3].map(k => ((e / Math.pow(3, k)) | 0) % 3 - 1);
        let phi = [ZERO, ZERO, ZERO, ZERO];
        for (let i = 0; i < 4; i++) if (eps[i] !== 0) phi = phi.map((x, k) => x.add(gs[i][k].mul(F(eps[i]))));
        // values at vertices: phi.(p - c) = s_i * eps_i ; max 1 exactly on F_eps
        const faceIdx = [];
        let ok = true;
        for (let j = 0; j < 8; j++) {
          const val = P[j].reduce((s, xv, k) => s.add(xv.mul(phi[k])), ZERO).sub(c.reduce((s, xv, k) => s.add(xv.mul(phi[k])), ZERO));
          const si = vertSign.get(kOf(P[j]))[0], sg = vertSign.get(kOf(P[j]))[1];
          const expect = sg * eps[si];
          if (!val.eq(F(expect))) ok = false;
          if (expect === 1) faceIdx.push(j);
        }
        if (!ok) continue;
        // supporting: max == 1 achieved exactly on faceIdx (values in {-1,0,1})
        exposed++;
        epsFaces.push(faceIdx.join(','));
      }
      check('V1 cross: all 80 eps-faces exposed by explicit dual functionals (cell ' + vi + ')', exposed === 80 && epsFaces.length === 80);
      // completeness: facet enumeration == 16 == the full-sign eps-faces; lattice == 80 eps-faces
      const facets = facetsOf(P);
      check('V1 cross facet count == 16 (cell ' + vi + ')', facets.length === 16);
      const fullSign = new Set();
      for (let e = 0; e < 81; e++) {
        if (e === 40) continue;
        const eps = [0, 1, 2, 3].map(k => ((e / Math.pow(3, k)) | 0) % 3 - 1);
        if (eps.some(x => x === 0)) continue;
        const faceIdx = [];
        for (let j = 0; j < 8; j++) { const [si, sg] = vertSign.get(kOf(P[j])); if (sg === eps[si]) faceIdx.push(j); }
        fullSign.add(faceIdx.join(','));
      }
      let facetMatch = facets.length === 16;
      for (const f of facets) if (!fullSign.has(f.vertsOn.join(','))) facetMatch = false;
      check('V1 cross: enumerated facets == the 16 full-sign eps-faces (cell ' + vi + ')', facetMatch);
      const lat = latticeFromFacets(P, facets);
      let latOK = lat.size === 80;
      if (latOK) for (const k of lat) if (!epsFaces.includes(k)) latOK = false;
      check('V1 cross lattice from facets == exactly the 80 eps-faces (cell ' + vi + ')', latOK);
      const f = [0, 0, 0, 0];
      for (const k of lat) { const vs = k.split(',').map(Number); const dim = affineDim(vs.map(j => P[j])); if (dim >= 0 && dim <= 3) f[dim]++; }
      check('V1 cross f == (8,24,32,16) (cell ' + vi + ')', f[0] === 8 && f[1] === 24 && f[2] === 32 && f[3] === 16);
      summary.cross++; summary.cross_epsfaces_exposed += exposed;
      for (let k = 0; k < 4; k++) summary.cross_f[k] += f[k];
    } else {
      check('V1 cell size is 5 or 8 (cell ' + vi + ')', false);
    }
  }
  check('V1: 40 simplices + 16 crosses', summary.simplex === 40 && summary.cross === 16);
  check('V1: aggregate simplex f == 40x(5,10,10,5)', summary.simplex_f[0] === 200 && summary.simplex_f[1] === 400 && summary.simplex_f[2] === 400 && summary.simplex_f[3] === 200);
  check('V1: aggregate cross f == 16x(8,24,32,16)', summary.cross_f[0] === 128 && summary.cross_f[1] === 384 && summary.cross_f[2] === 512 && summary.cross_f[3] === 256);
  return { summary };
}

/* ---------------- per-m census (m in {3,25}) ---------------- */
function censusM(m, SYM, faces, rel, pP) {
  const rec = { m };
  const relm = relevant(m);
  rec.rel_count = relm.length;
  check('m=' + m + ' rel == 26', relm.length === 26);
  const patAmb = PATTERNS.map(p => patternAmbient(p, m));
  rec.rel_pattern_match = vsetEq(relm, patAmb);
  check('m=' + m + ' rel == 26 patterns (ambient roundtrip)', rec.rel_pattern_match);
  const amb = SYM.map(s => symAmbient(s, m));
  const order = amb.map((v, i) => i).sort((x, y) => vcmp(amb[x], amb[y]));
  const verts = order.map(i => amb[i]);
  check('m=' + m + ' 56 vertices', verts.length === 56);
  const can = predVertsCanonical(m).map(r => r.v);
  rec.vertices_canonical_match = vsetEq(verts, can);
  check('m=' + m + ' vertices == 56 closed forms (canonical)', rec.vertices_canonical_match);
  const norms = verts.map(vnorm2);
  const rho2 = norms.reduce((a, b) => a.cmp(b) >= 0 ? a : b);
  rec.rho2 = rho2.toString();
  check('m=' + m + ' rho2 == (3m^2+1)/4m^2', rho2.eq(F(3 * m * m + 1, 4 * m * m)));
  const secNorm = F(3 * m * m * m * m - 2 * m * m + 3, 4 * m * m * m * m);
  rec.secondary_norm2 = secNorm.toString();
  rec.iso_max_vertices = norms.filter(n => n.eq(rho2)).length;
  rec.secondary_vertices = norms.filter(n => n.eq(secNorm)).length;
  check('m=' + m + ' 16 iso + 40 secondary', rec.iso_max_vertices === 16 && rec.secondary_vertices === 40);
  const pin = m === 3 ? PINS.m3 : PINS.m25;
  check('m=' + m + ' rho2 pin', rec.rho2 === pin.rho2);
  check('m=' + m + ' secondary pin', rec.secondary_norm2 === pin.secondary_norm2);
  // per-m face lattice == universal
  const hsP = patAmb.map(v => vnorm2(v).div(TWO));
  const masksM = verts.map(x => { let msk = 0; for (let i = 0; i < 26; i++) if (vdot(x, patAmb[i]).cmp(hsP[i]) === 0) msk |= (1 << i); return msk; });
  const facesM = facesFromMasks(masksM);
  const fM = [0, 0, 0, 0];
  const facesMD = [];
  for (const vs of facesM) { const dim = affineDim(vs.map(j => verts[j])); if (dim >= 0 && dim <= 3) fM[dim]++; facesMD.push({ idxs: vs, dim }); }
  rec.f_vector = fM;
  check('m=' + m + ' per-m direct f == (56,144,114,26)', fM[0] === 56 && fM[1] === 144 && fM[2] === 114 && fM[3] === 26);
  check('m=' + m + ' f_vector pin', canonJSON(fM) === canonJSON(pin.f_vector));
  const symIdxToSorted = new Map(); order.forEach((si, pos) => symIdxToSorted.set(si, pos));
  const uniSets = new Set(faces.map(f => f.vs.map(si => symIdxToSorted.get(si)).sort((a, b) => a - b).join(',')));
  const perSets = new Set(facesM.map(vs => vs.slice().sort((a, b) => a - b).join(',')));
  let same = uniSets.size === perSets.size;
  if (same) for (const k2 of perSets) if (!uniSets.has(k2)) { same = false; break; }
  check('m=' + m + ' per-m face vertex sets == universal face vertex sets', same);
  // window
  const win = windowDK(m, 4 * m * m);
  const winFrac = win.map(dk => dkToVec(dk, m));
  // vertex on-sets
  const vOnM = verts.map(x => onset(x, winFrac));
  const sizeHistM = {};
  for (const on of vOnM) sizeHistM[on.size] = (sizeHistM[on.size] || 0) + 1;
  rec.vertex_onset_sizes = sizeHistM;
  check('m=' + m + ' vertex on-set sizes {5:40,8:16} (window scan)', JSON.stringify(sizeHistM) === '{"5":40,"8":16}');
  check('m=' + m + ' onset pin', canonJSON(sizeHistM) === canonJSON(pin.onset));
  // cells (every vertex on-set is a Delaunay cell; f-vector via the facet lattice)
  const cellTypes = {};
  let cellsEulerOK = true;
  for (let i = 0; i < verts.length; i++) {
    const fv2 = cellFvector(vOnM[i].set);
    if (fv2.f[0] - fv2.f[1] + fv2.f[2] - fv2.f[3] !== 0) cellsEulerOK = false;
    const key = vOnM[i].size + ':' + fv2.f.join(',');
    cellTypes[key] = (cellTypes[key] || 0) + 1;
  }
  check('m=' + m + ' all 56 cells: boundary Euler f0-f1+f2-f3 == 0', cellsEulerOK);
  rec.cells = cellTypes;
  check('m=' + m + ' cells pin', canonJSON(cellTypes) === canonJSON(pin.cells));
  // mixed face hist (K2415 convention, fallback)
  facesMD.sort((p, q) => (p.dim - q.dim) || (p.idxs.length - q.idxs.length) || (p.idxs.join(',') < q.idxs.join(',') ? -1 : 1));
  const faceHist = {};
  for (const face of facesMD) {
    if (face.dim === 0) continue;
    const c = affineHullCenter(face.idxs.map(j => verts[j]));
    const on = onset(c, winFrac);
    const k2 = face.dim + 'd:' + on.size;
    faceHist[k2] = (faceHist[k2] || 0) + 1;
  }
  rec.face_center_onset_hist = faceHist;
  check('m=' + m + ' face_center_onset_hist pin (K2415 convention)', canonJSON(faceHist) === canonJSON(pin.face_hist_mixed));
  // relint barycenter window on-sets == universal always-sets (all 340 faces)
  let relSame = true;
  for (const pf of rel.perFace) {
    const kFace = pf.f.vs.length;
    const b0c = [0, 1, 2].map(t2 => SYM[pf.f.vs[0]].b0[t2].div(F(kFace)));
    const b1c = [0, 1, 2].map(t2 => SYM[pf.f.vs[0]].b1c[t2].div(F(kFace)));
    for (let i = 1; i < kFace; i++) for (let t2 = 0; t2 < 3; t2++) { b0c[t2] = b0c[t2].add(SYM[pf.f.vs[i]].b0[t2].div(F(kFace))); b1c[t2] = b1c[t2].add(SYM[pf.f.vs[i]].b1c[t2].div(F(kFace))); }
    let kc = SYM[pf.f.vs[0]].kappa.div(F(kFace));
    for (let i = 1; i < kFace; i++) kc = kc.add(SYM[pf.f.vs[i]].kappa.div(F(kFace)));
    const beta = [0, 1, 2].map(t2 => b0c[t2].add(b1c[t2].div(F(m * m))));
    const cAmb = fromBT(beta, kc.div(F(m)));
    const on = onset(cAmb, winFrac);
    const uni = [vkey(patternAmbient({ b: [0, 0, 0], c: 0 }, m)), ...pf.always.map(p => vkey(patternAmbient({ b: [p[0], p[1], p[2]], c: p[3] }, m)))];
    const got = on.set.map(vkey);
    if (on.size !== pf.size || JSON.stringify(uni.slice().sort()) !== JSON.stringify(got.slice().sort())) relSame = false;
  }
  check('m=' + m + ' relint barycenter window on-sets == universal always-sets (340 faces)', relSame);
  // Part P cross-checks
  let footSame = true, footOnSame = true;
  const trueHist = {};
  for (const r of pP.records) {
    const fr2 = footRational(SYM, r.face);
    const fm = footAtM(fr2, m);
    if (!fm) { footSame = false; continue; }
    const ambFoot = fromBT(fm.beta, fm.j.div(F(m)));
    const tc = trueHullCenter(r.face.map(si => verts[symIdxToSorted.get(si)]));
    if (!tc) { footSame = false; continue; }
    if (vkey(ambFoot) !== vkey(tc)) footSame = false;
    const on = onset(ambFoot, winFrac);
    const exp = r.W.map(t => vkey(patternAmbient({ b: [t[0], t[1], t[2]], c: t[3] }, m)));
    const got = on.set.map(vkey);
    if (JSON.stringify(exp.slice().sort()) !== JSON.stringify(got.slice().sort())) footOnSame = false;
    // per-m true hist via independent least-squares foot
    const tc2 = tc; const on2 = onset(tc2, winFrac);
    const k2 = r.dim + 'd:' + on2.size;
    trueHist[k2] = (trueHist[k2] || 0) + 1;
  }
  check('m=' + m + ' universal foot(M) == per-m least-squares foot (284 faces)', footSame);
  check('m=' + m + ' window on-sets of the feet == universal W_F (284 faces)', footOnSame);
  rec.true_projection_onset_hist = trueHist;
  check('m=' + m + ' per-m true projection hist == pin', canonJSON(trueHist) === canonJSON(PINS.true_hist));
  return rec;
}

/* ---------------- main ---------------- */
function main() {
  const log = {
    kit: 'diag-d4d-proj-2215z-20261215',
    family: 'D4d_m = D4 + Z(1/m)*delta (m odd >= 3), (beta,j) coordinates',
    method: 'exact BigInt rationals; foot of 0 on aff(F) as rational functions of M=m^2 (Cramer over Frac[M], M-independent coordinate-rank basis); tight patterns via polynomial identity / rational root theorem; universal on-set W_F via beta-nearest reference + containment in the grid |b|<=1, |j|<=2J0+2 (vertex-norm bound, |j*|<=J0) + pair polynomials + tie identities; foot location w.r.t. V via dominance/root checks (relint vs strictly outside); explicit cell combinatorics on integer (b,j\') data',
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
  log.universal.vertex_onsets = { size_hist: vons.sizeHist, exceptions: vons.exceptions, maxB: vons.maxB };

  // U4 relint on-sets
  const rel = relintOnsets(SYM, uniFaces);
  log.universal.relint = { per_dim: rel.perDim, spectrum: rel.spectrum, exceptions: rel.exceptions, maxB: rel.maxB };
  check('U4 relint per-dim pin {0:5:40,0:8:16,1:4:144,2:3:114,3:2:26}', canonJSON(rel.perDim) === canonJSON(PINS.relint_per_dim));

  // Part P
  const pP = partP(SYM, inc.masks, uniFaces, rel);
  log.universal.partP = {
    hist: pP.hist, ident_tight: pP.identTight, tight_extra: pP.tightExtra,
    edge_single_hist: pP.edgeSingleHist, J0: pP.J0,
    max_M0: pP.maxM0, max_checked: pP.maxChecked,
    vn_zero: pP.vnZero, ref_nonfirst: pP.refNonFirst, inside_v: pP.insideV, outside_v: pP.outsideV,
    records: pP.records.map(r => ({ face: r.face, dim: r.dim, tight: r.tight, extra: r.extra, W: r.W, size: r.size, ref: r.ref, ref_idx: r.refIdx }))
  };

  // Part V
  const pV = partV(vons);
  log.universal.partV = pV.summary;

  // per-m census
  for (const m of [3, 25]) log.census.push(censusM(m, SYM, uniFaces, rel, pP));

  log.checks = CHECKS; log.failures = FAILS; log.failed_checks = FAILNAMES;
  fs.writeFileSync('output/log.json', JSON.stringify(log, (k, v) => typeof v === 'bigint' ? v.toString() : v) + '\n');
  console.log('checks=' + CHECKS + ' failures=' + FAILS);
  for (const n of FAILNAMES) console.log('FAIL: ' + n);
  console.log('universal: f=' + JSON.stringify(fv) + ' relint=' + JSON.stringify(rel.spectrum) + ' true_hist=' + JSON.stringify(pP.hist));
  console.log('partP: ident_tight=' + pP.identTight + ' tight_extra=' + pP.tightExtra + ' max_M0=' + pP.maxM0 + ' max_checked=' + pP.maxChecked + ' J0=' + pP.J0);
  console.log('partP: vn_zero=' + pP.vnZero + ' ref_nonfirst=' + pP.refNonFirst + ' inside_v=' + pP.insideV + ' outside_v=' + pP.outsideV);
  console.log('partP edge-single hist: ' + JSON.stringify(pP.edgeSingleHist));
  console.log('partV: simplex=' + pV.summary.simplex + ' cross=' + pV.summary.cross + ' exposed=' + (pV.summary.simplex_subsets_exposed + pV.summary.cross_epsfaces_exposed));
  console.log('census: ' + log.census.map(r => r.m + ':f=' + JSON.stringify(r.f_vector)).join(' '));
  if (FAILS === 0) console.log('D4DPROJ_OK');
  process.exitCode = FAILS > 0 ? 1 : 0;
}
main();
