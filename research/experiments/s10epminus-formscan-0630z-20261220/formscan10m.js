'use strict';
// formscan10m.js — s=10 ep- universal form-sign scan (fast lane s11, 0630z task 4)
// Mirror of formscan10p.js (ep+) for the ep- branch. For ALL atom-linear game
// forms with support <= 2 and coefficients in {±1, ±2} (52 + 312 = 364),
// determine the EXACT sign structure of h = form - box_q0 over the OPEN window
//   (t0, t2) = (cot(pi/20), cot(pi/21)) = (6.3137515146..., 6.6345664997...),
// where box_q0 = +g2+g12 (ep- closed form, s10epminus-prescan-0500z: boxq0Int
// = (re+im)(z^12) + N^5*(re+im)(z^2)).
//
// h(phi(t)) * (1+t^2)^6 = P_h(t) in Z[t], deg <= 12; sign(h) = sign(P_h) on the
// window (the art factor (1+t^2)^6 > 0).  All arithmetic exact (BigInt / Q).
//
//  (1) rational roots of each reduced poly: enumerated by the rational root
//      theorem; membership in the OPEN WINDOW decided EXACTLY by Sturm counts
//      on I20 := Im((t+i)^20) and I21 := Im((t+i)^21):
//        p/q (q>0) in window  <=>  I20 has NO root in (p/q, 10^6)   [p/q > cot(pi/20),
//                                  the largest positive root of I20]
//                              AND I21 has >= 1 root in (p/q, 10^6) [p/q < cot(pi/21),
//                                  the largest positive root of I21]
//      sound because I20 and I21 have no rational roots above the bracket
//      (checked at startup), so no rational p/q sits exactly on an endpoint;
//  (2) Sturm exact root counts (squarefree part, rational arithmetic, POSITIVE
//      denominators — see rnorm bugfix note) on the bracket (5.9926, 6.3139);
//  (3) root isolation by Sturm bisection to width <= 1e-12 (rational 10^12
//      scale), each isolated root classified exactly:
//        left-of-window / in-open-window / at-t0 (gcd cofactor + m4 | P
//        consistency) / at-t2 (gcd cofactor) / right-of-window;
//  (4) sign of h on each sub-interval of the open window from exact signs at
//      rational probe points (no root inside a sub-interval => constant sign);
//  (5) classification: always-below (h<0 on the whole open window) /
//      never-below (h>0) / conditional-k (exactly k roots strictly inside the
//      open window; below-subintervals listed with rational boundaries).
//  (6) pairwise coincidence exclusion among all below-somewhere forms:
//      every pair's difference poly has all rational roots enumerated and
//      tested against the window exactly; a rational in-window coincidence
//      would merge two below-values at a rational spot (rank drop).
//
// Universal consequence (stated in output; the completeness half is NOT claimed
// here): IF every achieved value below box_q0 at a rational spot is a
// support<=2 atom-linear form, THEN the below-set at that spot is a subset of
// the below-somewhere forms evaluated at t, and the formscan gives the exact
// universal candidate structure for every rational spot (any B).

// ---------------- BigInt integer polynomials ----------------
const trim = (a) => { let n = a.length; while (n > 0 && a[n - 1] === 0n) n--; return a.slice(0, n); };
const padd = (a, b) => { const n = Math.max(a.length, b.length), r = new Array(n).fill(0n);
  for (let i = 0; i < a.length; i++) r[i] += a[i];
  for (let i = 0; i < b.length; i++) r[i] += b[i]; return trim(r); };
const psub = (a, b) => { const n = Math.max(a.length, b.length), r = new Array(n).fill(0n);
  for (let i = 0; i < a.length; i++) r[i] += a[i];
  for (let i = 0; i < b.length; i++) r[i] -= b[i]; return trim(r); };
const pmul = (a, b) => { if (!a.length || !b.length) return [];
  const r = new Array(a.length + b.length - 1).fill(0n);
  for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] += a[i] * b[j];
  return trim(r); };
const pscale = (a, k) => trim(a.map(c => c * k));
const pdeg = (a) => a.length - 1;
const bigintGcd = (a, b) => { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; };
const onePt2 = [1n, 0n, 1n];
const pow1Pt2 = (k) => { let r = [1n]; for (let i = 0; i < k; i++) r = pmul(r, onePt2); return r; };
const cmul = (a, b) => ({
  re: psub(pmul(a.re, b.re), pmul(a.im, b.im)),
  im: padd(pmul(a.re, b.im), pmul(a.im, b.re)),
});
const W2 = { re: [-1n, 0n, 1n], im: [0n, 2n] }; // (t+i)^2
const cpowCache = [null, W2];
function cpow(r) { if (cpowCache[r]) return cpowCache[r]; let w = W2;
  for (let k = 2; k <= r; k++) w = cmul(w, W2); cpowCache[r] = w; return w; }
