'use strict';
// Generated from s10tstarp_template.js + s10epplus-prescan outputs (2026-12-20 0610z).
// s10tstarp.js — s=10 ep+ crossing structure T-IRR (fast lane s11, 0610z task2)
// Mirror of s10tstar.js (K2695, s=10 ep-) for the ep+ branch:
// phi in (pi/20, pi/19), Re(z^10) < 0, t = cot(phi) in
//   (cot(pi/19), cot(pi/20)) = (5.9926714585..., 6.3137515146...).
// Uses the 23 crossings published by s10epplus-prescan-0610z-20261220
// (15 interior + 8 boundary at t0 = cot(pi/20), the ep=0 point).
//
// t = cot(phi) = A/B.  e^{i phi} = (t+i)/sqrt(1+t^2) ==>
//   sin(2r phi) = Im((t+i)^{2r})/(1+t^2)^r, cos(2r phi) = Re(...)/(1+t^2)^r.
// Atoms (trig): f_{2r} = sin(2r phi)-cos(2r phi), g_{2r} = sin+cos, const 1.
// Game integer forms (s=10, M = N^6): atomInt f_{2r} = N^{6-r}*[Im-Re](z^{2r}),
// g_{2r} = N^{6-r}*[Im+Re](z^{2r}), const = N^6, with z = A+Bi, N = A^2+B^2.
// P_h(t) = (1+t^2)^6 * h(phi(t)) in Z[t], deg <= 12;
//   B^12 * P(A/B) = N^6 * h(A/B) === integer difference of the two game values
//   (exact; FIXED scale 2K = 12 — see bugfix note below).
//
// boxq0 (ep+) = 2*Im(z^12) = +f12+g12 (K2685 theorem QG: s>=6, ep>0).
//
// Checks:
//  (1) float agreement P(t)/(1+t^2)^6 vs direct trig h(phi) over the window;
//  (2) exact BigInt game-form agreement at ALL s=10 ep+ spots B<=40, all 23 pairs
//      (fixed-scale PevalRat; bugfix vs prescan: pdeg(P) was used as scale and is
//      wrong whenever the t^12 leading coefficient cancels, deg P < 12);
//  (3) recomputed reduced polys === published prescan reducedCoeffs (23/23,
//      sign-normalized);
//  (4) rational root theorem on each reduced poly: ALL rational roots enumerated,
//      none in the bracket (5.9926, 6.3139);
//  (5) Sturm exact root counts (rational arithmetic, squarefree part) on the
//      three adjacent intervals L=(5.9926,5.9927), W=(5.9927,6.3137) (a rational
//      enclosure of the OPEN window), R=(6.3137,6.3139) (contains t0):
//      interior pairs expect (0,1,0), boundary pairs expect (0,0,1);
//  (6) rigorous bisection (exact sign evaluation, 10^15 scale) for each root;
//      interior brackets inside W, boundary + m4 in R;
//  (7) boundary: m4 = t^4-4t^3-14t^2-4t+1 equals (tan5x=1 quintic)/(t-1)
//      exactly, is irreducible over Q, t0 = cot(pi/20) = tan(81 deg) is a root,
//      m4 | P for ALL 8 boundary pairs (exact division) ==> all 8 boundary
//      degeneracies vanish exactly at the irrational ep=0 point t0 [PROVED];
//      additionally m4 | Q10 := Re((t+i)^10) (t0 is exactly the ep=0 point);
//  (8) endpoint exclusion: Q10 has rational roots {+-1} only (no rational ep=0
//      spot); Im((t+i)^19) has no rational roots ==> cot(pi/19) irrational;
//  (9) pairwise gcd of all 23 reduced polys: every nontrivial gcd has ZERO
//      roots in W (Sturm) ==> the 15 interior crossings are pairwise distinct
//      irrational points [PROVED];
//  (10) boxq0 dichotomy: the interior boxq0 crossing (p09) has exact opposite
//      signs at the rational flanks of W ==> the below-side of boxq0 is proved;
//      rank values 23/24 and below-set completeness remain [COMPUTED] (prescan);
//  (11) determinism: caller runs twice and compares (timestamp aside).

// ---------------- BigInt integer polynomials (index = degree) ----------------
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
const peval = (a, t) => { let s = 0n; for (let i = a.length - 1; i >= 0; i--) s = s * t + a[i]; return s; };
const pdeg = (a) => a.length - 1;
const bigintGcd = (a, b) => { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; };
const onePt2 = [1n, 0n, 1n];
const pow1Pt2 = (k) => { let r = [1n]; for (let i = 0; i < k; i++) r = pmul(r, onePt2); return r; };

