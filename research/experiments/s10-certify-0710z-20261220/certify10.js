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

// ---------------- certify10: rank-formula certification ----------------
// Chain (all machine-exact):
//  (1) model-point u/v coords are +/- the 13 atoms (each signed atom once) — verified
//      exactly at multiple reference spots; algebraic identity (see README).
//  (2) order10.js: the 325 pairwise signed-atom difference forms have NO roots in either
//      open window => the coordinate order is window-invariant (strict: no ties anywhere).
//  (3) here: for every C(26,5)=65,780 5-subset, the u-extremes / v-extremes are therefore
//      fixed points => us-form / vs-form are fixed forms; scan us-vs (support<=4) for
//      in-window roots => max(us,vs) selection invariant.
//  (4) => the achieved form of every subset is a FIXED form; the achieved form set is
//      window-invariant. Intersect with the K2697/K2698 below-classification =>
//      universal rank formula rank(t) = |achieved below at t| + 1.
const { model_points, cipow } = require('./model.js');

const WINS = {
  epminus: {
    refs: [[13,2],[19,3],[32,5],[45,7]],
    boxC: (() => { const c = new Array(NA).fill(0); c[1] = 1; c[11] = 1; return c; })(), // +g2+g12
    boxName: '+g2+g12',
    lo: 6313751514676n, hi: 6634566499789n, // open window (T0HI, T2LO) at 1e12
    formscan: 'formout_m1.json',
  },
  epplus: {
    refs: [[6,1],[25,4],[31,5],[43,7]],
    boxC: (() => { const c = new Array(NA).fill(0); c[10] = 1; c[11] = 1; return c; })(), // +f12+g12
    boxName: '+f12+g12',
    lo: 5992671458524n, hi: 6313751514675n, // (T1HI, T0LO)
    formscan: 'formscan10p.json',
  },
};

function atomsInt(A, B) {
  const N = BigInt(A * A + B * B);
  const out = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    out.push(np * (im - re)); out.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  out.push(nk);
  return out;
}
function formName(c) {
  const parts = [];
  for (let i = 0; i < NA; i++) {
    if (!c[i]) continue;
    const m = Math.abs(c[i]);
    parts.push((c[i] > 0 ? '+' : '-') + (m === 1 ? '' : m) + atomName(i));
  }
  return parts.join('') || '0';
}
function diffCvec(k1, k2) { // signed atom k1 minus signed atom k2 (k: atom = k>>1, sign = k%2? -1:+1)
  const c = new Array(NA).fill(0);
  c[k1 >> 1] += (k1 % 2 === 0) ? 1 : -1;
  c[k2 >> 1] -= (k2 % 2 === 0) ? 1 : -1;
  return c;
}