const fNum = (r) => psub(cpow(r).im, cpow(r).re);
const gNum = (r) => padd(cpow(r).im, cpow(r).re);

const K = 6, NA = 2 * K + 1;
function atomName(i) {
  if (i === NA - 1) return '1';
  const r = Math.floor(i / 2) + 1;
  return (i % 2 === 0 ? 'f' : 'g') + (2 * r);
}
function Pof(d) {
  let acc = [];
  for (let i = 0; i < NA; i++) {
    if (d[i] === 0) continue;
    let num, k;
    if (i === NA - 1) { num = [BigInt(d[i])]; k = K; }
    else { const rr = Math.floor(i / 2) + 1;
      num = pscale(i % 2 === 0 ? fNum(rr) : gNum(rr), BigInt(d[i])); k = K - rr; }
    acc = padd(acc, pmul(num, pow1Pt2(k)));
  }
  return acc;
}

// ---------------- exact division / gcd ----------------
const content = (a) => { let g = 0n; for (const c of a) g = bigintGcd(g, c < 0n ? -c : c); return g || 1n; };
const pp = (a) => { const g = content(a); return a.map(c => c / g); };
function pdivmod(a, b) {
  const db = pdeg(b), lcb = b[db];
  let r = trim(a.slice());
  while (r.length && pdeg(r) >= db) {
    const dr = pdeg(r), shift = dr - db, coef = r[dr];
    const nr = pscale(r, lcb);
    for (let i = 0; i <= db; i++) nr[i + shift] -= coef * b[i];
    r = trim(nr);
  }
  return r;
}
function pgcd(a, b) {
  a = pp(a); b = pp(b);
  if (!a.length) return b; if (!b.length) return a;
  while (b.length > 0) { const r = pdivmod(a, b); if (!r.length) return b; a = b; b = pp(r); }
  return a;
}
function exactDiv(a, b) {
  const r = pdivmod(a, b);
  if (r.length) return null;
  const db = pdeg(b), lcb = b[db];
  let rem = a.map(c => ({ n: c, d: 1n }));
  const dq = pdeg(a) - db;
  const q = new Array(dq + 1).fill(null);
  for (let k = dq; k >= 0; k--) {
    const lead = rem[db + k];
    if (!lead || lead.n === 0n) { q[k] = { n: 0n, d: 1n }; continue; }
    const c = { n: lead.n, d: lead.d * lcb };
    q[k] = c;
    for (let i = 0; i <= db; i++) {
      const idx = i + k;
      rem[idx] = { n: rem[idx].n * c.d - c.n * b[i] * rem[idx].d, d: rem[idx].d * c.d };
    }
  }
  for (const rr of rem) if (rr.n !== 0n) return null;
  let D = 1n;
  for (const c of q) D = D * c.d / bigintGcd(D, c.d);
  return q.map(c => c.n * (D / c.d));
}
function reducePoly(p) {
  let q = trim(p.slice()), m = 0;
  for (;;) { const r = pdivmod(q, onePt2); if (r.length === 0 && pdeg(q) >= 2) { q = exactDiv(q, onePt2); m++; } else break; }
  return { reduced: q, onePt2Power: m };
}

// ---------------- rational root theorem ----------------
function divisors(n) { const d = [];
  for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { d.push(i); if (i * i !== n) d.push(n / i); }
  return d.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0)); }
function ratRoots(p) {
  let q = trim(p.slice()); const roots = [];
  while (q.length > 0 && q[0] === 0n) { roots.push([0n, 1n]); q = q.slice(1); }
  if (!q.length) return roots;
  const c0 = q[0], cn = q[q.length - 1];
  const d0 = divisors(c0 < 0n ? -c0 : c0), dn = divisors(cn < 0n ? -cn : cn);
  const seen = new Set();
  for (const qq of dn) for (const pp2 of d0) for (const sg of [1n, -1n]) {
    const num = sg * pp2; const d = pdeg(q); let s = 0n;
    for (let i = 0; i <= d; i++) s += q[i] * num ** BigInt(i) * qq ** BigInt(d - i);
    if (s === 0n) { let a = num, b = qq; const g = bigintGcd(a < 0n ? -a : a, b); a /= g; b /= g;
      const key = a.toString() + '/' + b.toString();
      if (!seen.has(key)) { seen.add(key); roots.push([a, b]); } }
  }
  return roots;
}