// complex integer polys cp = {re, im}
const cmul = (a, b) => ({
  re: psub(pmul(a.re, b.re), pmul(a.im, b.im)),
  im: padd(pmul(a.re, b.im), pmul(a.im, b.re)),
});
const W2 = { re: [-1n, 0n, 1n], im: [0n, 2n] }; // (t+i)^2
const cpowCache = [null, W2];
function cpow(r) { if (cpowCache[r]) return cpowCache[r]; let w = W2;
  for (let k = 2; k <= r; k++) w = cmul(w, W2); cpowCache[r] = w; return w; }
const fNum = (r) => psub(cpow(r).im, cpow(r).re); // [Im-Re]((t+i)^{2r})
const gNum = (r) => padd(cpow(r).im, cpow(r).re); // [Im+Re]((t+i)^{2r})

const K = 6, NA = 2 * K + 1; // atoms: f2,g2,...,f12,g12, const => 13
// P_h for a coefficient vector d over atoms (index i: r=floor(i/2)+1, f even, g odd; NA-1 const)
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
// parse form name like "+f10+1", "-f2+g8", "+g12+g2" into a cvec
function parseForm(name) {
  const c = new Array(NA).fill(0);
  const re = /([+-])(f|g)(\d+)|([+-])1/g;
  let m, idx = 0;
  const sgn = (s) => s === '+' ? 1 : -1;
  while ((m = re.exec(name)) !== null) {
    if (m[2]) { const r = parseInt(m[3]) / 2; const i = m[2] === 'f' ? 2 * (r - 1) : 2 * (r - 1) + 1;
      c[i] += sgn(m[1]); }
    else c[NA - 1] += sgn(m[4]);
    idx++;
  }
  if (idx === 0) throw new Error('bad form name: ' + name);
  return c;
}

// ---------------- the 23 crossings (s10epplus-prescan, B-independent 20 vs 40) ----------------
// pair: "A x B", h = A - B (trig form).  boxq0 = +f12+g12 (ep+ closed form).
const CROSSINGS = [
  { id: "p01", A: "+g2+f6", B: "-f4+g6", tRef: 5.996370610634985 },
  { id: "p02", A: "+f12-g12", B: "-f6+f10", tRef: 6.017986774807779 },
  { id: "p03", A: "-f4+g10", B: "-f6+g6", tRef: 6.021716405142074 },
  { id: "p04", A: "+g2+f6", B: "-f2+g10", tRef: 6.034352201412371 },
  { id: "p05", A: "+g12+1", B: "+g2+f6", tRef: 6.061500729051685 },
  { id: "p06", A: "-f2+g10", B: "-f4+g6", tRef: 6.146268926049716 },
  { id: "p07", A: "-f2+g10", B: "-f4+g4", tRef: 6.192406895910052 },
  { id: "p08", A: "+g12+1", B: "-f4+g6", tRef: 6.1971256446670875 },
  { id: "p09", A: "-f2+g8", B: "+f12+g12", tRef: 6.212146214304912, boxq0: true },
  { id: "p10", A: "+g12+1", B: "-f4+g4", tRef: 6.221595593664347 },
  { id: "p11", A: "+f4+g4", B: "-f4+g10", tRef: 6.230580122918404 },
  { id: "p12", A: "+f6+g6", B: "-f2+g10", tRef: 6.264088105132126 },
  { id: "p13", A: "+g4+f6", B: "-f2+g10", tRef: 6.269116076533818 },
  { id: "p14", A: "+f6+g6", B: "+g12+1", tRef: 6.269849165368912 },
  { id: "p15", A: "+g12+1", B: "+g4+f6", tRef: 6.273824123537215 },
  { id: "p16", A: "+f6+g6", B: "+g4+f6", tRef: 6.3137515146750385, boundary: true },
  { id: "p17", A: "+g2+g12", B: "-f2+g8", tRef: 6.313751514675042, boundary: true },
  { id: "p18", A: "+g2+g12", B: "+f12+g12", tRef: 6.313751514675042, boundary: true, boxq0: true },
  { id: "p19", A: "+g12+1", B: "-f2+f10", tRef: 6.313751514675044, boundary: true },
  { id: "p20", A: "+g12+1", B: "-f2+g10", tRef: 6.313751514675044, boundary: true },
  { id: "p21", A: "+g2+f6", B: "-f4+f12", tRef: 6.313751514675044, boundary: true },
  { id: "p22", A: "+g2+f6", B: "-f4+g8", tRef: 6.313751514675044, boundary: true },
  { id: "p23", A: "-f4+f10", B: "-f4+g10", tRef: 6.313751514675044, boundary: true },
];
// published reduced coefficients (prescan crossingPolys), for cross-verification
const PUBLISHED_REDUCED = {
  p01: { onePt2Power: 3, reducedCoeffs: ["0","-2","-26","4","36","6","-2"] },
  p02: { onePt2Power: 0, reducedCoeffs: ["-2","-4","164","108","-1182","-168","1848","-168","-798","108","100","-4","-2"] },
  p03: { onePt2Power: 1, reducedCoeffs: ["-2","-14","-16","112","252","-252","-224","128","22","-6"] },
  p04: { onePt2Power: 1, reducedCoeffs: ["2","0","-58","128","196","-256","-196","128","58","0","-2"] },
  p05: { onePt2Power: 0, reducedCoeffs: ["-2","20","44","-212","-542","776","904","-808","-478","228","76","-4","-2"] },
  p06: { onePt2Power: 1, reducedCoeffs: ["2","2","-32","128","212","-268","-240","112","26","-6"] },
  p07: { onePt2Power: 1, reducedCoeffs: ["4","-8","-48","128","184","-240","-240","128","36","-8"] },
  p08: { onePt2Power: 0, reducedCoeffs: ["2","-22","-70","210","500","-764","-876","836","554","-206","-46","10"] },
  p09: { onePt2Power: 0, reducedCoeffs: ["0","-14","30","410","-10","-1612","-84","1652","-20","-390","22","18","-2"] },
  p10: { onePt2Power: 0, reducedCoeffs: ["0","-12","-56","220","544","-792","-848","792","544","-220","-56","12"] },
  p11: { onePt2Power: 1, reducedCoeffs: ["0","-22","-42","96","224","-252","-196","144","48","2","-2"] },
  p12: { onePt2Power: 1, reducedCoeffs: ["2","4","-42","112","212","-296","-212","112","42","4","-2"] },
  p13: { onePt2Power: 1, reducedCoeffs: ["4","-6","-58","112","184","-268","-212","128","52","2","-2"] },
  p14: { onePt2Power: 0, reducedCoeffs: ["-2","24","60","-224","-510","720","904","-864","-510","216","60","0","-2"] },
  p15: { onePt2Power: 0, reducedCoeffs: ["0","14","46","-234","-554","748","876","-820","-500","230","70","-2","-2"] },
  p16: { onePt2Power: 3, reducedCoeffs: ["2","-10","-20","20","10","-2"] },
  p17: { onePt2Power: 0, reducedCoeffs: ["0","0","-40","200","480","-800","-1008","880","480","-160","-40","8"] },
  p18: { onePt2Power: 0, reducedCoeffs: ["0","14","-70","-210","490","812","-924","-772","500","230","-62","-10","2"] },
  p19: { onePt2Power: 0, reducedCoeffs: ["2","-20","-12","340","350","-904","-904","680","670","-100","-108","4","2"] },
  p20: { onePt2Power: 0, reducedCoeffs: ["4","-20","-100","340","680","-904","-904","680","340","-100","-20","4"] },
  p21: { onePt2Power: 0, reducedCoeffs: ["0","16","-80","-224","480","768","-896","-800","544","240","-48"] },
  p22: { onePt2Power: 2, reducedCoeffs: ["-2","12","16","-68","-60","52","48","4","-2"] },
  p23: { onePt2Power: 1, reducedCoeffs: ["2","0","-90","0","420","0","-420","0","90","0","-2"] },
};

