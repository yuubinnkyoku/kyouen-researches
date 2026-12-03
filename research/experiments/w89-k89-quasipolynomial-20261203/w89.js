'use strict';
// w89.js — k=8 / k=9 prime quasipolynomials: symbolic per-class derivation,
// collapse (indicator closed forms + distinct-polynomial counts), and rigorous
// minimal periods via class-wise polynomial comparison (w85 Theorem-Q method).
//
// Context: w87/K1560 published Burnside/twisted-Burnside closed forms for
// N_k^PGL, N_k^PSL, G_split (k=8,9) and extracted the prime quasipolynomial
// structure (top-coefficient universality, periods 168/336, 504/1008) by
// NUMERIC FITS; its limitation section lists the rigorous minimal-period proof
// (class-wise polynomial comparison) and the derivation (vs fit) of the
// per-class coefficients as open. w89 closes both with the w88 symbolic
// rational-polynomial engine (Part B there), reused verbatim below.
//
// Modes (run(mode)):
//   derive   per-class symbolic polynomial tables for all 6 quantities,
//            indicator closed forms, distinct-polynomial counts, coefficient
//            universality, minimal-period analysis (all divisors, coprime
//            classes and all classes), complementarity checks
//   verify   cross-check of every per-class symbolic polynomial against the
//            w87 integer implementation (Part A, verbatim transcription of
//            w87.js closedCounts) on all primes 11 <= p < 200000, plus the
//            w87 published representative values, plus period re-assertions
//
// Arithmetic: BigInt throughout. No I/O; run() returns a log string.
//
// ==================== Part A: w87.js verbatim (reference) ====================
// Transcribed verbatim from research/experiments/w87-k89-burnside-20261203/w87.js
// (closedNumerators / closedCounts / sieve). Independent integer implementation
// of the K1541/K1542/K1560 class-analysis closed forms, used by `verify` as the
// reference the symbolic engine is checked against.

const PHI = { 2: 1n, 3: 2n, 4: 2n, 5: 4n, 6: 2n, 7: 6n, 8: 4n, 9: 6n };

function binomB(n, r) { // n BigInt, r BigInt
  if (r < 0n || r > n) return 0n;
  if (r === 0n) return 1n;
  let num = 1n, den = 1n;
  for (let i = 0n; i < r; i++) { num *= (n - i); den *= (i + 1n); }
  return num / den;
}

function closedNumerators(q, k, p) {
  const Q = BigInt(q), K = BigInt(k), qm1 = Q - 1n, qp1 = Q + 1n;
  // parabolic Fix_k
  let fixPar = 0n;
  const qp = Q / BigInt(p);
  for (let b = 0n; b <= 1n; b++) {
    const rem = K - b;
    if (rem >= 0n && rem % BigInt(p) === 0n) fixPar += binomB(1n, b) * binomB(qp, rem / BigInt(p));
  }
  const fixSplit = (d) => {
    const D = BigInt(d), m = qm1 / D; let s = 0n;
    for (let b = 0n; b <= 2n; b++) {
      const rem = K - b;
      if (rem >= 0n && rem % D === 0n) s += binomB(2n, b) * binomB(m, rem / D);
    }
    return s;
  };
  const fixNs = (d) => (K % BigInt(d) === 0n) ? binomB(qp1 / BigInt(d), K / BigInt(d)) : 0n;
  const cntSplit = (d) => d === 2 ? Q * qp1 / 2n : (PHI[d] / 2n) * Q * qp1;
  const cntNs = (d) => d === 2 ? Q * qm1 / 2n : (PHI[d] / 2n) * Q * qm1;
  let pgl = binomB(qp1, K) + (Q * Q - 1n) * fixPar; // identity + parabolics
  let pslPart = pgl; // identity + all unipotents are in PSL
  for (let d = 2; d <= k; d++) {
    if ((q - 1) % d === 0) {
      const t = cntSplit(d) * fixSplit(d);
      pgl += t;
      if (q % 2 === 1) { if (((q - 1) / 2) % d === 0) pslPart += t; }
    }
    if ((q + 1) % d === 0) {
      const t = cntNs(d) * fixNs(d);
      pgl += t;
      if (q % 2 === 1) { if (((q + 1) / 2) % d === 0) pslPart += t; }
    }
  }
  if (q % 2 === 0) pslPart = pgl; // PSL = PGL
  return { pgl, pslPart };
}