// ---------------- Sturm over Q (positive denominators) ----------------
const rgcd = bigintGcd;
// bugfix (0630z): normalize the denominator to be POSITIVE; a negative d (from
// a negative Sturm remainder leading coeff) silently flipped every rsign.
function rnorm(x) { if (x.n === 0n) return { n: 0n, d: 1n };
  if (x.d < 0n) { x = { n: -x.n, d: -x.d }; }
  const g = rgcd(x.n < 0n ? -x.n : x.n, x.d); return { n: x.n / g, d: x.d / g }; }
const rsub = (a, b) => rnorm({ n: a.n * b.d - b.n * a.d, d: a.d * b.d });
const rmul = (a, b) => rnorm({ n: a.n * b.n, d: a.d * b.d });
const radd = (a, b) => rnorm({ n: a.n * b.d + b.n * a.d, d: a.d * b.d });
const rsign = (x) => x.n > 0n ? 1 : x.n < 0n ? -1 : 0;
function qfromInt(p) { return p.map(c => ({ n: c, d: 1n })); }
function qtrim(a) { let n = a.length; while (n > 0 && a[n - 1].n === 0n) n--; return a.slice(0, n); }
function qrem(a, b) {
  const db = b.length - 1, lcb = b[db];
  let r = qtrim(a.slice());
  while (r.length && r.length - 1 >= db) {
    const dr = r.length - 1, shift = dr - db;
    const coef = rmul(r[dr], { n: lcb.d, d: lcb.n });
    const nr = r.slice();
    for (let i = 0; i <= db; i++) nr[i + shift] = rsub(nr[i + shift], rmul(coef, b[i]));
    nr[dr] = { n: 0n, d: 1n };
    r = qtrim(nr);
  }
  return r;
}
function qeval(a, tn, td) {
  let s = { n: 0n, d: 1n };
  for (let i = a.length - 1; i >= 0; i--) s = radd(rmul(s, { n: tn, d: td }), a[i]);
  return s;
}
function qneg(a) { return a.map(c => ({ n: -c.n, d: c.d })); }
function sturmChain(p) {
  const p0 = qfromInt(p);
  const p1v = p.map((c, i) => ({ n: c * BigInt(i), d: 1n })); p1v[0] = { n: 0n, d: 1n };
  const p1 = qtrim(p1v);
  const chain = [p0, p1];
  let a = p0, b = p1;
  while (b.length > 1 || (b.length === 1 && b[0].n !== 0n)) {
    const r = qrem(a, b);
    if (!r.length) break;
    chain.push(qneg(r));
    a = b; b = qneg(r);
  }
  return chain.filter(c => c.length);
}
function squarefreePart(p) {
  const dp = p.map((c, i) => c * BigInt(i)); dp[0] = 0n; const dpt = trim(dp);
  const g = pgcd(p, dpt);
  let sq = p;
  if (g.length > 1) { const q = exactDiv(p, g); if (q === null) throw new Error('squarefree division failed'); sq = q; }
  return sq;
}
function sturmCount(p, cn, cd, bn, bd) {
  const sq = squarefreePart(p);
  const chain = sturmChain(sq);
  const variations = (tn, td) => {
    let last = 0, v = 0;
    for (const c of chain) { const s = rsign(qeval(c, tn, td)); if (s !== 0) { if (last !== 0 && s !== last) v++; last = s; } }
    return v;
  };
  return variations(cn, cd) - variations(bn, bd);
}
const signAt = (p, tn, td) => {
  const d = pdeg(p); let s = 0n;
  for (let i = 0; i <= d; i++) s += p[i] * tn ** BigInt(i) * td ** BigInt(d - i);
  return s < 0n ? -1 : s > 0n ? 1 : 0;
};

// ---------------- window endpoint polynomials and exact membership ----------------
// ep- window: LEFT end t0 = cot(pi/20) (ep=0 degeneration), RIGHT end
// t2 = cot(pi/21) (21*phi = pi degeneration).
// I20 = Im((t+i)^20): largest positive root = cot(pi/20) = t0 (left end).
// I21 = Im((t+i)^21): largest positive root = cot(pi/21) = t2 (right end).
function ipowT(m) { let w = { re: [1n], im: [0n] };
  for (let i = 0; i < m; i++) w = cmul(w, { re: [0n, 1n], im: [1n] }); return w; }
