// diag211_symbolic.js: COMPLETE symbolic analysis of the 211 condition for
// diagonal classes of the (3,3,3) family (universal theorem D211).
//
// Diagonal class = 3x3 grid {0,t,s} x {0,1,2}, 1<=t<s (span s). A 211 atom
// has 2 points in the row at height r, 1 point in each other row (heights
// a<b). Circle x^2+y^2+Dx+Ey+F=0 through (p,r),(q,r),(c1,a),(c2,b):
//   D = -(p+q) = -sigma,  E*h + F = rhs(h) with
//   rhs(r) = pi - r^2,  rhs(a) = sigma*c1 - c1^2 - a^2,
//   rhs(b) = sigma*c2 - c2^2 - b^2,   sigma = p+q, pi = pq.
// 3 equations in (E,F) -> collinearity of (h, rhs(h)):
//   rhs(r)(a-b) + rhs(a)(b-r) + rhs(b)(r-a) = 0.
// With (r;a,b) in {(0;1,2),(1;0,2),(2;0,1)}, pair in {{0,t},{0,s},{t,s}},
// c1,c2 in {0,t,s}: 81 cases. Every case polynomial has the form
//   P(t,s) = c0 + c1*ts + c2*s^2 + c3*t^2   (integer coefficients).
//
// COMPLETE solution of P = 0 over integers 1<=t<s:
//  (i)  c2 = 0:  c1*ts = -(c0 + c3*t^2)  ->  t | c0  (t | c1*t*s, t | c3*t^2)
//       -> t <= |c0| -> finite check.
//  (ii) c2 != 0: c2*s^2 + c1*t*s + (c0 + c3*t^2) = 0. In all 81 cases c3 = 0,
//       so disc = (c1*t)^2 - 4*c2*c0 = m^2 gives m^2 - (c1*t)^2 = -4*c2*c0,
//       i.e. (m - |c1|*t)(m + |c1|*t) = -4*c2*c0 -> finite factorization.
// No Pell-type case occurs; the analysis is complete for ALL (t,s).
//
// Output: the 17 distinct polynomials with coefficients, the complete
// integer solution set of each, and the global solution set. Cross-checks:
//  (A) symbolic collinearity value === det4zero on all instances s<=XCHECK
//  (B) solution instances match the direct grid 211 census at (1,2),(1,3),(2,3)
'use strict';

function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}

// evaluate the collinearity equation at concrete (t,s); codes index [0,t,s]
function caseVal(r, a, b, p, q, c1, c2, t, s) {
  const cols = [0, t, s];
  const P = cols[p], Q = cols[q], C1 = cols[c1], C2 = cols[c2];
  const sigma = P + Q, pi = P * Q;
  const rhsR = pi - r * r;
  const rhsA = sigma * C1 - C1 * C1 - a * a;
  const rhsB = sigma * C2 - C2 * C2 - b * b;
  return rhsR * (a - b) + rhsA * (b - r) + rhsB * (r - a);
}