function closedCounts(q, k, p) {
  const Q = BigInt(q), G = Q * Q * Q - Q;
  const { pgl, pslPart } = closedNumerators(q, k, p);
  if (pgl % G !== 0n) return { fail: 'PGL numerator not divisible', pgl, G };
  const nPGL = pgl / G;
  if (q % 2 === 0) return { nPGL, nPSL: nPGL, gsplit: 0n, pgl, pslPart, G };
  if ((2n * pslPart) % G !== 0n) return { fail: 'PSL numerator not divisible', pslPart, G };
  const nPSL = (2n * pslPart) / G;
  const tw = 2n * pslPart - pgl;
  if (tw % G !== 0n) return { fail: 'twisted numerator not divisible', tw, G };
  return { nPGL, nPSL, gsplit: tw / G, pgl, pslPart, G };
}

function sieve(limit) {
  const composite = new Uint8Array(limit + 1);
  const primes = [];
  for (let i = 2; i <= limit; i++) {
    if (!composite[i]) { primes.push(i); for (let j = i * i; j <= limit; j += i) composite[j] = 1; }
  }
  return primes;
}
function gcdB(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d = 1n) { if (typeof n === 'number') n = BigInt(n); if (typeof d === 'number') d = BigInt(d);
  if (d < 0n) { n = -n; d = -d; } const g = gcdB(n, d) || 1n; return { n: n / g, d: d / g }; }
const F0 = fr(0n), F1 = fr(1n);
function fAdd(a, b) { return fr(a.n * b.d + b.n * a.d, a.d * b.d); }
function fSub(a, b) { return fr(a.n * b.d - b.n * a.d, a.d * b.d); }
function fMul(a, b) { return fr(a.n * b.n, a.d * b.d); }
function fToInt(a, what) { if (a.d !== 1n) throw new Error('non-integer ' + what + ' = ' + a.n + '/' + a.d); return a.n; }
function fEq(a, b) { return a.n === b.n && a.d === b.d; }

// =====================================================================
// w88 NEW: elementary per-class derivation of the K1559 Corollary D
// collapse for primes p >= 7 (the open task noted in K1559's limits:
// "c12 の 4 値の初等的導出" and "3 次部分の類間共通性").
//
// Method: exact rational-polynomial arithmetic. For each residue class
// r = p mod 120 (32 classes, gcd(r,120)=1) every divisibility condition
// and every sign in the universal closed forms resolves to a constant,
// and every term becomes an explicit rational polynomial in p. Two
// independent symbolic routes are computed and asserted equal:
//   route 1 (twisted, K1559):  N_T1 = G_split - splitSum
//   route 2 (residual, K1558): N_T1 = NPGL  - residSum
// The published integer implementation typeCounts6() (verbatim from
// w86.js = the published w84/K1541/K1553 formulas) is the numeric
// reference: every symbolic polynomial is additionally evaluated at
// real primes of each class and compared term-by-term.
//
// Results (all asserted, see derive mode):
//   * N_T1 is a cubic polynomial on each of the 32 classes,
//   * the cubic part (p^3 - 24p^2 + 201p)/720 is UNIVERSAL (all 32
//     classes share it exactly),
//   * the constant is -c/360 with
//       c = 312 + 45*(-1|p) + 20*(-3|p) + 72*[5 | p-1],
//     reproducing c12 = {1:377, 5:337, 7:287, 11:247} (K1559) and
//     giving the elementary closed form for the four values,
//   * the polynomial depends only on (p mod 12, p mod 5) -- the
//     p mod 8 sensitive constants cancel between G_split and
//     splitSum (pair table in detail mode).
//
// Modes:
//   node w88.js derive    per-class symbolic derivation + all checks
//   node w88.js detail    worked example (class 1) + mod-8 pair table
// =====================================================================