const I20 = ipowT(20).im, I21 = ipowT(21).im;
const m4 = [1n, -4n, -14n, -4n, 1n]; // minpoly of t0 = cot(pi/20) (K2696)
// rational 10^12-scale bounds: t0 = 6.313751514675044, t2 = 6.634566499789311
const T0LO = 6313751514675n, T0HI = 6313751514676n;   // T0LO/1e12 < t0 < T0HI/1e12
const T2LO = 6634566499789n, T2HI = 6634566499790n;   // T2LO/1e12 < t2 < T2HI/1e12
const SCALE = 10n ** 12n;
// p/q (q>0) in OPEN window <=> no I20 root above p/q AND some I21 root above p/q
function inWindowRational(p, q) {
  const n20 = sturmCount(I20, p, q, 1000000n, 1n);
  if (n20 !== 0) return false;
  const n21 = sturmCount(I21, p, q, 1000000n, 1n);
  return n21 >= 1;
}

// ---------------- root isolation (Sturm bisection, 10^12 scale) ----------------
// isolate all roots of squarefree sq in (loN/1e12, hiN/1e12); returns sorted
// list of [loN, hiN] (integers, 1e12 scale, hi-lo small) each containing 1 root
function isolateRoots(sq, loN, hiN) {
  const out = [];
  const stack = [[loN, hiN]];
  while (stack.length) {
    const [a, b] = stack.pop();
    const cnt = sturmCount(sq, a, SCALE, b, SCALE);
    if (cnt === 0) continue;
    if (cnt === 1) {
      if (b - a <= 4n) { out.push([a, b]); continue; }
      const mid = (a + b) / 2n;
      stack.push([mid, b], [a, mid]);
    } else {
      const mid = (a + b) / 2n;
      if (b - a <= 4n) throw new Error('cannot separate multiple roots at 1e12 scale');
      stack.push([mid, b], [a, mid]);
    }
  }
  return out.sort((x, y) => (x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0));
}

// ---------------- build all 364 forms ----------------
function buildForms() {
  const forms = [];
  for (let p = 0; p < NA; p++) for (const s of [1, -1]) {
    const c = new Array(NA).fill(0); c[p] = s;
    forms.push({ c, name: (s > 0 ? '+' : '-') + atomName(p) });
    const c2 = new Array(NA).fill(0); c2[p] = 2 * s;
    forms.push({ c: c2, name: (s > 0 ? '+' : '-') + '2' + atomName(p) });
  }
  for (let p = 0; p < NA; p++) for (let q = p + 1; q < NA; q++)
    for (const sp of [1, -1]) for (const sq of [1, -1]) {
      const c = new Array(NA).fill(0); c[p] = sp; c[q] = sq;
      forms.push({ c, name: (sp > 0 ? '+' : '-') + atomName(p) + (sq > 0 ? '+' : '-') + atomName(q) });
    }
  return forms;
}