// build P for each crossing
for (const cr of CROSSINGS) {
  const dA = parseForm(cr.A), dB = parseForm(cr.B);
  const d = dA.map((x, i) => x - dB[i]);
  cr.cvecDiff = d;
  cr.P = Pof(d); // deg <= 12, (1+t^2)^6 * h
}

// ---------------- exact division / gcd over Z[t] ----------------
const content = (a) => { let g = 0n; for (const c of a) g = bigintGcd(g, c < 0n ? -c : c); return g || 1n; };
const pp = (a) => { const g = content(a); return a.map(c => c / g); };
function pdivmod(a, b) { // pseudo-remainder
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
// exact division over Z (returns null if remainder nonzero); b | a required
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
// divide out all (1+t^2) factors (real-root-preserving art factors)
function reducePoly(p) {
  let q = trim(p.slice()), m = 0;
  for (;;) { const r = pdivmod(q, onePt2); if (r.length === 0 && pdeg(q) >= 2) { q = exactDiv(q, onePt2); m++; } else break; }
  return { reduced: q, onePt2Power: m };
}

// ---------------- rational root theorem ----------------
function divisors(n) { const d = [];
  for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { d.push(i); if (i * i !== n) d.push(n / i); }
  return d.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0)); }
function ratRootCheck(p, name) {
  let q = trim(p.slice()); const roots = [];
  while (q.length > 0 && q[0] === 0n) { roots.push('0'); q = q.slice(1); }
  if (!q.length) return { name, note: 'zero polynomial' };
  const c0 = q[0], cn = q[q.length - 1];
  const d0 = divisors(c0 < 0n ? -c0 : c0), dn = divisors(cn < 0n ? -cn : cn);
  let tested = 0; const found = []; const foundSet = new Set();
  for (const qq of dn) for (const pp2 of d0) for (const sg of [1n, -1n]) {
    const num = sg * pp2; const d = pdeg(q); let s = 0n;
    for (let i = 0; i <= d; i++) s += q[i] * num ** BigInt(i) * qq ** BigInt(d - i);
    tested++;
    if (s === 0n) { let a = num, b = qq; const g = bigintGcd(a < 0n ? -a : a, b); a /= g; b /= g;
      const key = b === 1n ? a.toString() : a.toString() + '/' + b.toString();
      if (!foundSet.has(key)) { foundSet.add(key); found.push(key); } }
  }
  return { name, c0: c0.toString(), cn: cn.toString(), candidates: tested, rationalRoots: roots.concat(found) };
}