// symbolic coefficients c0 + c1*ts + c2*s^2 + c3*t^2 via exact bivariate
// polynomial construction (only monomials 1, ts, s^2, t^2 occur; anything
// else throws and is counted as a form error).
class Poly {
  constructor(m) { this.m = m || new Map(); }
  static c(v) { const p = new Poly(); if (v !== 0) p.m.set("0,0", v); return p; }
  static t() { const p = new Poly(); p.m.set("1,0", 1); return p; }
  static s() { const p = new Poly(); p.m.set("0,1", 1); return p; }
  add(o) { const r = new Poly(new Map(this.m)); for (const [k, v] of o.m) r.m.set(k, (r.m.get(k) || 0) + v); return r.trim(); }
  sub(o) { const r = new Poly(new Map(this.m)); for (const [k, v] of o.m) r.m.set(k, (r.m.get(k) || 0) - v); return r.trim(); }
  mul(o) { const r = new Poly(); for (const [k1, v1] of this.m) { const [i1, j1] = k1.split(",").map(Number); for (const [k2, v2] of o.m) { const [i2, j2] = k2.split(",").map(Number); const k = (i1 + i2) + "," + (j1 + j2); r.m.set(k, (r.m.get(k) || 0) + v1 * v2); } } return r.trim(); }
  trim() { for (const [k, v] of this.m) if (v === 0) this.m.delete(k); return this; }
  isZero() { return this.m.size === 0; }
}
const C = Poly.c, T = Poly.t, S = Poly.s;
function col(code) { return code === 0 ? C(0) : code === 1 ? T() : S(); }
function caseCoeffs(r, a, b, p, q, c1, c2) {
  const P = col(p), Q = col(q), CC1 = col(c1), CC2 = col(c2);
  const sigma = P.add(Q), pi = P.mul(Q);
  const rhsR = pi.sub(C(r * r));
  const rhsA = sigma.mul(CC1).sub(CC1.mul(CC1)).sub(C(a * a));
  const rhsB = sigma.mul(CC2).sub(CC2.mul(CC2)).sub(C(b * b));
  const poly = rhsR.mul(C(a - b)).add(rhsA.mul(C(b - r))).add(rhsB.mul(C(r - a)));
  const get = (i, j) => poly.m.get(i + "," + j) || 0;
  const allowed = ["0,0", "1,1", "0,2", "2,0"];
  for (const k of poly.m.keys()) if (!allowed.includes(k)) throw new Error('monomial ' + k + ' outside {1, ts, s^2, t^2}');
  const x = [get(0, 0), get(1, 1), get(0, 2), get(2, 0)];
  // verify on extra concrete points
  for (const [t, s] of [[2, 9], [6, 11], [7, 13], [8, 15], [1, 4], [5, 6]]) {
    const pred = x[0] + x[1] * t * s + x[2] * s * s + x[3] * t * t;
    if (pred !== caseVal(r, a, b, p, q, c1, c2, t, s)) throw new Error('coefficient mismatch');
  }
  return x; // [c0, c1, c2, c3]
}