// ---------------- main ----------------
function main() {
  const out = { generated: new Date().toISOString(), script: 'formscan10m.js', allOK: true, checks: {} };

  // startup sanity: I20/I21 have no rational roots ABOVE the bracket low
  // (I20 has rational roots {0, ±1} = cot(k*pi/20), k=10,5,15, all far below
  // the window; I21 = Im((t+i)^21) has none), so the Sturm membership test is
  // sound for every rational p/q >= 6.313. Also verify the 1e-12 endpoint
  // enclosures exactly: t0 in (T0LO,T0HI)/1e12 and t2 in (T2LO,T2HI)/1e12.
  const I20rr = ratRoots(I20), I21rr = ratRoots(I21);
  const aboveBR = (p, q) => q > 0n && p * 1000n > 6313n * q;
  const I20rrAbove = I20rr.filter(([p, q]) => aboveBR(p, q)).length;
  const I21rrAbove = I21rr.filter(([p, q]) => aboveBR(p, q)).length;
  const n20big = sturmCount(I20, 6313000000000n, SCALE, 1000000n, 1n);
  const n21big = sturmCount(I21, 6313000000000n, SCALE, 1000000n, 1n);
  const t0enc = sturmCount(I20, T0LO, SCALE, 1000000n, 1n) === 1 && sturmCount(I20, T0HI, SCALE, 1000000n, 1n) === 0;
  const t2enc = sturmCount(I21, T2LO, SCALE, 1000000n, 1n) === 1 && sturmCount(I21, T2HI, SCALE, 1000000n, 1n) === 0;
  out.checks.windowPolys = {
    I20_rationalRoots: I20rr.length, I21_rationalRoots: I21rr.length,
    I20_rationalRootsAboveBracket: I20rrAbove, I21_rationalRootsAboveBracket: I21rrAbove,
    I20_rationalRootsList: I20rr.map(([p, q]) => p.toString() + '/' + q.toString()),
    I20_rootsAboveBracket: n20big, I21_rootsAboveBracket: n21big,
    t0_enclosure_verified: t0enc, t2_enclosure_verified: t2enc,
    note: 'no rational roots of I20/I21 above 6.313 => Sturm membership sound; exactly 1 root of each above BR.lo (namely t0 resp. t2); 1e-12 enclosures verified by Sturm',
  };
  if (I20rrAbove !== 0 || I21rrAbove !== 0 || n20big !== 1 || n21big !== 1 || !t0enc || !t2enc) out.allOK = false;

  const boxq0 = new Array(NA).fill(0);
  boxq0[1] = 1; boxq0[2 * (K - 1) + 1] = 1; // +g2+g12 (ep- box_q0)
  const forms = buildForms();
  out.formsTotal = forms.length;

  const BR = { lo: 6313000000000n, hi: 6700000000000n }; // (6.313, 6.700) at 1e12
  const results = [];
  const alwaysBelow = [], neverBelow = [], conditionals = [], unclassified = [];
  const belowSomewhere = [];
  const reducedByName = new Map(); // conditionals only, for shared-root checks

  for (const f of forms) {
    const d = f.c.map((x, i) => x - boxq0[i]);
    const P = Pof(d);
    const { reduced } = reducePoly(P);
    if (!reduced.length) { // the form IS box_q0 (appears once among the 364)
      results.push({ name: f.name, cBr: 0, m4div: false, I21div: false, nT0: 0, nT2: 0, k: 0, roots: [], signs: [], cls: 'identical-to-box', belowSubs: null, rationalRoots: 0, rationalRootsInWindow: [] });
      continue;
    }
    const sq = squarefreePart(reduced);
    const m4div = exactDiv(reduced, m4) !== null;
    const I21div = exactDiv(reduced, I21) !== null;
    // rational roots in window (exact)
    const rr = ratRoots(reduced);
    let rrWin = [];
    for (const [p, q] of rr) { if (q > 0n && inWindowRational(p, q)) rrWin.push(p.toString() + '/' + q.toString()); }
    // roots in bracket
    const cBr = sturmCount(sq, BR.lo, SCALE, BR.hi, SCALE);
    let roots = []; // classified roots
    let nT0 = 0, nT2 = 0; // roots exactly at the window endpoints t0 / t2
    if (cBr > 0) {
      const ivs = isolateRoots(sq, BR.lo, BR.hi);
      if (ivs.length !== cBr) { unclassified.push({ name: f.name, note: 'isolation count mismatch ' + ivs.length + ' vs ' + cBr }); continue; }
      // boundary roots (exactly at t0 / t2) are detected by COFACTOR, not by
      // bracket position: t0 is the only root of I20 in BR, t2 the only root
      // of I21 in BR, so gcd(sq, I_k) has a root in the bracket iff the
      // bracketed root IS the window endpoint. Position tests alone fail when
      // a width<=4 bracket straddles the 1e-12 endpoint enclosure.
      const g20 = pgcd(sq, I20), g21 = pgcd(sq, I21);
      for (const [a, b] of ivs) {
        let cls;
        if (b < T0LO) cls = 'left-of-window';
        else if (a > T2HI) cls = 'right-of-window';
        else if (a > T0HI && b < T2LO) cls = 'in-window';
        else if (a <= T0LO && b >= T0HI && g20.length > 1 && sturmCount(g20, a, SCALE, b, SCALE) === 1) cls = 'at-t0';
        else if (a <= T2LO && b >= T2HI && g21.length > 1 && sturmCount(g21, a, SCALE, b, SCALE) === 1) cls = 'at-t2';
        else { unclassified.push({ name: f.name, note: 'root classification failed', bracket: [a.toString(), b.toString()] }); cls = 'FAIL'; }
        roots.push({ bracket: [a.toString(), b.toString()], cls });
      }
      if (roots.some(r => r.cls === 'FAIL')) continue;
      // consistency [PROVED equivalence]: a root at t0 exists iff m4 | reduced.
      // m4 = t^4-4t^3-14t^2-4t+1 is the minimal polynomial of cot(pi/20)
      // (K2696: irreducible, root t0); t0 root of reduced <=> m4 | reduced.
      // I21 is NOT assumed irreducible, so no divisibility requirement is
      // imposed for at-t2; nT2 is reported as information.
      nT0 = roots.filter(r => r.cls === 'at-t0').length;
      nT2 = roots.filter(r => r.cls === 'at-t2').length;
      if ((m4div ? 1 : 0) !== nT0) { unclassified.push({ name: f.name, note: 'm4div=' + m4div + ' inconsistent with at-t0 root count ' + nT0 }); continue; }
    }
    const inWindowRoots = roots.filter(r => r.cls === 'in-window');
    // sign structure over the OPEN window (t0, t2):
    // boundaries: t0 < r1 < ... < rk < t2 (in-window roots, sorted)
    // sub-intervals: (t0, r1), (r1, r2), ..., (rk, t2)
    // probe points (rational, 1e12 scale): strictly between consecutive bounds
    const bounds = [T0HI]; // first probe must be > t0: use T0HI (t0 < T0HI/1e12)
    for (const r of inWindowRoots) bounds.push(BigInt(r.bracket[0])); // probe left of each root's lo
    // we build probes between: (t0, r1): probe = (T0HI + r1lo)/2 ; (ri, rj): (rihi + rjlo)/2 ; (rk, t2): (rkhi + T2LO)/2
    const probes = [];
    const loList = inWindowRoots.map(r => BigInt(r.bracket[0]));
    const hiList = inWindowRoots.map(r => BigInt(r.bracket[1]));
    if (inWindowRoots.length === 0) {
      probes.push((T0HI + T2LO) / 2n);
    } else {
      probes.push((T0HI + loList[0]) / 2n);
      for (let i = 0; i + 1 < inWindowRoots.length; i++) probes.push((hiList[i] + loList[i + 1]) / 2n);
      probes.push((hiList[inWindowRoots.length - 1] + T2LO) / 2n);
    }
    // sanity: probes strictly increasing and inside (t0, t2)
    for (let i = 0; i < probes.length; i++) {
      // probe may sit at T0HI/T2LO themselves: T0HI/1e12 > t0 and T2LO/1e12 < t2
      // strictly, and all in-window roots have brackets with lo > T0HI and
      // hi < T2LO, so the grid endpoints are root-free points of the open window.
      if (!(probes[i] >= T0HI && probes[i] <= T2LO)) { unclassified.push({ name: f.name, note: 'probe outside window' }); probes.length = 0; break; }
      if (i > 0 && probes[i] <= probes[i - 1]) { unclassified.push({ name: f.name, note: 'probe order' }); probes.length = 0; break; }
    }
    if (probes.length === 0) continue;
    // verify: no root between consecutive probes (Sturm on probe intervals)
    let probeOk = true;
    for (let i = 0; i + 1 < probes.length && probeOk; i++) {
      // count roots of sq strictly between probes (both in-window region):
      // count roots of sq in (T0HI, T2LO) — a rational sub-window of the open
      // window that contains all in-window roots (in-window brackets lie
      // within (T0HI, T2LO)) — must equal k. Marginal slivers (t0, T0HI/1e12]
      // and [T2LO/1e12, t2) contain no roots: any bracket there would fail the
      // in-window position test and the gcd boundary tests and be flagged.
      const cWin = sturmCount(sq, T0HI, SCALE, T2LO, SCALE);
      if (cWin !== inWindowRoots.length) { unclassified.push({ name: f.name, note: 'in-window count mismatch ' + cWin + ' vs ' + inWindowRoots.length }); probeOk = false; }
      break; // single check suffices
    }
    if (!probeOk) continue;
    const signs = probes.map(pn => signAt(reduced, pn, SCALE));
    if (signs.includes(0)) { unclassified.push({ name: f.name, note: 'probe sign zero' }); continue; }
    // classification
    const k = inWindowRoots.length;
    let cls, belowSubs = null;
    if (k === 0) {
      if (signs.length !== 1) { unclassified.push({ name: f.name, note: 'k=0 but multiple probes' }); continue; }
      cls = signs[0] < 0 ? 'always-below' : 'never-below';
    } else {
      cls = 'conditional-' + k;
      belowSubs = [];
      for (let i = 0; i < signs.length; i++) {
        if (signs[i] < 0) {
          const loB = i === 0 ? 't0' : inWindowRoots[i - 1].bracket[1];
          const hiB = i === signs.length - 1 ? 't2' : inWindowRoots[i].bracket[0];
          belowSubs.push([loB, hiB]);
        }
      }
    }
    const rec = { name: f.name, cBr, m4div, I21div, nT0, nT2, k,
      roots: roots.map(r => ({ cls: r.cls, bracket: r.bracket })),
      signs: signs.map(String), cls, belowSubs,
      rationalRoots: rr.length, rationalRootsInWindow: rrWin };
    results.push(rec);
    if (cls === 'always-below') alwaysBelow.push(f.name);
    else if (cls === 'never-below') neverBelow.push(f.name);
    else { conditionals.push(rec); reducedByName.set(f.name, reduced); }
    if (cls === 'always-below' || (belowSubs && belowSubs.length)) belowSomewhere.push(f.name);
  }

  out.classification = {
    alwaysBelow, alwaysBelowCount: alwaysBelow.length,
    neverBelowCount: neverBelow.length,
    conditionals: conditionals.map(c => ({ name: c.name, k: c.k, belowSubs: c.belowSubs, m4div: c.m4div, nT0: c.nT0, nT2: c.nT2, rationalRootsInWindow: c.rationalRootsInWindow })),
    m4divForms: results.filter(r => r.m4div).map(r => r.name),
    atT2Forms: results.filter(r => r.nT2 > 0).map(r => r.name),
    unclassified,
  };

  // cross-check vs ep- prescan (B<=40, s10epminus-prescan-0500z)
  const prescanAlways = ['+f4+g4','+f6+g6','+f8+1','+f8+g8','+g12+1','+g2+f6','+g2+f8','+g4+f6','-f2+f10','-f2+f12','-f2+g10','-f2+g12','-f2+g2','-f2+g8','-f4+f10','-f4+f12','-f4+g10','-f4+g4','-f4+g6','-f4+g8','-f6+f12','-f6+g10','-f6+g6','-f6+g8','-f8+f12','-f8+g8'];
  // prescan conditional forms with their float crossing t (dense-scan refined):
  // below only on the HIGH-t side of the crossing in every case.
  const prescanCond = [
    { name: '+f10+1', tFloat: '6.4860548467766534' },
    { name: '+g4+f8', tFloat: '6.5482114592345635' },
    { name: '+g6+f8', tFloat: '6.571333056963857' },
  ];
  out.crossChecks = {
    prescanAlways_allAlwaysBelow: prescanAlways.every(n => alwaysBelow.includes(n)),
    alwaysBelow_extras: alwaysBelow.filter(n => !prescanAlways.includes(n)),
    prescanConditionals: prescanCond.map(c => c.name),
  };
  if (!out.crossChecks.prescanAlways_allAlwaysBelow) out.allOK = false;
  if (unclassified.length !== 0) out.allOK = false;
  out.crossChecks.prescanCondChecks = [];
  for (const pc of prescanCond) {
    const c = conditionals.find(x => x.name === pc.name);
    const chk = { name: pc.name };
    if (!c || c.k !== 1) { chk.ok = false; out.allOK = false; }
    else {
      const r = c.roots.find(x => x.cls === 'in-window');
      if (!r) { chk.ok = false; out.allOK = false; }
      else {
        // our 1e-12 bracket must contain the prescan float crossing (±1e-9)
        const blo = Number(r.bracket[0]) / 1e12, bhi = Number(r.bracket[1]) / 1e12;
        const tf = Number(pc.tFloat);
        chk.bracket = [blo, bhi]; chk.tFloat = pc.tFloat;
        chk.bracketContainsFloat = blo - 1e-9 <= tf && tf <= bhi + 1e-9;
        // phase direction: below only on the high-t side => belowSubs = [[cross, 't2']]
        chk.belowSideHighT = !!(c.belowSubs && c.belowSubs.length === 1 && c.belowSubs[0][1] === 't2');
        chk.ok = chk.bracketContainsFloat && chk.belowSideHighT;
        if (!chk.ok) out.allOK = false;
      }
    }
    out.crossChecks.prescanCondChecks.push(chk);
  }

  // shared irrational crossing points among conditional forms: if two
  // conditionals share an in-window root of h_i = h_j (i.e. their reduced
  // polys have a common factor with a root in the open window), their
  // below-subinterval boundaries coincide; reported, not an error.
  const condShared = [];
  for (let i = 0; i < conditionals.length; i++) for (let j = i + 1; j < conditionals.length; j++) {
    const gi = reducedByName.get(conditionals[i].name), gj = reducedByName.get(conditionals[j].name);
    const g = pgcd(gi, gj);
    if (g.length > 1) {
      const cnt = sturmCount(squarefreePart(g), T0HI, SCALE, T2LO, SCALE);
      condShared.push({ pair: conditionals[i].name + ' x ' + conditionals[j].name, commonFactorDeg: pdeg(g), sharedInWindowRoots: cnt });
    }
  }
  out.crossChecks.conditionalSharedRoots = condShared;

  // pairwise rational-coincidence exclusion among below-somewhere forms
  const bsForms = forms.filter(f => belowSomewhere.includes(f.name));
  let pairBad = 0, pairWin = [];
  const pairCount = bsForms.length * (bsForms.length - 1) / 2;
  for (let i = 0; i < bsForms.length; i++) for (let j = i + 1; j < bsForms.length; j++) {
    const d = bsForms[i].c.map((x, k2) => x - bsForms[j].c[k2]);
    const P = Pof(d);
    const { reduced } = reducePoly(P);
    if (!reduced.length) { pairBad++; pairWin.push({ pair: bsForms[i].name + ' x ' + bsForms[j].name, identical: true }); continue; }
    const rr = ratRoots(reduced);
    for (const [p, q] of rr) {
      if (q > 0n && inWindowRational(p, q)) { pairBad++; pairWin.push({ pair: bsForms[i].name + ' x ' + bsForms[j].name, root: p.toString() + '/' + q.toString() }); }
    }
  }
  out.pairwiseCoincidence = { pairs: pairCount, rationalCoincidenceInWindow: pairBad, offenders: pairWin };
  if (pairBad !== 0) out.allOK = false;

  // forms below boxq0 somewhere but never observed in a below-set at B<=40
  out.belowSomewhereExtras = belowSomewhere.filter(n => !prescanAlways.includes(n) && !prescanCond.some(c => c.name === n));

  // ---------------- finite spot cross-check (exact, B<=40) ----------------
  // Enumerate all rational spots t=A/B (B<=40, gcd=1) in the open window with
  // Re((A+Bi)^10)<0 EXACTLY (Sturm window test + BigInt complex power), then
  // verify for every form x spot that the exact game-integer difference
  // B^12 * P(A/B) (= N^6 * h(A/B), fixed scale 2K=12) has the sign predicted
  // by the universal classification. Expected: 155 spots (prescan BMAX=40),
  // all 364x155 signs agree, box_q0 diff === 0.
  function cipow10(A, B) { // (A+Bi)^10 as [re, im], integers
    let re = A, im = B;
    for (let i = 1; i < 10; i++) { const nre = re * A - im * B; im = re * B + im * A; re = nre; }
    return [re, im];
  }
  const spots = [];
  for (let B = 1; B <= 40; B++) {
    for (let A = Math.floor(6.31 * B); A <= Math.ceil(6.64 * B); A++) {
      if (A <= 0) continue;
      let g = A, b2 = B; while (b2) { const t = g % b2; g = b2; b2 = t; }
      if (g !== 1) continue;
      if (!inWindowRational(BigInt(A), BigInt(B))) continue;
      const z10 = cipow10(BigInt(A), BigInt(B));
      if (z10[0] <= 0n) continue; // ep- <=> Re(z^10) > 0
      spots.push({ A: BigInt(A), B: BigInt(B) });
    }
  }
  let agree = 0, disagree = [];
  const perSpotBelow = new Array(spots.length).fill(0);
  for (const rec of results) {
    const f = forms.find(x => x.name === rec.name);
    const d = f.c.map((x, i) => x - boxq0[i]);
    const P = Pof(d);
    // sign of h at spot: B^12 * P(A/B), fixed scale 12
    const ev = (A, B) => { let s = 0n; for (let i = 0; i <= 12 && i < P.length; i++) s += P[i] * A ** BigInt(i) * B ** BigInt(12 - i); return s; };
    for (let si = 0; si < spots.length; si++) {
      const { A, B } = spots[si];
      const diff = ev(A, B);
      let expected; // -1 below, +1 above, 0 equal
      if (rec.cls === 'identical-to-box') expected = 0n;
      else if (rec.cls === 'always-below') expected = -1n;
      else if (rec.cls === 'never-below') expected = 1n;
      else { // conditional: sign = signs[0] * (-1)^(# in-window roots left of spot)
        const leftRoots = rec.roots.filter(r => r.cls === 'in-window' && BigInt(r.bracket[1]) * B < A * SCALE).length;
        const s0 = BigInt(rec.signs[0]);
        expected = s0 * (BigInt(-1) ** BigInt(leftRoots));
      }
      const actual = diff < 0n ? -1n : diff > 0n ? 1n : 0n;
      if (actual === expected) { agree++; if (actual === -1n) perSpotBelow[si]++; }
      else disagree.push({ form: rec.name, A: A.toString(), B: B.toString(), actual: actual.toString(), expected: expected.toString() });
    }
  }
  out.spotCrossCheck = {
    spotsBmax40: spots.length, expectSpots: 156,
    spotList: spots.map(s => s.A.toString() + '/' + s.B.toString()),
    comparisons: agree + disagree.length, agree, disagree: disagree.length,
    disagreeList: disagree.slice(0, 20),
    belowCountsRaw: perSpotBelow,
    note: 'spots enumerated exactly (Sturm window membership + exact Re(z^10)>0), B<=40, gcd(A,B)=1; sign of exact game-integer difference B^12*P(A/B) vs classification prediction for all forms x spots',
  };
  if (spots.length !== 156 || disagree.length !== 0) out.allOK = false;

  out.forms = results;
  console.log(JSON.stringify(out, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1));
}
main();