function main() {
  const fs = require('fs');
  const out = { generated: new Date().toISOString(), script: 'certify10.js', windows: {}, allOK: true };
  for (const [wn, W] of Object.entries(WINS)) {
    const rec = { refs: W.refs, boxName: W.boxName };
    // (1) mapping verification at multiple spots
    let uAtomGlobal = null, vAtomGlobal = null;
    for (const [A, B] of W.refs) {
      const pts = model_points(K, A, B);
      const atoms = atomsInt(A, B);
      const signedVal = [];
      for (let i = 0; i < NA; i++) for (const s of [1, -1]) signedVal.push(BigInt(s) * atoms[i]);
      const U = [], V = [];
      for (const p of pts) { U.push(p[0] - p[1]); V.push(p[0] + p[1]); }
      const uA = new Array(26).fill(-1), vA = new Array(26).fill(-1);
      let ok = true;
      for (let p = 0; p < 26; p++) {
        for (let k = 0; k < 26; k++) { if (U[p] === signedVal[k]) uA[p] = k; if (V[p] === signedVal[k]) vA[p] = k; }
      }
      if (new Set(uA).size !== 26 || new Set(vA).size !== 26 || new Set(U).size !== 26 || new Set(V).size !== 26) ok = false;
      if (!ok) { rec.mappingOK = false; out.allOK = false; break; }
      if (uAtomGlobal === null) { uAtomGlobal = uA; vAtomGlobal = vA; }
      else if (uA.join() !== uAtomGlobal.join() || vA.join() !== vAtomGlobal.join()) { rec.mappingStable = false; out.allOK = false; }
    }
    rec.mappingOK = rec.mappingOK !== false;
    rec.mappingStable = rec.mappingStable !== false;
    // (3) subset enumeration with fixed extremes
    const [A0, B0] = W.refs[0];
    const pts = model_points(K, A0, B0);
    const atoms = atomsInt(A0, B0);
    const U = [], V = [];
    for (const p of pts) { U.push(p[0] - p[1]); V.push(p[0] + p[1]); }
    const uRank = new Array(26), vRank = new Array(26);
    const ordU = [...Array(26).keys()].sort((a, b) => (U[a] < U[b] ? -1 : 1));
    const ordV = [...Array(26).keys()].sort((a, b) => (V[a] < V[b] ? -1 : 1));
    ordU.forEach((p, r) => uRank[p] = r);
    ordV.forEach((p, r) => vRank[p] = r);
    const uAtom = uAtomGlobal, vAtom = vAtomGlobal;
    const distinct = new Map(); // key -> {usC, vsC, count, signRef}
    let subsets = 0;
    for (let a = 0; a < 22; a++) for (let b = a + 1; b < 23; b++)
      for (let c = b + 1; c < 24; c++) for (let d = c + 1; d < 25; d++)
        for (let e = d + 1; e < 26; e++) {
          subsets++;
          const S = [a, b, c, d, e];
          let umin = S[0], umax = S[0], vmin = S[0], vmax = S[0];
          for (const p of S) {
            if (uRank[p] < uRank[umin]) umin = p;
            if (uRank[p] > uRank[umax]) umax = p;
            if (vRank[p] < vRank[vmin]) vmin = p;
            if (vRank[p] > vRank[vmax]) vmax = p;
          }
          const usC = diffCvec(uAtom[umax], uAtom[umin]);
          const vsC = diffCvec(vAtom[vmax], vAtom[vmin]);
          const key = formName(usC) + '||' + formName(vsC);
          if (!distinct.has(key)) {
            // reference sign of us - vs (exact BigInt at ref spot)
            let usv = 0n, vsv = 0n;
            for (let i = 0; i < NA; i++) { usv += BigInt(usC[i]) * atoms[i]; vsv += BigInt(vsC[i]) * atoms[i]; }
            distinct.set(key, { usC, vsC, count: 0, signRef: usv > vsv ? 1 : usv < vsv ? -1 : 0 });
          }
          distinct.get(key).count++;
        }
    rec.subsets = subsets;
    rec.distinctPairs = distinct.size;
    // Sturm scan of us-vs
    let bad = 0, badList = [];
    for (const [key, d] of distinct) {
      if (d.signRef === 0) { bad++; badList.push({ key, zeroAtRef: true }); continue; }
      const c = d.usC.map((x, i) => x - d.vsC[i]);
      const P = Pof(c);
      const { reduced } = reducePoly(P);
      if (!reduced.length) { bad++; badList.push({ key, identicallyZero: true }); continue; }
      const sq = squarefreePart(reduced);
      const n1 = sturmCount(sq, W.lo, SCALE, W.hi, SCALE);
      if (n1 > 0) { bad++; badList.push({ key, inWindowRoots: n1 }); }
    }
    rec.usVsInWindowRootPairs = bad;
    rec.badPairsAll = badList; // full list
    if (bad > 0) out.allOK = false;
    // (4) achieved form set + stable-producer accounting
    // stable pair := no in-window flip (us-vs has no window roots) OR identical forms.
    // A form with >=1 stable producer is achieved at EVERY spot. Flip pairs only
    // redistribute subsets between two already-achieved forms.
    const flipKeys = new Set(badList.filter(b => b.inWindowRoots).map(b => b.key));
    const achieved = new Map(); // formName -> subset count (ref-side accounting)
    const stableProducers = new Map(); // formName -> # subsets via stable pairs (ref side)
    for (const [key, d] of distinct) {
      const f = d.signRef > 0 ? d.usC : d.vsC;
      const fn = formName(f);
      achieved.set(fn, (achieved.get(fn) || 0) + d.count);
      if (!flipKeys.has(key)) stableProducers.set(fn, (stableProducers.get(fn) || 0) + d.count);
    }
    // flip pairs: check the OTHER-side form also has a stable producer, and that
    // the us-vs polynomial has NO rational root in the open window (so no rational
    // spot sits exactly at a value-coincidence of two distinct forms).
    let flipOtherSideStable = true, flipRationalRoots = 0;
    const flipDetail = [];
    for (const key of flipKeys) {
      const d = distinct.get(key);
      const other = d.signRef > 0 ? d.vsC : d.usC; // form produced on the far side
      const otherName = formName(other);
      if (!stableProducers.has(otherName)) flipOtherSideStable = false;
      const c = d.usC.map((x, i) => x - d.vsC[i]);
      const P = Pof(c);
      const { reduced } = reducePoly(P);
      const rr = ratRoots(reduced);
      for (const [p, q] of rr) {
        if (q > 0n && p * 1n * SCALE > W.lo * q && p * SCALE < W.hi * q) flipRationalRoots++;
      }
      flipDetail.push({ key, other: otherName, otherStable: stableProducers.has(otherName) });
    }
    rec.flipOtherSideStable = flipOtherSideStable;
    rec.flipRationalRootsInWindow = flipRationalRoots;
    rec.formsWithoutStableProducer = [...achieved.keys()].filter(f => !stableProducers.has(f));
    rec.flipDetail = flipDetail;
    rec.achievedForms = achieved.size;
    rec.achievedList = [...achieved.keys()].sort();
    // box achieved?
    const boxName = formName(W.boxC);
    rec.boxAchieved = achieved.has(boxName);
    rec.boxSubsetCount = achieved.get(boxName) || 0;
    if (!rec.boxAchieved) out.allOK = false;
    out.windows[wn] = rec;
  }
  console.log(JSON.stringify(out));
}
main();