// ---------------- Sturm over Q (fraction arithmetic) ----------------
const rgcd = bigintGcd;
function rnorm(x) { if (x.n === 0n) return { n: 0n, d: 1n };
  const g = rgcd(x.n < 0n ? -x.n : x.n, x.d); return { n: x.n / g, d: x.d / g }; }
const rsub = (a, b) => rnorm({ n: a.n * b.d - b.n * a.d, d: a.d * b.d });
const rmul = (a, b) => rnorm({ n: a.n * b.n, d: a.d * b.d });
const radd = (a, b) => rnorm({ n: a.n * b.d + b.n * a.d, d: a.d * b.d });
const rsign = (x) => x.n > 0n ? 1 : x.n < 0n ? -1 : 0;
function qfromInt(p) { return p.map(c => ({ n: c, d: 1n })); }
function qtrim(a) { let n = a.length; while (n > 0 && a[n - 1].n === 0n) n--; return a.slice(0, n); }
function qsub(a, b) { const n = Math.max(a.length, b.length), r = new Array(n).fill(null).map(() => ({ n: 0n, d: 1n }));
  for (let i = 0; i < a.length; i++) r[i] = a[i];
  for (let i = 0; i < b.length; i++) r[i] = rsub(r[i], b[i]); return qtrim(r); }
function qmul(a, b) { if (!a.length || !b.length) return [];
  const r = new Array(a.length + b.length - 1).fill(null).map(() => ({ n: 0n, d: 1n }));
  for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] = rmul(r[i + j], rmul(a[i], b[j]));
  return qtrim(r); }
function qneg(a) { return a.map(c => ({ n: -c.n, d: c.d })); }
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
function sturmCount(p, cn, cd, bn, bd) { // # distinct real roots of squarefree(p) in (c, b)
  const sq = squarefreePart(p);
  const chain = sturmChain(sq);
  const variations = (tn, td) => {
    let last = 0, v = 0;
    for (const c of chain) { const s = rsign(qeval(c, tn, td)); if (s !== 0) { if (last !== 0 && s !== last) v++; last = s; } }
    return v;
  };
  return { count: variations(cn, cd) - variations(bn, bd), chainLen: chain.length, sqfreeDeg: pdeg(sq) };
}

// ---------------- rigorous bisection (10^15 scale) ----------------
function bisect(p, loF, hiF) {
  const SC = 10n ** 15n;
  let lo = BigInt(Math.floor(loF * 1e15)), hi = BigInt(Math.floor(hiF * 1e15)) + 1n;
  const sv = (m) => { const d = pdeg(p); let s = 0n;
    for (let i = 0; i <= d; i++) s += p[i] * m ** BigInt(i) * SC ** BigInt(d - i); return s; };
  let slo = sv(lo), shi = sv(hi);
  if (slo === 0n || shi === 0n || (slo > 0n) === (shi > 0n)) return { error: 'bracket same sign', slo: slo.toString(), shi: shi.toString() };
  for (let i = 0; i < 60; i++) {
    const mid = (lo + hi) / 2n; if (mid === lo || mid === hi) break;
    const sm = sv(mid);
    if (sm === 0n) { lo = mid; hi = mid; break; }
    if ((sm > 0n) === (slo > 0n)) { lo = mid; slo = sm; } else { hi = mid; shi = sm; }
  }
  return { lo: lo.toString(), hi: hi.toString(), exact: lo === hi };
}

// ---------------- game integer forms ----------------
function zpow(A, B, m) { let re = 1n, im = 0n;
  for (let i = 0; i < m; i++) { const nr = re * A - im * B, ni = re * B + im * A; re = nr; im = ni; }
  return { re, im }; }