// complete integer solutions of c0 + c1*ts + c2*s^2 + c3*t^2 = 0, 1<=t<s
function solveCase(cc) {
  const [c0, c1, c2, c3] = cc;
  const sols = [];
  if (c0 === 0 && c1 === 0 && c2 === 0 && c3 === 0) return { sols, note: 'IDENTICALLY ZERO (flag!)' };
  if (c2 === 0 && c1 === 0) return { sols, note: `${c0} + ${c3}*t^2 = 0: no ts term` };
  if (c2 === 0) {
    // c1*t*s = -(c0 + c3*t^2) -> t | c0
    if (c0 === 0) {
      // t*(c1*s + c3*t) = 0 -> c1*s = -c3*t -> s = -c3*t/c1: integer for t multiple of c1/gcd
      // s > t forces growth; handle: s = (-c3/c1)*t must exceed t and be positive
      const g = gcd(Math.abs(c1), Math.abs(c3));
      const c1g = c1 / g, c3g = c3 / g;
      if (c1g === 0) return { sols, note: 'degenerate' };
      // need c3g === -k*c1g with k >= 2? Just check: s = -c3g*t/c1g integer for all t iff c1g | c3g*t... c1g | c3g? c1g divides c3g*t for all t iff c1g | c3g (coprime after gcd division -> c1g = +-1)
      if (Math.abs(c1g) === 1 && c3g * Math.sign(c1g) < 0) {
        const k = -c3g * Math.sign(c1g);
        if (k >= 2) return { sols, note: `s = ${k}t for ALL t >= 1 (infinite family!)` };
      }
      return { sols, note: 'c0=0 linear: no valid family' };
    }
    const tmax = Math.abs(c0);
    for (let t = 1; t <= tmax; t++) {
      if (c0 % t !== 0) continue;
      const num = -(c0 + c3 * t * t);
      const den = c1 * t;
      if (num % den !== 0) continue;
      const s = num / den;
      if (s > t) sols.push([t, s]);
    }
    return { sols, note: `c2=0: t | c0 -> t <= ${tmax} (finite, complete)` };
  }
  // c2 != 0: c2*s^2 + c1*t*s + (c0 + c3*t^2) = 0
  // disc m^2 = (c1 t)^2 - 4 c2 (c0 + c3 t^2) = (c1^2 - 4 c2 c3) t^2 - 4 c2 c0
  const alpha = c1 * c1 - 4 * c2 * c3;
  const beta = -4 * c2 * c0;
  if (c3 !== 0) {
    if (alpha >= 0 && Number.isInteger(Math.sqrt(alpha)) === false && alpha !== 0) {
      // m^2 - alpha t^2 = beta with alpha a non-square -> Pell-type: FLAG
      return { sols, note: `PELL-TYPE FLAG: alpha=${alpha} beta=${beta} (needs elliptic/Pell analysis)` };
    }
    return { sols, note: `c3!=0: alpha=${alpha} beta=${beta}` };
  }
  // m^2 - (c1 t)^2 = beta -> (m - u)(m + u) = beta with u = |c1| t
  if (beta === 0) {
    // m = |c1| t -> s = (-c1 t +- |c1| t)/(2 c2)
    const u = Math.abs(c1);
    const s1 = (-c1 + u) / (2 * c2), s2 = (-c1 - u) / (2 * c2);
    for (const sf of [s1, s2]) {
      if (!Number.isInteger(sf)) continue;
      if (sf <= 0) continue;
      // s = sf * t: need s > t -> sf >= 2
      if (sf >= 2) return { sols, note: `s = ${sf} t for ALL t (infinite family!)` };
    }
    return { sols, note: 'beta=0: no valid family' };
  }
  const divs = [];
  const absb = Math.abs(beta);
  if (absb === 0) throw new Error('beta=0 handled above');
  for (let d = 1; d * d <= absb; d++) if (absb % d === 0) { divs.push(d); if (d !== absb / d) divs.push(absb / d); }
  const signed = [...divs, ...divs.map(d => -d)];
  const seen = new Set();
  for (const d1 of signed) {
    if (beta % d1 !== 0) continue;
    const d2 = beta / d1;
    // m - u = d1, m + u = d2 -> m = (d1+d2)/2, u = (d2-d1)/2, both same parity
    if ((d1 + d2) % 2 !== 0) continue;
    const m = (d1 + d2) / 2, u = (d2 - d1) / 2;
    if (u < 0 || m < 0) continue;
    if (Math.abs(c1) === 0) { if (u !== 0) continue; }
    else if (u % Math.abs(c1) !== 0) continue;
    const t = Math.abs(c1) === 0 ? 0 : u / Math.abs(c1);
    if (t < 1) continue;
    // s = (-c1 t +- m) / (2 c2)
    for (const ms of [m, -m]) {
      const num = -c1 * t + ms;
      const den = 2 * c2;
      if (num % den !== 0) continue;
      const s = num / den;
      if (s > t) {
        const key = t + ',' + s;
        if (seen.has(key)) continue;
        seen.add(key);
        sols.push([t, s]);
      }
    }
  }
  return { sols, note: `c2!=0, c3=0: (m-|c1|t)(m+|c1|t) = ${beta} (finite factorization, complete)` };
}
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }

function main() {
  const XCHECK = parseInt(process.argv[2] || '40', 10);
  const heights = [[0, 1, 2], [1, 0, 2], [2, 0, 1]];
  const cases = [];
  for (const [r, a, b] of heights) for (let p = 0; p < 3; p++) for (let q = p + 1; q < 3; q++)
    for (let c1 = 0; c1 < 3; c1++) for (let c2 = 0; c2 < 3; c2++)
      cases.push({ r, a, b, p, q, c1, c2 });
  console.log(`instances: ${cases.length}`);
  // coefficients per instance
  let identZero = 0, formErr = 0, c3neq0 = 0;
  const groups = new Map();
  for (const c of cases) {
    let cc;
    try { cc = caseCoeffs(c.r, c.a, c.b, c.p, c.q, c.c1, c.c2); }
    catch (e) { formErr++; continue; }
    if (cc[3] !== 0) c3neq0++;
    const key = cc.join(',');
    if (!groups.has(key)) groups.set(key, { cc, inst: [] });
    groups.get(key).inst.push(c);
  }
  console.log(`distinct coefficient vectors: ${groups.size}, monomial-form errors: ${formErr}, c3!=0: ${c3neq0}`);
  const globalSols = new Map();
  for (const [key, g] of groups) {
    const { sols, note } = solveCase(g.cc);
    console.log(`  P = ${g.cc[0]} + ${g.cc[1]}*ts + ${g.cc[2]}*s^2 + ${g.cc[3]}*t^2  [x${g.inst.length}]  -> ${note}${sols.length ? '  SOLS: ' + sols.map(([t, s]) => `(${t},${s})`).join(' ') : ''}`);
    for (const [t, s] of sols) {
      const k = `${t},${s}`;
      if (!globalSols.has(k)) globalSols.set(k, 0);
      globalSols.set(k, globalSols.get(k) + g.inst.length);
    }
  }
  console.log(`\nGLOBAL integer solutions (t,s) with 1<=t<s:`);
  for (const [k, n] of globalSols) console.log(`  (${k}): ${n} instances`);
  // ---- cross-check A: symbolic === det4 on all instances, s <= XCHECK ----
  let mismA = 0, totA = 0, atoms = new Map();
  for (let s = 2; s <= XCHECK; s++) for (let t = 1; t < s; t++) {
    const cols = [0, t, s];
    for (const [r, a, b] of heights) for (let p = 0; p < 3; p++) for (let q = p + 1; q < 3; q++)
      for (let c1 = 0; c1 < 3; c1++) for (let c2 = 0; c2 < 3; c2++) {
        totA++;
        const det = det4zero([[cols[p], r], [cols[q], r], [cols[c1], a], [cols[c2], b]]);
        // careful: single 1 is at height a with column c1; single 2 at height b with column c2
        const sym = caseVal(r, a, b, p, q, c1, c2, t, s) === 0;
        if (det !== sym) { mismA++; if (mismA <= 5) console.log(`  XMATCH-A s=${s} t=${t} r=${r} p=${p} q=${q} c1=${c1} c2=${c2} det=${det} sym=${sym}`); }
        if (sym) { const k = `${t},${s}`; atoms.set(k, (atoms.get(k) || 0) + 1); }
      }
  }
  console.log(`\nXCHECK-A (s<=${XCHECK}): instances ${totA}, mismatches ${mismA}`);
  console.log('grid 211 census by (t,s) [symbolic path]:');
  const cens = Array.from(atoms.entries()).sort((x, y) => Number(x[0].split(',')[0]) - Number(y[0].split(',')[0]) || Number(x[0].split(',')[1]) - Number(y[0].split(',')[1]));
  for (const [k, n] of cens) console.log(`  (${k}): ${n} atoms`);
  const okA = mismA === 0 && formErr === 0;
  // cross-check B: closed-form instance counts must equal the grid census
  let okB = true;
  for (const [k, n] of globalSols) if ((atoms.get(k) || 0) !== n) { okB = false; console.log(`  XMATCH-B (${k}): closed-form ${n} vs grid ${atoms.get(k) || 0}`); }
  for (const [k, n] of atoms) if (!globalSols.has(k)) { okB = false; console.log(`  XMATCH-B (${k}): grid ${n} missed by closed form`); }
  const noPell = ![...groups.values()].some(g => solveCase(g.cc).note.includes('PELL-TYPE'));
  console.log(`cross-check B (instance counts vs grid census): ${okB ? 'OK' : 'FAIL'}`);
  console.log(`Pell-type cases: ${noPell ? 'none (analysis complete for all (t,s))' : 'PRESENT (incomplete!)'}`);
  console.log(okA && okB && noPell ? 'DIAG211-SYM ALL PASS' : 'DIAG211-SYM FAIL');
}
main();
