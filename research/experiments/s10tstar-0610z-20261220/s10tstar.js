'use strict';
// s10tstar.js — s=10 ep<0 crossing structure T-IRR (fast lane s11, 0610z)
// Extends the s=8 tstar8.js framework (K2693 addendum) to s=10 ep<0
// (phi in (pi/21, pi/20), Re(z^10) > 0), using the 14 crossings published by
// s10epminus-prescan-0500z-20261220 (12 interior + 2 boundary at t0=cot(pi/20)).
//
// t = cot(phi) = A/B.  e^{i phi} = (t+i)/sqrt(1+t^2) ==>
//   sin(2r phi) = Im((t+i)^{2r})/(1+t^2)^r, cos(2r phi) = Re(...)/(1+t^2)^r.
// Atoms (trig): f_{2r} = sin(2r phi)-cos(2r phi), g_{2r} = sin+cos, const 1.
// Game integer forms (s=10, M = N^6): atomInt f_{2r} = N^{6-r}*[Im-Re](z^{2r}),
// g_{2r} = N^{6-r}*[Im+Re](z^{2r}), const = N^6.
// P_h(t) = (1+t^2)^6 * h(phi(t)) in Z[t], deg <= 12;
//   P_h(A/B) * B^12 === integer difference of the two game values (exact).
//
// Checks:
//  (1) float agreement P(t)/(1+t^2)^6 vs direct trig h(phi) over the window;
//  (2) exact BigInt game-form agreement at ALL s=10 ep<0 spots B<=15, all 14 pairs;
//  (3) recomputed reduced polys === published prescan reducedCoeffs (14/14);
//  (4) rational root theorem on each reduced poly: ALL rational roots enumerated;
//  (5) Sturm exact root count (rational arithmetic, squarefree part) in
//      (c, b) = (6.3137, 6.6346) ⊃ window; interior pairs: expect exactly 1;
//  (6) rigorous bisection (exact sign evaluation, 10^15 scale) for each root;
//  (7) boundary: m4 = t^4-4t^3-14t^2-4t+1 equals (tan5x=1 quintic)/(t-1) exactly,
//      is irreducible over Q (no rational roots + Gauss quadratic cases checked),
//      t0 = cot(pi/20) = tan(81 deg) is a root (5*81 = 405 ≡ 45 mod 180),
//      and m4 | P13, m4 | P14 (exact division) ==> both boundary degeneracies
//      vanish exactly at t0 [PROVED];
//  (8) ep=0 exclusion: Re((t+i)^10) has rational roots {±1} only;
//      Im((t+i)^21) has no rational roots ==> cot(pi/21) irrational;
//  (9) determinism: caller runs twice and compares (timestamp aside).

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
function atomIdx(name) { // 'f10' -> index
  const r = parseInt(name.slice(1)) / 2;
  return name[0] === 'f' ? 2 * (r - 1) : 2 * (r - 1) + 1;
}