function atomsInt(A, B) {
  const N = BigInt(A * A + B * B);
  const out = [];
  for (let r = 1; r <= K; r++) { const [re, im] = [zpow(A, B, 2 * r).re, zpow(A, B, 2 * r).im];
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    out.push(np * (im - re)); out.push(np * (im + re)); }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  out.push(nk);
  return out;
}
// FIXED-scale exact evaluation: B^(2K) * P(A/B) = (A^2+B^2)^K * h(A/B) = vi - vj.
// (bugfix: the ep- kit's PevalRat used pdeg(P) as the scale, which is wrong when
//  deg P < 2K; harmless there because all 14 ep- polys had deg exactly 12.)
function PevalRat(p, An, Bd) { let s = 0n;
  for (let i = 0; i < p.length; i++) s += p[i] * An ** BigInt(i) * Bd ** BigInt(2 * K - i); return s; }

// ---------------- main ----------------
function main() {
  const out = { generated: new Date().toISOString(), script: 's10tstarp.js', allOK: true, checks: {} };
  // window: t in (cot(pi/19), cot(pi/20)); phi in (pi/20, pi/19); ep+ iff Re(z^10)<0
  const WIN = { tLo: 5.9926714585234935, tHi: 6.313751514675044,
    tLoExact: 'cot(pi/19)', tHiExact: 'cot(pi/20)', phiWin: '(pi/20, pi/19)' };
  out.window = WIN;
  // rational interval dissection of the bracket (5.9926, 6.3139):
  //   L = (5.9926, 5.9927)  (left margin, below window)
  //   W = (5.9927, 6.3137)  (rational enclosure of the OPEN window)
  //   R = (6.3137, 6.3139)  (right margin, contains t0 = cot(pi/20) = 6.31375...)
  const IV = {
    L: { n: 59926n, d: 10000n },
    W: { n: 59927n, d: 10000n },
    R: { n: 63137n, d: 10000n },
    REnd: { n: 63139n, d: 10000n },
  };

  // 1. polynomials + published reduced cross-check
  out.checks.polys = {};
  let pubOK = 0;
  for (const cr of CROSSINGS) {
    const { reduced, onePt2Power } = reducePoly(cr.P);
    cr.reduced = reduced; cr.onePt2Power = onePt2Power;
    const pub = PUBLISHED_REDUCED[cr.id];
    const matchSign = pub && onePt2Power === pub.onePt2Power &&
      reduced.length === pub.reducedCoeffs.length &&
      reduced.every((c, i) => c === BigInt(pub.reducedCoeffs[i]));
    const matchNeg = pub && onePt2Power === pub.onePt2Power &&
      reduced.length === pub.reducedCoeffs.length &&
      reduced.every((c, i) => -c === BigInt(pub.reducedCoeffs[i]));
    const match = matchSign || matchNeg;
    if (match) pubOK++;
    out.checks.polys[cr.id] = {
      pair: cr.pair, h: cr.A + ' - (' + cr.B + ')', deg: pdeg(cr.P),
      onePt2Power, reducedDeg: pdeg(reduced), reducedCoeffs: reduced.map(String),
      publishedMatch: !!match, boxq0: !!cr.boxq0, boundary: !!cr.boundary,
    };
  }
  out.checks.publishedReducedMatch = { expected: CROSSINGS.length, matched: pubOK };
  if (pubOK !== CROSSINGS.length) out.allOK = false;

  // 2. float agreement over window grid
  const trigVal = (d, phi) => { let v = 0;
    for (let i = 0; i < NA - 1; i++) { const r = Math.floor(i / 2) + 1;
      const s = Math.sin(2 * r * phi), co = Math.cos(2 * r * phi);
      v += d[i] * (i % 2 === 0 ? s - co : s + co); }
    v += d[NA - 1]; return v; };
  let floatWorst = 0;
  for (const cr of CROSSINGS) {
    for (let k = 0; k <= 200; k++) {
      const t = WIN.tLo + (WIN.tHi - WIN.tLo) * k / 200;
      const phi = Math.atan(1 / t);
      let pv = 0; for (let i = 0; i < cr.P.length; i++) pv += Number(cr.P[i]) * Math.pow(t, i);
      const hv = pv / Math.pow(1 + t * t, K);
      const ref = trigVal(cr.cvecDiff, phi);
      const rel = Math.abs(hv - ref) / Math.max(1e-4, Math.abs(ref));
      if (rel > floatWorst) floatWorst = rel;
      if (!(rel < 1e-8)) { out.allOK = false; }
    }
  }
  out.checks.floatAgreement = { gridPoints: 201, maxRel: floatWorst };

  // 3. exact spot agreement: ALL s=10 ep+ spots B<=40, all 23 pairs (fixed scale)
  const spots = [];
  for (let B = 1; B <= 40; B++) for (let A = Math.ceil(WIN.tLo * B); A <= Math.floor(WIN.tHi * B); A++) {
    let x = A, y = B; while (y) { const t = y; y = x % y; x = t; }
    if (x !== 1) continue;
    const z10 = zpow(BigInt(A), BigInt(B), 10);
    if (z10.re >= 0n) continue; // ep+ branch: keep strictly Re(z^10) < 0
    spots.push({ A: BigInt(A), B: BigInt(B) });
  }
  let spotBad = 0, spotPairChecks = 0;
  for (const sp of spots) {
    const at = atomsInt(sp.A, sp.B);
    for (const cr of CROSSINGS) {
      const dA = parseForm(cr.A), dB = parseForm(cr.B);
      let vi = 0n, vj = 0n;
      for (let i = 0; i < NA; i++) { vi += BigInt(dA[i]) * at[i]; vj += BigInt(dB[i]) * at[i]; }
      const pv = PevalRat(cr.P, sp.A, sp.B);
      spotPairChecks++;
      if (pv !== vi - vj) spotBad++;
    }
  }
  out.checks.spotAgreement = { spots: spots.length, pairChecks: spotPairChecks, mismatches: spotBad };
  if (spotBad !== 0) out.allOK = false;
  if (spots.length !== 155) { out.allOK = false; out.checks.spotAgreement.expectedSpots = 155; }

  // 4. rational roots of each reduced poly (ALL rational roots, exact)
  const inInterval = (x, nLo, dLo, nHi, dHi) => {
    const [p, q] = x.includes('/') ? x.split('/').map(BigInt) : [BigInt(x), 1n];
    return p * dLo > nLo * q && p * dHi < nHi * q;
  };
  out.checks.rationalRoots = CROSSINGS.map(cr => {
    const r = ratRootCheck(cr.reduced, cr.id);
    r.pair = cr.pair;
    r.inWindowEnclosureW = r.rationalRoots.filter(x => inInterval(x, IV.W.n, IV.W.d, IV.R.n, IV.R.d));
    r.inFullBracket = r.rationalRoots.filter(x => inInterval(x, IV.L.n, IV.L.d, IV.REnd.n, IV.REnd.d));
    return r;
  });
  for (const r of out.checks.rationalRoots) if (r.inFullBracket.length) out.allOK = false;

  // 4b. m4 divisibility for ALL pairs (boundary pairs MUST be divisible; an
  //     interior pair divisible by m4 additionally degenerates at t0, which is
  //     OUTSIDE the open window — documented, and drives the expected countR)
  const m4 = [1n, -4n, -14n, -4n, 1n]; // minpoly of t0 = cot(pi/20) (see check 7)
  for (const cr of CROSSINGS) {
    cr.m4div = exactDiv(cr.reduced, m4) !== null;
  }

  // 5. Sturm exact root counts on L, W, R
  //    expected: countL = 0 for all; countW = 0 (boundary) or 1 (interior);
  //    countR = 1 iff m4 | reduced (the root is then exactly t0), else 0.
  out.checks.sturmCounts = CROSSINGS.map(cr => {
    const cL = sturmCount(cr.reduced, IV.L.n, IV.L.d, IV.W.n, IV.W.d);
    const cW = sturmCount(cr.reduced, IV.W.n, IV.W.d, IV.R.n, IV.R.d);
    const cR = sturmCount(cr.reduced, IV.R.n, IV.R.d, IV.REnd.n, IV.REnd.d);
    const expect = [0, cr.boundary ? 0 : 1, cr.m4div ? 1 : 0];
    const ok = cL.count === expect[0] && cW.count === expect[1] && cR.count === expect[2];
    if (!ok) out.allOK = false;
    return { id: cr.id, pair: cr.pair, boundary: !!cr.boundary, m4div: cr.m4div,
      countL: cL.count, countW: cW.count, countR: cR.count,
      expected: expect, ok, sqfreeDeg: cW.sqfreeDeg };
  });

  // 6. rigorous bisection (on squarefree part)
  out.checks.bisection = {};
  for (const cr of CROSSINGS) {
    const sq = squarefreePart(cr.reduced);
    let lo, hi;
    if (cr.boundary) { lo = 6.3137; hi = 6.3139; }
    else { lo = cr.tRef - 2e-3; hi = cr.tRef + 2e-3; }
    const r = bisect(sq, lo, hi);
    out.checks.bisection[cr.id] = { pair: cr.pair, ...r };
    if (r.error) out.allOK = false;
    if (!cr.boundary) {
      // interior bracket must lie inside W = (5.9927, 6.3137)
      const loN = Number(r.lo) / 1e15, hiN = Number(r.hi) / 1e15;
      if (!(loN > 5.9927 && hiN < 6.3137)) { out.allOK = false; out.checks.bisection[cr.id].outsideW = true; }
    }
  }

  // 7. boundary mechanism: m4 = tan5x-quintic / (t-1)
  const W1 = { re: [1n], im: [0n, 1n] }; // 1 + i*t
  let w = W1; for (let i = 1; i < 5; i++) w = cmul(w, W1); // (1+it)^5
  const tan5xNum = psub(w.im, w.re); // Im((1+it)^5) - Re((1+it)^5)
  const m4times = pmul(m4, [-1n, 1n]);
  const tan5xEq = tan5xNum.length === m4times.length && tan5xNum.every((c, i) => c === m4times[i]);
  let m4fac = false;
  for (let a = -20; a <= 20; a++) for (let b = -20; b <= 20; b++) {
    for (const cc of [1n, -1n]) {
      const f1 = [cc, BigInt(a), 1n], f2 = [cc, BigInt(b), 1n];
      const prod = pmul(f1, f2);
      if (pdeg(prod) === 4 && prod.every((c, i) => c === m4[i])) m4fac = true;
    }
  }
  const m4rat = ratRootCheck(m4, 'm4');
  // m4 | P for ALL 8 boundary pairs
  const boundaryDiv = [];
  for (const cr of CROSSINGS) {
    if (!cr.boundary) continue;
    const q = exactDiv(cr.reduced, m4);
    boundaryDiv.push({ id: cr.id, pair: cr.pair, divisible: q !== null, quotientDeg: q ? pdeg(q) : null });
    if (q === null) out.allOK = false;
  }
  // p16 special: reduced === ±2*(t-1)*m4 exactly (sign per cvec orientation)
  const p16 = CROSSINGS.find(c => c.id === 'p16');
  const p16expect = pscale(pmul(m4, [-1n, 1n]), 2n);
  const p16eq = (p16.reduced.length === p16expect.length && p16expect.every((c, i) => c === p16.reduced[i])) ||
                (p16.reduced.length === p16expect.length && p16expect.every((c, i) => -c === p16.reduced[i]));
  // m4 | Q10 (t0 is exactly the ep=0 point)
  let w10 = { re: [1n], im: [0n] };
  for (let i = 0; i < 10; i++) w10 = cmul(w10, { re: [0n, 1n], im: [1n] }); // (t+i)^10
  const Q10 = w10.re;
  const Q10div = exactDiv(Q10, m4);
  // m4 root structure in R and exact bisection
  const m4sturmR = sturmCount(m4, IV.R.n, IV.R.d, IV.REnd.n, IV.REnd.d);
  const m4br = bisect(m4, 6.3137, 6.3139);
  out.checks.boundaryMechanism = {
    tan5x_identity: '(Im-Re)((1+it)^5) === (t-1)*m4  [tan5x=1 numerator]',
    tan5x_equals: tan5xEq,
    m4: m4.map(String),
    m4_rationalRoots: m4rat.rationalRoots, m4_irreducibleOverZ: !m4fac && m4rat.rationalRoots.length === 0,
    m4_factorizationSearch: '(t^2+at±1)(t^2+bt±1), |a|,|b|<=20: ' + (m4fac ? 'FOUND (unexpected)' : 'none'),
    t0_note: 't0 = cot(pi/20) = tan(81deg); 5*81 = 405 ≡ 45 (mod 180) => tan5x = 1 => m4(t0) = 0',
    m4_divides_Q10: Q10div !== null,
    m4_Q10_note: 'Q10 := Re((t+i)^10); m4 | Q10 => Re(z^10) = 0 exactly at t0 (ep=0 point)',
    m4_sturmInR: m4sturmR.count,
    m4_bracketInR: m4br.error ? m4br : [m4br.lo, m4br.hi],
    boundaryPairsDivisibleByM4: boundaryDiv,
    m4DivisibilityAll: CROSSINGS.map(cr => ({ id: cr.id, boundary: !!cr.boundary, m4div: cr.m4div })),
    interiorPairsAlsoDegenerateAtT0: CROSSINGS.filter(cr => !cr.boundary && cr.m4div).map(cr => cr.id),
    interiorT0note: 'interior pairs with m4 | P also degenerate at t0 (countR=1), but t0 lies OUTSIDE the open window, so their unique OPEN-WINDOW root (countW=1) is unaffected; the t0 degeneracy is an additional exact fact, not a window crossing',
    p16_reduced_equals_2m4tM1: p16eq,
    p16_note: 'p16 reduced poly === ±2*(t-1)*m4 (sign per cvec orientation; prescan dkey is sign-normalized)',
    conclusion: 'every boundary pair P satisfies m4 | P, and m4 has exactly 1 root in R (namely t0); each boundary poly has exactly 1 root in R (Sturm) => all 8 boundary degeneracies vanish exactly at t0 = cot(pi/20), irrational [PROVED]; no boundary poly has any root in the OPEN window (countW = 0)',
  };
  if (!tan5xEq || m4fac || m4rat.rationalRoots.length !== 0 || Q10div === null || m4sturmR.count !== 1 || m4br.error || !p16eq) out.allOK = false;

  // 8. endpoint exclusion + window endpoint irrationality
  const Q10rat = ratRootCheck(Q10, 'Q10');
  let w19 = { re: [1n], im: [0n] };
  for (let i = 0; i < 19; i++) w19 = cmul(w19, { re: [0n, 1n], im: [1n] });
  const I19 = w19.im;
  const I19rat = ratRootCheck(I19, 'I19');
  out.checks.endpointExclusion = {
    Q10_note: 'Re((t+i)^10) = 0 <=> cos(10*phi) = 0 (ep=0); rational t solutions:',
    Q10_rationalRoots: Q10rat.rationalRoots,
    Q10_allRationalRootsOutsideBracket: Q10rat.rationalRoots.every(x => !inInterval(x, IV.L.n, IV.L.d, IV.REnd.n, IV.REnd.d)),
    I19_note: 'Im((t+i)^19) = 0 <=> sin(19*phi) = 0; cot(pi/19) is a root; rational roots:',
    I19_rationalRoots: I19rat.rationalRoots,
    I19_none: I19rat.rationalRoots.length === 0,
    conclusion: 'no rational point of the window sits at ep=0, and both window endpoints cot(pi/19), cot(pi/20) are irrational [PROVED]',
  };
  if (!out.checks.endpointExclusion.Q10_allRationalRootsOutsideBracket) out.allOK = false;
  if (I19rat.rationalRoots.length !== 0) out.allOK = false;

  // 9. pairwise gcd of all 23 reduced polys; nontrivial gcds must have 0 roots in W
  const pairGcd = [];
  for (let i = 0; i < CROSSINGS.length; i++) for (let k = i + 1; k < CROSSINGS.length; k++) {
    const gg = pgcd(CROSSINGS[i].reduced, CROSSINGS[k].reduced);
    if (pdeg(gg) >= 1) {
      const cW = sturmCount(gg, IV.W.n, IV.W.d, IV.R.n, IV.R.d);
      pairGcd.push({ pair: CROSSINGS[i].id + '&' + CROSSINGS[k].id, deg: pdeg(gg),
        coeffs: gg.map(String), rootsInW: cW.count });
      if (cW.count !== 0) out.allOK = false;
    }
  }
  out.checks.pairwiseGcd = {
    entries: pairGcd,
    conclusion: 'every nontrivial pairwise gcd has ZERO roots in the window enclosure W => the 15 interior crossings are 15 pairwise-distinct irrational points [PROVED]; boundary crossings all sit at the single irrational point t0 outside the open window',
  };

  // 10. boxq0 dichotomy (exact side signs at the rational flanks of W)
  const signAt = (p, tn, td) => {
    const d = pdeg(p); let s = 0n;
    for (let i = 0; i <= d; i++) s += p[i] * tn ** BigInt(i) * td ** BigInt(d - i);
    return s < 0n ? -1 : s > 0n ? 1 : 0;
  };
  const boxq0Cross = CROSSINGS.filter(c => c.boxq0).map(cr => {
    const sL = signAt(cr.reduced, IV.W.n, IV.W.d), sR = signAt(cr.reduced, IV.R.n, IV.R.d);
    return { id: cr.id, pair: cr.pair, form: cr.A, boxq0: cr.B, tRef: cr.tRef, boundary: !!cr.boundary,
      signAtWLeft: sL, signAtWRight: sR,
      belowOnHighTSide: sR < 0, belowOnLowTSide: sL < 0 };
  });
  out.checks.rankDichotomy = {
    note: 'boxq0 = +f12+g12 = 2*Im(z^12) (K2685 QG). The interior boxq0 crossing (p09) is unique in the window [PROVED, Sturm] and irrational [PROVED, rational roots]; exact signs at the rational flanks of W prove which side of the crossing the form is below boxq0. Rank values 23/24 and below-set completeness remain [COMPUTED] (prescan B<=40 full enumeration).',
    crossings: boxq0Cross,
  };
  for (const x of boxq0Cross) if (!x.boundary && (x.signAtWLeft === 0 || x.signAtWRight === 0 || x.signAtWLeft === x.signAtWRight)) out.allOK = false;
  // side signs for all 23 crossings over W (documentation; uniqueness => sign change)
  out.checks.allSideSignsW = CROSSINGS.map(cr => {
    const sL = signAt(cr.reduced, IV.W.n, IV.W.d), sR = signAt(cr.reduced, IV.R.n, IV.R.d);
    if (!cr.boundary && (sL === 0 || sR === 0 || sL === sR)) out.allOK = false;
    return { id: cr.id, pair: cr.pair, boundary: !!cr.boundary, signAtWLeft: sL, signAtWRight: sR };
  });

  console.log(JSON.stringify(out, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1));
}
main();