function fDiv(a, b) { if (b.n === 0n) throw new Error('div0'); return fr(a.n * b.d, a.d * b.n); }
function gcdInt(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function fI(n) { return fr(BigInt(n)); }
function fmtFr(c) { return c.d === 1n ? c.n.toString() : c.n + '/' + c.d; }
const H12 = fr(1n, 2n), H13 = fr(1n, 3n), H14 = fr(1n, 4n), H16 = fr(1n, 6n), H112 = fr(1n, 12n);

// ---------------- rational polynomials { c: Frac[] }, c[i] = coeff of p^i ----------------
function polyTrim(c) { const a = c.slice(); while (a.length && a[a.length - 1].n === 0n) a.pop(); return a; }
function polyC(f) { return { c: polyTrim([f]) }; }
function polyP() { return { c: [F0, F1] }; }
function polyAdd(a, b) { const n = Math.max(a.c.length, b.c.length); const c = [];
  for (let i = 0; i < n; i++) c.push(fAdd(a.c[i] || F0, b.c[i] || F0)); return { c: polyTrim(c) }; }
function polyNeg(a) { return { c: polyTrim(a.c.map(x => fr(-x.n, x.d))) }; }
function polySub(a, b) { return polyAdd(a, polyNeg(b)); }
function polyMul(a, b) { if (!a.c.length || !b.c.length) return { c: [] };
  const c = new Array(a.c.length + b.c.length - 1).fill(F0);
  for (let i = 0; i < a.c.length; i++) { if (a.c[i].n === 0n) continue;
    for (let j = 0; j < b.c.length; j++) c[i + j] = fAdd(c[i + j], fMul(a.c[i], b.c[j])); }
  return { c: polyTrim(c) }; }
function polyScale(a, f) { return polyMul(a, polyC(f)); }
function polyEval(a, p) { let r = F0;
  for (let i = a.c.length - 1; i >= 0; i--) r = fAdd(fMul(r, fr(BigInt(p))), a.c[i]); return r; }
function polyEq(a, b) { const n = Math.max(a.c.length, b.c.length);
  for (let i = 0; i < n; i++) if (!fEq(a.c[i] || F0, b.c[i] || F0)) return false; return true; }
function polyDivExact(a, b, what) {
  const B = polyTrim(b.c);
  if (!B.length) throw new Error('polyDiv by zero ' + what);
  if (!a.c.length) return { c: [] };
  const R = a.c.slice();
  const q = new Array(Math.max(1, a.c.length - B.length + 1)).fill(F0);
  let deg = R.length;
  for (;;) { while (deg > 0 && R[deg - 1].n === 0n) deg--;
    if (deg < B.length) break;
    const t = fDiv(R[deg - 1], B[B.length - 1]);
    const k = deg - B.length;
    q[k] = fAdd(q[k], t);
    for (let i = 0; i < B.length; i++) R[k + i] = fSub(R[k + i] || F0, fMul(t, B[i])); }
  for (let i = 0; i < deg; i++) if (R[i].n !== 0n)
    throw new Error('polyDiv remainder != 0 in ' + what);
  return { c: polyTrim(q) }; }
function linPoly(a, b) { return { c: polyTrim([b, a]) }; }
function fallingFact(a, b, k) { // C(a*p + b, k), exact rational polynomial
  let r = polyC(F1);
  for (let i = 0; i < k; i++) r = polyMul(r, linPoly(a, fr(b.n - BigInt(i) * b.d, b.d)));
  let kf = F1; for (let i = 2; i <= k; i++) kf = fMul(kf, fr(BigInt(i)));
  return polyScale(r, fDiv(F1, kf)); }
function fmtPoly(a) { // human-readable
  if (!a.c.length) return '0';
  const parts = [];
  for (let i = a.c.length - 1; i >= 0; i--) { const f = a.c[i]; if (f.n === 0n) continue;
    const co = (f.d === 1n ? f.n.toString() : f.n + '/' + f.d);
    parts.push(co + (i === 0 ? '' : i === 1 ? '*p' : '*p^' + i)); }
  return parts.join(' + ').replace(/\+ -/g, '- '); }

// ==================== Part C: w89 NEW (k=8 / k=9 prime quasipolynomials) ====================
// Symbolic per-class derivation of N_k^PGL / G_split / N_k^PSL (k=8,9) on primes
// p >= 11, the indicator closed forms, the collapse (distinct-polynomial counts,
// coefficient universality), and rigorous minimal periods via class-wise
// polynomial comparison (the w85 Theorem-Q method, closing the K1560 §4 limit).

const PHI2 = { 3: 1n, 4: 1n, 6: 1n, 7: 3n, 8: 2n, 9: 3n }; // phi(d)/2, d >= 3
const F2 = fr(2n);

// Partition tables (a = number of d-cycles, b = number of fixed points),
// from w87 proof §1 (k=8: split d=2 (0,4)+(2,3), d=3 (2,2), d=4 (0,2),
// d=6 (2,1), d=7 (1,1), d=8 (0,1); ns d=2 (4), d=4 (2), d=8 (1);
// k=9: split d=2 (1,4), d=3 (0,3), d=4 (1,2), d=7 (2,1), d=8 (1,1), d=9 (0,1);
// ns d=3 (3), d=9 (1)). Parabolics contribute nothing for primes p >= 11 (p > k).
const TAB = {
  8: {
    split: { 2: [[4, 0], [3, 2]], 3: [[2, 2]], 4: [[2, 0]], 6: [[1, 2]], 7: [[1, 1]], 8: [[1, 0]] },
    ns:    { 2: [[4, 0]], 4: [[2, 0]], 8: [[1, 0]] }
  },
  9: {
    split: { 2: [[4, 1]], 3: [[3, 0]], 4: [[2, 1]], 7: [[1, 2]], 8: [[1, 1]], 9: [[1, 0]] },
    ns:    { 3: [[3, 0]], 9: [[1, 0]] }
  }
};
const MOD = { 8: 336, 9: 1008 }; // lcm(16, 3, 7) resp. lcm(16, 9, 7): 2d <= 16, d | 63 resp. d | 63

// Residue-class environment. eps = +1 iff the class lies in PSL (w80 L1:
// split d in PSL iff d | (p-1)/2, ns d iff d | (p+1)/2; equivalently 2d | p-+1).
function classEnv89(k, r) {
  const e = { k, r };
  e.m1 = {}; e.p1 = {}; e.epsS = {}; e.epsN = {};
  for (const ds of Object.keys(TAB[k].split)) { const d = +ds;
    e.m1[d] = (r - 1) % d === 0;
    e.epsS[d] = (r - 1) % (2 * d) === 0 ? 1 : -1;
  }
  for (const ds of Object.keys(TAB[k].ns)) { const d = +ds;
    e.p1[d] = (r + 1) % d === 0;
    e.epsN[d] = (r + 1) % (2 * d) === 0 ? 1 : -1;
  }
  return e;
}

function cntPoly(side, d) { // conjugacy-class element count as rational polynomial
  const P = polyP();
  const base = polyMul(P, polyAdd(P, side === 'split' ? polyC(F1) : polyNeg(polyC(F1))));
  return d === 2 ? polyScale(base, H12) : polyScale(base, fr(PHI2[d]));
}

function fixPoly(k, side, d) { // Fix_k of one element as rational polynomial
  let s = { c: [] };
  for (const [a, b] of TAB[k][side][d]) {
    let t = fallingFact(fr(1n, BigInt(d)), side === 'split' ? fr(-1n, BigInt(d)) : fr(1n, BigInt(d)), a);
    if (b === 1) t = polyScale(t, F2);   // C(2,1) = 2
    if (b === 2) t = polyScale(t, F1);   // C(2,2) = 1
    s = polyAdd(s, t);
  }
  return s;
}

function p3m1Poly() { // p^3 - p
  const P = polyP();
  return polyMul(P, polyMul(polyAdd(P, polyNeg(polyC(F1))), polyAdd(P, polyC(F1))));
}

// Burnside numerator on primes p >= 11 (twisted = false) resp. twisted-Burnside
// numerator Sigma_eps (twisted = true). No parabolic term (p > k).
function numerPoly(k, e, twisted) {
  let s = fallingFact(F1, F1, k); // identity, eps = +1
  for (const ds of Object.keys(TAB[k].split)) { const d = +ds;
    if (!e.m1[d]) continue;
    let term = polyMul(cntPoly('split', d), fixPoly(k, 'split', d));
    if (twisted) term = polyScale(term, fr(BigInt(e.epsS[d])));
    s = polyAdd(s, term);
  }
  for (const ds of Object.keys(TAB[k].ns)) { const d = +ds;
    if (!e.p1[d]) continue;
    let term = polyMul(cntPoly('ns', d), fixPoly(k, 'ns', d));
    if (twisted) term = polyScale(term, fr(BigInt(e.epsN[d])));
    s = polyAdd(s, term);
  }
  return s;
}

// Per-class rational polynomials for the three quantities (class r mod MOD[k]).
function quantityPolys(k, r) {
  const e = classEnv89(k, r);
  const D = p3m1Poly();
  const npgl = polyDivExact(numerPoly(k, e, false), D, 'NPGL k=' + k + ' r=' + r);
  const gsplit = polyDivExact(numerPoly(k, e, true), D, 'GSPLIT k=' + k + ' r=' + r);
  return { npgl, gsplit, npsl: polyAdd(npgl, gsplit) };
}

// Divisibility lemma check: every active numerator term is a rational multiple
// of p^3 - p (so the total is too, and per-term quotients are the closed form).
function assertTermDiv(k, log) {
  const D = p3m1Poly();
  const M = MOD[k];
  let checked = 0;
  for (let r = 1; r < M; r++) {
    if (gcdInt(r, M) !== 1) continue;
    const e = classEnv89(k, r);
    for (const ds of Object.keys(TAB[k].split)) { const d = +ds;
      if (!e.m1[d]) continue;
      polyDivExact(polyMul(cntPoly('split', d), fixPoly(k, 'split', d)), D, 'term split d=' + d);
      checked++;
    }
    for (const ds of Object.keys(TAB[k].ns)) { const d = +ds;
      if (!e.p1[d]) continue;
      polyDivExact(polyMul(cntPoly('ns', d), fixPoly(k, 'ns', d)), D, 'term ns d=' + d);
      checked++;
    }
  }
  log.push('divisibility: all ' + checked + ' active class terms (k=' + k + ') exact multiples of p^3-p: OK');
}

// Per-term quotient (the indicator closed form building blocks).
function termQuotients(k, log) {
  const D = p3m1Poly();
  const U = polyDivExact(fallingFact(F1, F1, k), D, 'identity');
  log.push('k=' + k + ' universal part U(p) = C(p+1,' + k + ')/(p^3-p) = ' + fmtPoly(U));
  for (const side of ['split', 'ns']) {
    for (const ds of Object.keys(TAB[k][side])) { const d = +ds;
      const q = polyDivExact(polyMul(cntPoly(side, d), fixPoly(k, side, d)), D, 'q');
      log.push('k=' + k + ' ' + side + ' d=' + d + ' term quotient = ' + fmtPoly(q));
    }
  }
  return U;
}

function polyKey(p) { return p.c.map(f => f.n + '/' + f.d).join(','); }

function divisorsOf(n) { const out = []; for (let i = 1; i <= n; i++) if (n % i === 0) out.push(i); return out; }

// Minimal-period analysis over divisors of MOD[k] (class-wise polynomial
// comparison on the coprime classes; primes p >= 11 exactly hit those).
function periodAnalysis(k, which, log) {
  const M = MOD[k];
  const coprime = [];
  for (let r = 1; r < M; r++) if (gcdInt(r, M) === 1) coprime.push(r);
  const polys = new Map();
  for (const r of coprime) polys.set(r, quantityPolys(k, r)[which]);
  const periods = [];
  for (const T of divisorsOf(M)) {
    let ok = true;
    const fib = new Map();
    for (const r of coprime) { const a = r % T; if (!fib.has(a)) fib.set(a, []); fib.get(a).push(r); }
    for (const rs of fib.values()) {
      const k0 = polyKey(polys.get(rs[0]));
      for (const r of rs) if (polyKey(polys.get(r)) !== k0) { ok = false; break; }
      if (!ok) break;
    }
    if (ok) periods.push(T);
  }
  const Tmin = periods[0];
  if (!periods.every(T => T % Tmin === 0))
    throw new Error('period set not upward closed: ' + JSON.stringify(periods));
  // minimality witnesses: for each prime ell | Tmin, a failing pair for Tmin/ell
  const witnesses = [];
  for (const ell of [2, 3, 7].filter(l => Tmin % l === 0)) {
    const T = Tmin / ell;
    let done = false;
    for (const r of coprime) {
      const r2 = r + T; if (r2 >= M) continue;
      if (gcdInt(r2, M) !== 1) continue;
      if (!polyEq(polys.get(r), polys.get(r2))) {
        const a = polys.get(r), b = polys.get(r2);
        let diff = -1;
        for (let i = 0; i < Math.max(a.c.length, b.c.length); i++)
          if (!fEq(a.c[i] || F0, b.c[i] || F0)) { diff = i; break; }
        witnesses.push('T=' + T + ' fails: r=' + r + ' vs r+=' + T + ' first differ in x^' + diff);
        done = true; break;
      }
    }
    if (!done) throw new Error('no witness for Tmin/' + ell + ' (k=' + k + ' ' + which + ')');
  }
  log.push('k=' + k + ' ' + which + ': coprime classes=' + coprime.length +
    ', periods among divisors of ' + M + ' = ' + JSON.stringify(periods) +
    ', MINIMAL PERIOD = ' + Tmin);
  for (const w of witnesses) log.push('  witness ' + w);
  return Tmin;
}

// Collapse: distinct polynomials + coefficient universality.
function collapseAnalysis(k, which, log) {
  const M = MOD[k];
  const seen = new Map(); // key -> first r
  let maxDeg = -1;
  const coeffs = []; // per class: array of Frac
  for (let r = 1; r < M; r++) {
    if (gcdInt(r, M) !== 1) continue;
    const poly = quantityPolys(k, r)[which];
    seen.set(polyKey(poly), (seen.get(polyKey(poly)) || []).concat([r]));
    coeffs.push(poly.c);
    if (poly.c.length - 1 > maxDeg) maxDeg = poly.c.length - 1;
  }
  // coefficient universality from the top
  let uni = [];
  for (let i = maxDeg; i >= 0; i--) {
    let same = true;
    for (const c of coeffs) if (!fEq(c[i] || F0, (coeffs[0][i] || F0))) { same = false; break; }
    if (same) uni.push(i); else break;
  }
  log.push('k=' + k + ' ' + which + ': distinct polynomials=' + seen.size +
    ' (of ' + coeffs.length + ' coprime classes), degree=' + maxDeg +
    ', universal coefficients x^' + uni.join(',x^') + ' downward');
  let i = 0;
  for (const rs of seen.values()) {
    log.push('  poly#' + (i++) + ' [r=' + rs[0] + ', ' + rs.length + ' classes]: ' +
      fmtPoly(quantityPolys(k, rs[0])[which]));
  }
  return seen;
}

// Symbolic cross-check against K1560 Lemma E (even k never full split) and
// Theorem B (odd k full split iff 2^(v2(k-1)+1) | q-1; k=9: 16 | p-1).
// Full split <=> G_split = N_PGL as polynomials on the class.
function fullSplitCheck(k, log) {
  const M = MOD[k];
  const full = [];
  for (let r = 1; r < M; r++) {
    if (gcdInt(r, M) !== 1) continue;
    const q = quantityPolys(k, r);
    if (polyEq(q.npgl, q.gsplit)) full.push(r);
  }
  if (k === 8) {
    if (full.length) throw new Error('k=8 full-split classes found (Lemma E violation)');
    log.push('k=8 Lemma E symbolic confirmation: no class has G_split = N_PGL (even k never full split)');
  } else {
    const expect = [];
    for (let r = 1; r < M; r++) if (gcdInt(r, M) === 1 && (r - 1) % 16 === 0) expect.push(r);
    const ok = full.length === expect.length && full.every((v, i) => v === expect[i]);
    if (!ok) throw new Error('k=9 full-split class set mismatch vs Theorem B (16|p-1)');
    log.push('k=9 Theorem B symbolic confirmation: G_split = N_PGL exactly on the ' + expect.length +
      ' classes with 16 | p-1 (full split)');
  }
}

// k=9 d=3 complementarity (w87 §4): [3|p-1]+[3|p+1] = 1 on primes, and the
// split/ns d=3 quotients share their top coefficients.
function complementarity9(log) {
  const D = p3m1Poly();
  const qs = polyDivExact(polyMul(cntPoly('split', 3), fixPoly(9, 'split', 3)), D, 'q');
  const qn = polyDivExact(polyMul(cntPoly('ns', 3), fixPoly(9, 'ns', 3)), D, 'q');
  log.push('k=9 split d=3 quotient = ' + fmtPoly(qs));
  log.push('k=9 ns    d=3 quotient = ' + fmtPoly(qn));
  let shared = 0;
  for (let i = Math.max(qs.c.length, qn.c.length) - 1; i >= 0; i--) {
    if (fEq(qs.c[i] || F0, qn.c[i] || F0)) shared++; else break;
  }
  log.push('k=9 d=3 complementarity: top ' + shared + ' coefficient(s) identical (w87 claim: the x^2 coeff 1/162 agrees, so the d=3 x^2 part is class-independent via [3|p-1]+[3|p+1]=1)');
  if (shared < 1) throw new Error('complementarity: x^2 coefficients disagree');
}

function deriveMode(log) {
  for (const k of [8, 9]) {
    log.push('==== k=' + k + ' (modulus ' + MOD[k] + ') ====');
    assertTermDiv(k, log);
    termQuotients(k, log);
    for (const which of ['npgl', 'gsplit', 'npsl']) {
      periodAnalysis(k, which, log);
      collapseAnalysis(k, which, log);
    }
    if (k === 9) complementarity9(log);
    fullSplitCheck(k, log);
    // sample class table (first 6 coprime classes) for the record
    const M = MOD[k];
    let shown = 0;
    for (let r = 1; r < M && shown < 6; r++) {
      if (gcdInt(r, M) !== 1) continue;
      const q = quantityPolys(k, r);
      log.push('r=' + r + ' (mod ' + M + '): NPGL=' + fmtPoly(q.npgl) + ' | GSPLIT=' + fmtPoly(q.gsplit));
      shown++;
    }
  }
  return log;
}

function verifyMode(log) {
  // 1. w87 published representative values (prime rows only; q=25,49,121 are
  //    prime powers outside the prime quasipolynomial's scope p >= 11).
  const PUB = {
    8: [[13, 5, 7, 2], [17, 17, 27, 10], [29, 289, 531, 242]],
    9: [[13, 3, 5, 2], [17, 17, 34, 17], [29, 629, 1255, 626], [41, 6606, 13211, 6605]]
  };
  for (const k of [8, 9]) {
    for (const [p, nP, nS, gS] of PUB[k]) {
      const cc = closedCounts(p, k, p);
      if (cc.fail || cc.nPGL !== BigInt(nP) || cc.nPSL !== BigInt(nS) || cc.gsplit !== BigInt(gS))
        throw new Error('closedCounts disagrees with w87 published q=' + p + ' k=' + k);
      const q = quantityPolys(k, p % MOD[k]);
      const ev = (poly) => fToInt(polyEval(poly, BigInt(p)), 'eval p=' + p);
      if (ev(q.npgl) !== BigInt(nP) || ev(q.gsplit) !== BigInt(gS) || ev(q.npsl) !== BigInt(nS))
        throw new Error('symbolic disagrees with w87 published q=' + p + ' k=' + k);
      log.push('published q=' + p + ' k=' + k + ': NPGL/GSPLIT/NPSL = ' + nP + '/' + gS + '/' + nS + ' OK (both systems)');
    }
  }
  // 2. full prime sweep: symbolic per-class polynomial vs w87 integer implementation
  const LIMIT = 200000;
  const primes = sieve(LIMIT);
  const cache = new Map(); // (k, r) -> polys
  let checks = 0, primeCount = 0;
  for (const p of primes) {
    if (p < 11) continue;
    primeCount++;
    for (const k of [8, 9]) {
      const r = p % MOD[k];
      let q = cache.get(k * 10000 + r);
      if (!q) { q = quantityPolys(k, r); cache.set(k * 10000 + r, q); }
      const cc = closedCounts(p, k, p);
      if (cc.fail) throw new Error('closedCounts fail p=' + p + ' k=' + k + ': ' + cc.fail);
      const evP = fToInt(polyEval(q.npgl, BigInt(p)), 'NPGL p=' + p);
      const evG = fToInt(polyEval(q.gsplit, BigInt(p)), 'GSPLIT p=' + p);
      const evS = fToInt(polyEval(q.npsl, BigInt(p)), 'NPSL p=' + p);
      if (evP !== cc.nPGL || evG !== cc.gsplit || evS !== cc.nPSL)
        throw new Error('symbolic vs w87 mismatch p=' + p + ' k=' + k +
          ': ' + evP + '/' + evG + '/' + evS + ' vs ' + cc.nPGL + '/' + cc.gsplit + '/' + cc.nPSL);
      checks += 3;
    }
  }
  log.push('prime sweep 11 <= p < ' + LIMIT + ': ' + primeCount + ' primes x 2 k x 3 quantities = ' +
    checks + ' symbolic-vs-w87 evaluations, integrality asserted, ALL OK');
  // 3. period re-assertions (same checks as derive, machine-witnessed again)
  const EXPECT = { 8: { npgl: 168, gsplit: 336, npsl: 336 }, 9: { npgl: 504, gsplit: 1008, npsl: 1008 } };
  for (const k of [8, 9]) for (const which of ['npgl', 'gsplit', 'npsl']) {
    const T = periodAnalysis(k, which, []);
    if (T !== EXPECT[k][which])
      throw new Error('period mismatch k=' + k + ' ' + which + ': ' + T + ' != expected ' + EXPECT[k][which]);
  }
  log.push('period re-assertion: NPGL(8)=168, GSPLIT(8)=NPSL(8)=336, NPGL(9)=504, GSPLIT(9)=NPSL(9)=1008 (all with minimality witnesses) OK');
  return log;
}

function run(mode) {
  const log = [];
  const t0 = Date.now();
  if (mode === 'derive') deriveMode(log);
  else if (mode === 'verify') verifyMode(log);
  else throw new Error('unknown mode ' + mode);
  log.push('total ' + (Date.now() - t0) + 'ms');
  return log.join('\n');
}
module.exports = { run };
if (require.main === module) {
  const mode = process.argv[2] || 'derive';
  const out = run(mode);
  const fs = require('fs');
  const p = 'outputs/w89_' + mode + '.txt';
  fs.writeFileSync(p, out + '\n');
  console.log(out);
  console.log('[written to ' + p + ']');
}