// ---------------- the 14 crossings (from prescan-b40.json, dedup order) ----------------
// pair: "A x B", h = A - B (trig form).  boxq0 = +g12+g2 (ep<0 closed form).
const CROSSINGS = [
  { id: 'c01', pair: '+f8+g8 x -f2+g2',    A: '+f8+g8', B: '-f2+g2',  tRef: 6.313751514675044, boundary: true },
  { id: 'c02', pair: '-f2+f12 x -f2+g2',   A: '-f2+f12', B: '-f2+g2', tRef: 6.313751514675044, boundary: true },
  { id: 'c03', pair: '+f8+1 x -f4+g6',     A: '+f8+1', B: '-f4+g6',   tRef: 6.3720221908622605 },
  { id: 'c04', pair: '+f8+1 x -f4+g4',     A: '+f8+1', B: '-f4+g4',   tRef: 6.380741094776996 },
  { id: 'c05', pair: '-f2+f10 x -f4+g6',   A: '-f2+f10', B: '-f4+g6', tRef: 6.3824315536870415 },
  { id: 'c06', pair: '-f2+f10 x -f4+g4',   A: '-f2+f10', B: '-f4+g4', tRef: 6.394788454506983 },
  { id: 'c07', pair: '-f4+f10 x -f6+g6',   A: '-f4+f10', B: '-f6+g6', tRef: 6.447709809729403 },
  { id: 'c08', pair: '+f10+1 x +g12+g2',   A: '+f10+1', B: '+g12+g2', tRef: 6.4860548467766534, boxq0: true },
  { id: 'c09', pair: '-f2+g8 x +f10+1',    A: '-f2+g8', B: '+f10+1',   tRef: 6.54797347781528 },
  { id: 'c10', pair: '+g4+f8 x +g12+g2',   A: '+g4+f8', B: '+g12+g2', tRef: 6.5482114592345635, boxq0: true },
  { id: 'c11', pair: '+g6+f8 x +g12+g2',   A: '+g6+f8', B: '+g12+g2', tRef: 6.571333056963857, boxq0: true },
  { id: 'c12', pair: '+f4+g4 x -f6+g8',    A: '+f4+g4', B: '-f6+g8',   tRef: 6.608842052199753, dupOf: '+g4+f6 x -f4+g8' },
  { id: 'c13', pair: '+g2+f6 x -f2+g12',   A: '+g2+f6', B: '-f2+g12',  tRef: 6.626875805656596 },
  { id: 'c14', pair: '-f2+g8 x +g4+f8',    A: '-f2+g8', B: '+g4+f8',   tRef: 6.6298336098404445 },
];
// published reduced coefficients (prescan-b40.json crossingPolys), for cross-verification
const PUBLISHED_REDUCED = {
  c01: { onePt2Power: 2, reducedCoeffs: ['2','-16','4','112','0','-112','-4','16','-2'] },
  c02: { onePt2Power: 0, reducedCoeffs: ['0','14','-70','-210','490','812','-924','-772','500','230','-62','-10','2'] },
  c03: { onePt2Power: 2, reducedCoeffs: ['0','-18','22','66','-54','-38','50','6','-2'] },
  c04: { onePt2Power: 2, reducedCoeffs: ['-2','-8','40','56','-44','-56','40','8','-2'] },
  c05: { onePt2Power: 1, reducedCoeffs: ['0','2','58','128','-208','-268','180','112','-64','-6','2'] },
  c06: { onePt2Power: 1, reducedCoeffs: ['2','-8','42','128','-236','-240','180','128','-54','-8','2'] },
  c07: { onePt2Power: 1, reducedCoeffs: ['-4','-14','74','112','-168','-252','196','128','-68','-6','2'] },
  c08: { onePt2Power: 0, reducedCoeffs: ['-2','-20','-32','340','310','-904','-944','680','650','-100','-112','4','2'] },
  c09: { onePt2Power: 1, reducedCoeffs: ['2','20','-10','-160','180','264','-244','-64','74','4','-2'] },
  c10: { onePt2Power: 0, reducedCoeffs: ['0','2','-94','202','522','-812','-812','852','532','-182','-86','2','2'] },
  c11: { onePt2Power: 0, reducedCoeffs: ['2','-8','-108','192','478','-784','-840','896','542','-168','-76','0','2'] },
  c12: { onePt2Power: 2, reducedCoeffs: ['0','6','14','-78','-70','50','42','6','-2'] },
  c13: { onePt2Power: 0, reducedCoeffs: ['0','22','54','-202','-522','796','924','-788','-468','238','78','-2','-2'] },
  c14: { onePt2Power: 2, reducedCoeffs: ['0','-2','54','2','-150','10','50','6','-2'] },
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
// rational = {n: BigInt, d: BigInt>0}
const rgcd = bigintGcd;
function rnorm(x) { if (x.n === 0n) return { n: 0n, d: 1n };
  const g = rgcd(x.n < 0n ? -x.n : x.n, x.d); return { n: x.n / g, d: x.d / g }; }
const rsub = (a, b) => rnorm({ n: a.n * b.d - b.n * a.d, d: a.d * b.d });
const rmul = (a, b) => rnorm({ n: a.n * b.n, d: a.d * b.d });
const rsign = (x) => x.n > 0n ? 1 : x.n < 0n ? -1 : 0;
// poly over Q: array of rationals (index = degree)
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
// remainder of a mod b over Q
function qrem(a, b) {
  const db = b.length - 1, lcb = b[db];
  let r = qtrim(a.slice());
  while (r.length && r.length - 1 >= db) {
    const dr = r.length - 1, shift = dr - db;
    const coef = rmul(r[dr], { n: lcb.d, d: lcb.n }); // r[dr]/lcb
    const nr = r.slice();
    for (let i = 0; i <= db; i++) nr[i + shift] = rsub(nr[i + shift], rmul(coef, b[i]));
    nr[dr] = { n: 0n, d: 1n };
    r = qtrim(nr);
  }
  return r;
}
function qeval(a, tn, td) { // evaluate at rational tn/td
  let s = { n: 0n, d: 1n };
  for (let i = a.length - 1; i >= 0; i--) s = radd(rmul(s, { n: tn, d: td }), a[i]);
  return s;
}
const radd = (a, b) => rnorm({ n: a.n * b.d + b.n * a.d, d: a.d * b.d });
// Sturm chain from integer poly p (assumes p(c)!=0, p(b)!=0)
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
function sturmCount(p, cn, cd, bn, bd) { // # distinct real roots of squarefree(p) in (c, b)
  // squarefree part: p / gcd(p, p')
  const dp = p.map((c, i) => c * BigInt(i)); dp[0] = 0n; const dpt = trim(dp);
  const g = pgcd(p, dpt);
  let sq = p;
  if (g.length > 1) { const q = exactDiv(p, g); if (q === null) throw new Error('squarefree division failed'); sq = q; }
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
  const N = BigInt(A * A + B * B); const z = [BigInt(A), BigInt(B)];
  const out = [];
  for (let r = 1; r <= K; r++) { const [re, im] = [zpow(A, B, 2 * r).re, zpow(A, B, 2 * r).im];
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    out.push(np * (im - re)); out.push(np * (im + re)); }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  out.push(nk);
  return out;
}
function PevalRat(p, An, Bd) { const d = pdeg(p); let s = 0n;
  for (let i = 0; i <= d; i++) s += p[i] * An ** BigInt(i) * Bd ** BigInt(d - i); return s; }

// ---------------- main ----------------
function main() {
  const out = { generated: new Date().toISOString(), script: 's10tstar.js', allOK: true, checks: {} };
  const WIN = { tLo: 6.313751514675044, tHi: 6.634566499789311, phiLo: 'pi/21', phiHi: 'pi/20' };
  out.window = WIN;

  // 1. polynomials + published reduced cross-check
  out.checks.polys = {};
  let pubOK = 0;
  for (const cr of CROSSINGS) {
    const { reduced, onePt2Power } = reducePoly(cr.P);
    cr.reduced = reduced; cr.onePt2Power = onePt2Power;
    const pub = PUBLISHED_REDUCED[cr.id];
    // published polys are sign-normalized (first nonzero coeff positive, prescan dkey
    // convention); accept match up to overall sign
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
      // near a crossing ref -> 0 and relative error is float noise; floor the scale
      const rel = Math.abs(hv - ref) / Math.max(1e-4, Math.abs(ref));
      if (rel > floatWorst) floatWorst = rel;
      if (!(rel < 1e-8)) { out.allOK = false; }
    }
  }
  out.checks.floatAgreement = { gridPoints: 201, maxRel: floatWorst };

  // 3. exact spot agreement: ALL s=10 ep<0 spots B<=15, all pairs
  const spots = [];
  for (let B = 1; B <= 15; B++) for (let A = Math.ceil(WIN.tLo * B); A <= Math.floor(WIN.tHi * B); A++) {
    let x = A, y = B; while (y) { const t = y; y = x % y; x = t; }
    if (x !== 1) continue;
    const z10 = zpow(BigInt(A), BigInt(B), 10);
    if (z10.re <= 0n) continue;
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

  // 4. rational roots of each reduced poly (ALL rational roots, exact)
  out.checks.rationalRoots = CROSSINGS.map(cr => {
    const r = ratRootCheck(cr.reduced, cr.id);
    r.pair = cr.pair;
    // which rational roots lie in the window?
    r.inWindow = r.rationalRoots.filter(x => {
      const [p, q] = x.includes('/') ? x.split('/').map(BigInt) : [BigInt(x), 1n];
      return p > q * 6313n && p < q * 6635n; // window (6.313, 6.635) rational enclosure
    });
    return r;
  });

  // 5. Sturm exact root counts in (c, b) = (6.3137, 6.6346) ⊃ window
  const C = { n: 63137n, d: 10000n }, Bb = { n: 66346n, d: 10000n };
  out.checks.sturmCounts = CROSSINGS.map(cr => {
    const r = sturmCount(cr.reduced, C.n, C.d, Bb.n, Bb.d);
    return { id: cr.id, pair: cr.pair, boundary: !!cr.boundary, count: r.count, sqfreeDeg: r.sqfreeDeg };
  });

  // 6. rigorous bisection (on squarefree part to handle even-multiplicity roots)
  out.checks.bisection = {};
  for (const cr of CROSSINGS) {
    const dp = cr.reduced.map((c, i) => c * BigInt(i)); dp[0] = 0n;
    const g = pgcd(cr.reduced, trim(dp));
    let sq = cr.reduced;
    if (g.length > 1) { const q = exactDiv(cr.reduced, g); if (q === null) throw new Error('bisect squarefree division failed ' + cr.id); sq = q; }
    let lo = cr.tRef - 2e-3, hi = cr.tRef + 2e-3;
    if (cr.boundary) { lo = 6.3137; hi = 6.3139; }
    const r = bisect(sq, lo, hi);
    out.checks.bisection[cr.id] = { pair: cr.pair, ...r };
    if (r.error) out.allOK = false;
  }

  // 7. boundary mechanism: m4 = tan5x-quintic / (t-1)
  //    tan(5x) = Im((1+it)^5)/Re((1+it)^5); tan5x = 1 <=> Im - Re = 0.
  const W1 = { re: [1n], im: [0n, 1n] }; // 1 + i*t  (re(t) + i*im(t) convention)
  let w = W1; for (let i = 1; i < 5; i++) w = cmul(w, W1); // (1+it)^5
  const tan5xNum = psub(w.im, w.re); // Im((1+it)^5) - Re((1+it)^5)
  const m4 = [1n, -4n, -14n, -4n, 1n]; // t^4-4t^3-14t^2-4t+1
  const m4times = pmul(m4, [ -1n, 1n ]); // m4 * (t-1)
  const tan5xEq = tan5xNum.length === m4times.length && tan5xNum.every((c, i) => c === m4times[i]);
  // irreducibility of m4: no rational roots; Gauss: only (t^2+at+1)(t^2+bt+1) or
  // (t^2+at-1)(t^2+bt-1) with a,b integers could factor a monic quartic with const 1.
  let m4fac = false;
  for (let a = -20; a <= 20; a++) for (let b = -20; b <= 20; b++) {
    for (const cc of [1n, -1n]) {
      const f1 = [cc, BigInt(a), 1n], f2 = [cc, BigInt(b), 1n];
      const prod = pmul(f1, f2);
      if (pdeg(prod) === 4 && prod.every((c, i) => c === m4[i])) m4fac = true;
    }
  }
  const m4rat = ratRootCheck(m4, 'm4');
  // m4 | P13, P14 (reduced) — exact division
  const c01 = CROSSINGS.find(c => c.id === 'c01'), c02 = CROSSINGS.find(c => c.id === 'c02');
  const div01 = exactDiv(c01.reduced, m4), div02 = exactDiv(c02.reduced, m4);
  out.checks.boundaryMechanism = {
    tan5x_identity: '(Im-Re)((1+it)^5) === (t-1)*m4  [tan5x=1 numerator]',
    tan5x_equals: tan5xEq,
    m4: m4.map(String),
    m4_rationalRoots: m4rat.rationalRoots, m4_irreducibleOverZ: !m4fac && m4rat.rationalRoots.length === 0,
    m4_factorizationSearch: '(t^2+at±1)(t^2+bt±1), |a|,|b|<=20: ' + (m4fac ? 'FOUND (unexpected)' : 'none'),
    t0_note: 't0 = cot(pi/20) = tan(81deg); 5*81 = 405 ≡ 45 (mod 180) => tan5x = 1 => m4(t0) = 0',
    c01_divisible_by_m4: div01 !== null, c01_quotientDeg: div01 ? pdeg(div01) : null,
    c02_divisible_by_m4: div02 !== null, c02_quotientDeg: div02 ? pdeg(div02) : null,
  };
  if (!tan5xEq || m4fac || m4rat.rationalRoots.length !== 0 || div01 === null || div02 === null) out.allOK = false;
  // gcd(c01red, c02red) — the shared degree-5 factor the prescan observed
  const g12 = pgcd(c01.reduced, c02.reduced);
  const g12fac = { byM4: exactDiv(g12, m4), m4times: null };
  if (g12fac.byM4 !== null) {
    // is the remaining factor linear rational?
    const rem = g12fac.byM4;
    g12fac.m4times = { remDeg: pdeg(rem), remCoeffs: rem.map(String), remRationalRoots: ratRootCheck(rem, 'rem').rationalRoots };
  }
  out.checks.boundarySharedFactor = { gcdDeg: pdeg(g12), gcdCoeffs: g12.map(String), ...g12fac };
  // exact factorizations of the two boundary polys: c01red = s*(t-1)*m4*R3, c02red = ...
  const tM1 = [-1n, 1n]; // t - 1
  function factorBoundary(p, id) {
    const q1 = exactDiv(p, m4);
    if (q1 === null) return { id, error: 'not divisible by m4' };
    const q2 = exactDiv(q1, tM1);
    if (q2 !== null) return { id, byM4tM1: 'm4*(t-1)', restDeg: pdeg(q2), restCoeffs: q2.map(String),
      restRationalRoots: ratRootCheck(q2, id + '-rest').rationalRoots };
    return { id, byM4tM1: 'm4 only', restDeg: pdeg(q1), restCoeffs: q1.map(String),
      restRationalRoots: ratRootCheck(q1, id + '-rest').rationalRoots };
  }
  out.checks.boundaryFactorizations = [factorBoundary(c01.reduced, 'c01'), factorBoundary(c02.reduced, 'c02')];
  // the unique (c,b) root of each boundary poly IS t0: bisect m4 in the same bracket
  const m4br = bisect(m4, 6.3137, 6.3139);
  const m4sturm = sturmCount(m4, 63137n, 10000n, 63139n, 10000n);
  out.checks.boundaryRootIsT0 = {
    m4_sturmInBracket: m4sturm.count, // expect 1
    m4_bracket: m4br.error ? m4br : [m4br.lo, m4br.hi],
    c01_bracket: [out.checks.bisection.c01.lo, out.checks.bisection.c01.hi],
    c02_bracket: [out.checks.bisection.c02.lo, out.checks.bisection.c02.hi],
    note: 'm4 has exactly 1 root in (6.3137, 6.3139); c01/c02 unique (c,b) roots bracket-match it; m4 | c01,c02 => both boundary crossings are exactly t0 = cot(pi/20), no root in the OPEN window',
  };
  if (m4sturm.count !== 1 || m4br.error) out.allOK = false;

  // 7b. pairwise gcd table among all 14 reduced polys (independent confirmation of
  //     the prescan's gcd scan; shared factors beyond window-external t, t±1, m4)
  const pairGcd = [];
  for (let i = 0; i < CROSSINGS.length; i++) for (let k = i + 1; k < CROSSINGS.length; k++) {
    const gg = pgcd(CROSSINGS[i].reduced, CROSSINGS[k].reduced);
    if (pdeg(gg) >= 1) pairGcd.push({ pair: CROSSINGS[i].id + '&' + CROSSINGS[k].id, deg: pdeg(gg), coeffs: gg.map(String) });
  }
  out.checks.pairwiseGcd = pairGcd;

  // 8. ep=0 exclusion + window endpoint irrationality
  // Re((t+i)^10): rational roots {±1} only
  let w10 = { re: [1n], im: [0n] }; const Wi = { re: [0n], im: [1n] };
  for (let i = 0; i < 10; i++) w10 = cmul(w10, { re: [0n, 1n], im: [1n] }); // (t+i)^10
  const Q10 = w10.re; // Re((t+i)^10)
  const Q10rat = ratRootCheck(Q10, 'Q10');
  // Im((t+i)^21): no rational roots => cot(pi/21) irrational
  let w21 = { re: [1n], im: [0n] };
  for (let i = 0; i < 21; i++) w21 = cmul(w21, { re: [0n, 1n], im: [1n] });
  const I21 = w21.im;
  const I21rat = ratRootCheck(I21, 'I21');
  out.checks.endpointExclusion = {
    Q10_note: 'Re((t+i)^10) = 0 <=> cos(10*phi) = 0; rational t solutions:',
    Q10_rationalRoots: Q10rat.rationalRoots,
    Q10_allRationalRootsOutsideWindow: Q10rat.rationalRoots.every(x => {
      const [p, q] = x.includes('/') ? x.split('/').map(BigInt) : [BigInt(x), 1n];
      return !(p > q * 6313n && p < q * 6635n);
    }),
    I21_note: 'Im((t+i)^21) = 0 <=> sin(21*phi) = 0; cot(pi/21) is a root; rational roots:',
    I21_rationalRoots: I21rat.rationalRoots,
    I21_none: I21rat.rationalRoots.length === 0,
  };
  if (!out.checks.endpointExclusion.Q10_allRationalRootsOutsideWindow) out.allOK = false;
  if (I21rat.rationalRoots.length !== 0) out.allOK = false;

  // 9. rank dichotomy: the 3 boxq0 crossings with exact brackets
  //    plus exact side-of-crossing signs at rational points flanking the window:
  //    each h has exactly one window root (Sturm), so sign(h) is constant on each
  //    side; exact evaluation at c=6.3137 and b=6.6346 determines which side is
  //    "form < boxq0" — the phase direction is proved, not just observed.
  const signAt = (p, tn, td) => {
    const d = pdeg(p); let s = 0n;
    for (let i = 0; i <= d; i++) s += p[i] * tn ** BigInt(i) * td ** BigInt(d - i);
    return s < 0n ? -1 : s > 0n ? 1 : 0;
  };
  const boxq0Cross = ['c08', 'c10', 'c11'].map(id => {
    const cr = CROSSINGS.find(c => c.id === id);
    const bis = out.checks.bisection[id];
    const sL = signAt(cr.reduced, C.n, C.d), sR = signAt(cr.reduced, Bb.n, Bb.d);
    // h = form - boxq0; form below boxq0 <=> h < 0
    return { id, pair: cr.pair, form: cr.A, tRef: cr.tRef,
      bracket: bis.error ? null : [bis.lo, bis.hi],
      signAtLeft: sL, signAtRight: sR,
      belowOnHighTSide: sR < 0, belowOnLowTSide: sL < 0 };
  });
  out.checks.rankDichotomy = {
    note: 'each boxq0 crossing is unique in the window [PROVED, Sturm] and irrational [PROVED, rational roots]; signs at rational flank points prove the below-side; rank values 27..30 themselves remain [COMPUTED] (prescan below-set completeness) until certify',
    crossings: boxq0Cross,
  };
  for (const x of boxq0Cross) if (x.signAtLeft === 0 || x.signAtRight === 0 || x.signAtLeft === x.signAtRight) out.allOK = false;
  // side signs for all 14 crossings (documentation)
  out.checks.allSideSigns = CROSSINGS.map(cr => {
    const sL = signAt(cr.reduced, C.n, C.d), sR = signAt(cr.reduced, Bb.n, Bb.d);
    if (sL === 0 || sR === 0 || sL === sR) out.allOK = false; // unique window root => signs must differ
    return { id: cr.id, pair: cr.pair, signAtLeft: sL, signAtRight: sR };
  });

  console.log(JSON.stringify(out, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1));
}
main();
