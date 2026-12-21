'use strict';
// tstar8.js — K2693 addendum: T1/T3-IRR (s=8 ep<0)
// Rank-relevant crossings h1 = candA-boxq0, h3 = crossF-boxq0 (and all other
// window crossings) as integer polynomials P_h(t) = (1+t^2)^5 * h(phi),
// t = cot(phi) = A/B.  e^{i phi} = (t+i)/sqrt(1+t^2)  ==>
// sin(2r phi) = Im((t+i)^{2r})/(1+t^2)^r, cos(2r phi) = Re(...)/(1+t^2)^r.
// Atoms (trig): f_r = sin(2r phi)-cos(2r phi), g_r = sin(2r phi)+cos(2r phi).
// Game integer forms (s=8, M=N^5): atom(r) = N^{5-r}*[Im-Re]((A+Bi)^{2r}) (f),
// N^{5-r}*[Im+Re]((A+Bi)^{2r}) (g), constant = N^5.
// ==> P_h(A/B) * B^10 === integer difference of the two game values (exact).
//
// Checks: (1) float agreement P(t)/(1+t^2)^5 vs direct trig h(phi),
// (2) exact BigInt game-form agreement at all s=8 ep<0 spots (B<=12),
// (3) rational root exclusion (rational root theorem, exact),
// (4) rigorous bisection to 15 digits (exact integer sign evaluation),
// (5) gcd(P6a,P6b) — do the sr1xcandA / sr2xEf8 crossings coincide?

// ---------- BigInt polynomial helpers (coeff array, index = degree) ----------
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
const onePt2 = [1n, 0n, 1n]; // 1 + t^2
const pow1Pt2 = (k) => { let r = [1n]; for (let i = 0; i < k; i++) r = pmul(r, onePt2); return r; };

// ---------- complex integer polys ----------
// cp = {re: BigInt[], im: BigInt[]}
const cmul = (a, b) => ({
  re: psub(pmul(a.re, b.re), pmul(a.im, b.im)),
  im: padd(pmul(a.re, b.im), pmul(a.im, b.re)),
});
// (t+i)^2 = t^2 + 2it - 1
const W2 = { re: [-1n, 0n, 1n], im: [0n, 2n] };
const cpowCache = [null, W2];
function cpow(r) { // (t+i)^{2r}
  if (cpowCache[r]) return cpowCache[r];
  let w = W2;
  for (let k = 2; k <= r; k++) w = cmul(w, W2);
  cpowCache[r] = w; return w;
}
const fNum = (r) => psub(cpow(r).im, cpow(r).re); // Im-Re of (t+i)^{2r}
const gNum = (r) => padd(cpow(r).im, cpow(r).re); // Im+Re of (t+i)^{2r}

// P_h(t) = (1+t^2)^5 * h, h = sum of signed atoms with their (1+t^2)^r denominators.
// term: {kind:'f'|'g'|'c', r, sign, mult} — atom r (or constant), sign ±1, extra multiplier
function P(terms) {
  let acc = [];
  for (const tm of terms) {
    let num;
    if (tm.kind === 'c') num = [BigInt(tm.sign) * BigInt(tm.mult || 1)];
    else num = pscale(tm.kind === 'f' ? fNum(tm.r) : gNum(tm.r), BigInt(tm.sign) * BigInt(tm.mult || 1));    const k = tm.kind === 'c' ? 5 : 5 - tm.r; // (1+t^2)^{5-r}; constant -> ^5
    acc = padd(acc, pmul(num, pow1Pt2(k)));
  }
  return acc;
}

const S = (x) => ({ kind: 'g', r: x, sign: 1 });   // +g_{2x}
const s_ = (x) => ({ kind: 'g', r: x, sign: -1 }); // -g_{2x}
const F = (x) => ({ kind: 'f', r: x, sign: 1 });
const f_ = (x) => ({ kind: 'f', r: x, sign: -1 });
const C1 = [{ kind: 'c', r: 0, sign: 1 }];

// crossings (h = left - right, all with the sign convention used in proof.md §4)
const POLY = {
  h1: { h: 'candA - boxq0', terms: [S(2), F(3), s_(5), s_(1)] },            // g4+f6-g10-g2
  h2: { h: 'far - apex2', terms: [S(3), { ...f_(2), mult: 2 }, s_(2)] },      // g6-2f4-g4
  h3: { h: 'crossF - boxq0', terms: [...C1, F(4), s_(5), s_(1)] },            // 1+f8-g10-g2
  h4: { h: 'Gg6 - candA', terms: [S(3), f_(1), s_(2), f_(3)] },              // g6-f2-g4-f6
  h5: { h: 'Gg6 - crossF', terms: [S(3), f_(1), f_(4), { kind: 'c', r: 0, sign: -1 }] }, // g6-f2-f8-1
  h6a: { h: 'sr1 - candA', terms: [S(1), f_(1), s_(2), f_(3)] },             // g2-f2-g4-f6
  h6b: { h: 'sr2 - Ef8', terms: [S(2), f_(2), f_(4), F(1)] },               // g4-f4-f8+f2
};
for (const k of Object.keys(POLY)) POLY[k].P = P(POLY[k].terms);

// ---------- float cross-check ----------
function hFloat(name, t) {
  const phi = Math.atan(1 / t);
  const f = (r) => Math.sin(2 * r * phi) - Math.cos(2 * r * phi);
  const g = (r) => Math.sin(2 * r * phi) + Math.cos(2 * r * phi);
  switch (name) {
    case 'h1': return g(2) + f(3) - g(5) - g(1);
    case 'h2': return g(3) - 2 * f(2) - g(2);
    case 'h3': return 1 + f(4) - g(5) - g(1);
    case 'h4': return g(3) - f(1) - g(2) - f(3);
    case 'h5': return g(3) - f(1) - f(4) - 1;
    case 'h6a': return g(1) - f(1) - g(2) - f(3);
    case 'h6b': return g(2) - f(2) - f(4) + f(1);
  }
}
function floatCheck() {
  let maxRel = 0, out = [];
  for (const k of Object.keys(POLY)) {
    const p = POLY[k].P;
    let worst = 0;
    for (let t = 5.0; t <= 5.4999; t += 0.0173) {
      let pv = 0; for (let i = 0; i < p.length; i++) pv += Number(p[i]) * Math.pow(t, i);
      const hv = pv / Math.pow(1 + t * t, 5);
      const ref = hFloat(k, t);
      const rel = Math.abs(hv - ref) / Math.max(1e-12, Math.abs(ref));
      if (rel > worst) worst = rel;
    }
    out.push({ h: k, maxRel: worst });
  }
  return out;
}

// ---------- exact game integer form ----------
function zpow(A, B, m) { // (A+Bi)^m exact
  let re = 1n, im = 0n;
  for (let i = 0; i < m; i++) { const nr = re * A - im * B, ni = re * B + im * A; re = nr; im = ni; }
  return { re, im };
}
function gameDiff(name, A, B) { // (left - right) in game integer form, M = N^5
  const N = A * A + B * B;
  const at = (kind, r) => { // atom value (f or g), integer form
    const z = zpow(A, B, 2 * r), s = kind === 'f' ? (z.im - z.re) : (z.im + z.re);
    return s * (N ** BigInt(5 - r));
  };
  const one = N ** 5n;
  switch (name) {
    case 'h1': return at('g', 2) + at('f', 3) - at('g', 5) - at('g', 1);
    case 'h2': return at('g', 3) - 2n * at('f', 2) - at('g', 2);
    case 'h3': return one + at('f', 4) - at('g', 5) - at('g', 1);
    case 'h4': return at('g', 3) - at('f', 1) - at('g', 2) - at('f', 3);
    case 'h5': return at('g', 3) - at('f', 1) - at('f', 4) - one;
    case 'h6a': return at('g', 1) - at('f', 1) - at('g', 2) - at('f', 3);
    case 'h6b': return at('g', 2) - at('f', 2) - at('f', 4) + at('f', 1);
  }
}
function PevalRat(p, An, Bd) { // p(An/Bd) * Bd^deg, exact integer
  const d = pdeg(p); let s = 0n;
  for (let i = 0; i <= d; i++) s += p[i] * An ** BigInt(i) * Bd ** BigInt(d - i);
  return s;
}
function spotCheck() {
  let n = 0, bad = 0; const samples = [];
  for (let B = 1n; B <= 12n; B++) for (let A = B + 1n; A <= 400n; A++) {
    // gcd filter
    let x = A, y = B; while (y) { const t = y; y = x % y; x = t; }
    if (x !== 1n) continue;
    const z8 = zpow(A, B, 8);
    if (z8.re <= 0n) continue; // ep<0: Re(z^8) > 0
    // window check: s=8 <=> phi in (pi/17, pi/16) <=> 16 < pi/phi < 17 (float screen, exact ep already OK)
    const phi = Math.atan(Number(B) / Number(A));
    const u = Math.PI / phi;
    if (!(u > 16 && u < 17)) continue;
    n++;
    for (const k of Object.keys(POLY)) {
      const gd = gameDiff(k, A, B);
      const pv = PevalRat(POLY[k].P, A, B);
      if (gd !== pv) { bad++; if (samples.length < 5) samples.push({ k, A: A.toString(), B: B.toString(), gd: gd.toString(), pv: pv.toString() }); }
    }
  }
  return { spots: n, mismatches: bad, samples };
}

// ---------- rational root exclusion ----------
function divisors(n) { // n > 0 BigInt
  const d = [];
  for (let i = 1n; i * i <= n; i++) if (n % i === 0n) { d.push(i); if (i * i !== n) d.push(n / i); }
  return d.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
function ratRootCheck(p, name) {
  // factor out t^k (root 0), then rational root theorem on the rest
  let q = trim(p.slice()); const roots = [];
  while (q.length > 0 && q[0] === 0n) { roots.push('0'); q = q.slice(1); }
  if (!q.length) return { name, note: 'zero polynomial' };
  const c0 = q[0], cn = q[q.length - 1];
  const d0 = divisors(c0 < 0n ? -c0 : c0), dn = divisors(cn < 0n ? -cn : cn);
  let tested = 0; const seen = new Set();
  for (const qq of dn) for (const pp of d0) for (const sg of [1n, -1n]) {
    const num = sg * pp;
    const d = pdeg(q); let s = 0n;
    for (let i = 0; i <= d; i++) s += q[i] * num ** BigInt(i) * qq ** BigInt(d - i);
    tested++;
    if (s === 0n) {
      // normalize fraction num/qq
      let a = num, b = qq; let gg = bigintGcd(a < 0n ? -a : a, b); a /= gg; b /= gg;
      const key = (b === 1n ? a.toString() : a.toString() + '/' + b.toString());
      if (!seen.has(key)) seen.add(key);
    }
  }
  return { name, c0: c0.toString(), cn: cn.toString(), candidates: tested, rationalRoots: roots.concat([...seen]) };
}

// ---------- rigorous bisection ----------
function bisect(p, loF, hiF) { // float bracket, returns 10^15-scale integer isolation
  const SC = 10n ** 15n;
  let lo = loF === Math.floor(loF) ? BigInt(loF) * SC : BigInt(Math.floor(loF * 1e15));
  let hi = BigInt(Math.floor(hiF * 1e15)) + 1n;
  const sv = (m) => { const d = pdeg(p); let s = 0n; for (let i = 0; i <= d; i++) s += p[i] * m ** BigInt(i) * SC ** BigInt(d - i); return s; };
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

// ---------- gcd over Z (primitive PRS) ----------
function content(a) { let g = 0n; for (const c of a) g = bigintGcd(g, c < 0n ? -c : c); return g || 1n; }
function bigintGcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; }
function pp(a) { const g = content(a); return a.map(c => c / g); }
function pdivmod(a, b) { // pseudo-remainder: lcb^{deg a - deg b + 1} a mod b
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
  while (b.length > 0) {
    const r = pdivmod(a, b);
    if (!r.length) return b; // b | a (both primitive) -> gcd = b
    a = b; b = pp(r);
  }
  return a;
}
// exact division (requires b | a over Z); returns null if not exact
function exactDiv(a, b) {
  const r = pdivmod(a, b);
  if (r.length) return null;
  // now find quotient: pseudo-division accumulates lc(b)^k; redo with fraction-free tracking
  // simple approach: long division with rational coefficients {n,d}
  const db = pdeg(b), lcb = b[db];
  let rem = a.map((c) => ({ n: c, d: 1n }));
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
  return q.map((c) => c.n * (D / c.d));
}

// ---------- main ----------
function main() {
  const out = { generated: new Date().toISOString(), allOK: true, checks: {} };

  // 1. polynomial degrees + leading/constant terms
  out.checks.polys = {};
  for (const k of Object.keys(POLY)) {
    const p = POLY[k].P;
    out.checks.polys[k] = { h: POLY[k].h, deg: pdeg(p), coeffs: p.map(String) };
  }

  // 2. float agreement
  const fc = floatCheck();
  out.checks.floatAgreement = fc;
  for (const f of fc) if (!(f.maxRel < 1e-9)) out.allOK = false;

  // 3. exact spot agreement
  const sc = spotCheck();
  out.checks.spotAgreement = sc;
  if (sc.mismatches !== 0) out.allOK = false;

  // 4. rational roots
  out.checks.rationalRoots = [];
  for (const k of Object.keys(POLY)) out.checks.rationalRoots.push(ratRootCheck(POLY[k].P, k));

  // 5. rigorous bisection for all 7 crossings (float brackets from xcheck)
  const brackets = {
    h1: [5.1744, 5.1745], h2: [5.2304, 5.2305], h3: [5.2354, 5.2355],
    h4: [5.2428, 5.2429], h5: [5.3312, 5.3313], h6a: [5.3409, 5.3410], h6b: [5.3409, 5.3410],
  };
  out.checks.bisection = {};
  for (const k of Object.keys(brackets)) {
    const r = bisect(POLY[k].P, brackets[k][0], brackets[k][1]);
    out.checks.bisection[k] = r;
    if (r.error) out.allOK = false;
  }

  // 6. gcd(h6a, h6b) — shared root?
  const g66 = pgcd(POLY.h6a.P, POLY.h6b.P);
  const q6a = pdivmod(POLY.h6a.P, g66), q6b = pdivmod(POLY.h6b.P, g66);
  out.checks.gcd_h6a_h6b = {
    deg: pdeg(g66), coeffs: g66.map(String),
    divides_h6a: q6a.length === 0, divides_h6b: q6b.length === 0,
  };
  if (q6a.length || q6b.length) out.allOK = false;
  // shared root: bisect g66 on the h6 bracket (exact sign change => common root in window;
  // with certify's mono uniqueness each of h6a,h6b has exactly one window root => t6a = t6b)
  const bg = bisect(g66, 5.3409, 5.3410);
  out.checks.gcd_h6a_h6b.bisection = bg;
  if (bg.error) out.allOK = false;
  out.checks.gcd_h6a_h6b.rationalRoots = ratRootCheck(g66, 'g66');
  // also gcd(h1,h3) for completeness
  const g13 = pgcd(POLY.h1.P, POLY.h3.P);
  out.checks.gcd_h1_h3 = { deg: pdeg(g13), coeffs: g13.map(String) };

  // 6b. MECHANISM of T6-COINCIDENCE: exact product identities + 2-term linear relation.
  // P6a == -2*(1+t)*(1+t^2)*g66,  P6b == +2*(1-t)*(t^2+4t+1)*g66  (coefficient-exact)
  const prodA = pscale(pmul(pmul([1n, 1n], onePt2), g66), -2n);
  const prodB = pscale(pmul(pmul(psub([1n], [0n, 1n]), [1n, 4n, 1n]), g66), 2n);
  const sameA = prodA.length === POLY.h6a.P.length && prodA.every((c, i) => c === POLY.h6a.P[i]);
  const sameB = prodB.length === POLY.h6b.P.length && prodB.every((c, i) => c === POLY.h6b.P[i]);
  // identity: (1-t)(t^2+4t+1)*P6a + (1+t)(1+t^2)*P6b == 0
  const relL = padd(pmul(pmul(psub([1n], [0n, 1n]), [1n, 4n, 1n]), POLY.h6a.P),
                    pmul(pmul([1n, 1n], onePt2), POLY.h6b.P));
  const relZero = relL.length === 0;
  // reduced gcd: g66hat = g66/(1+t^2) (deg 5), the true shared factor of the reduced forms
  const g66hat = exactDiv(g66, onePt2);
  out.checks.t6_mechanism = {
    P6a_eq_m2_1pt_1pt2_g66: sameA,
    P6b_eq_2_1mt_t24t1_g66: sameB,
    linear_relation_zero: relZero,
    relation: '(1-t)(t^2+4t+1)*P6a + (1+t)(1+t^2)*P6b == 0  <=>  same for h6a,h6b (scale (1+t^2)^5)',
    g66hat: g66hat ? { deg: pdeg(g66hat), coeffs: g66hat.map(String),
                       rationalRoots: g66hat ? ratRootCheck(g66hat, 'g66hat').rationalRoots : null } : null,
  };
  if (!sameA || !sameB || !relZero || !g66hat) out.allOK = false;

  // 6c. reduced forms: divide out all (1+t^2) factors (denominator artifacts), exact
  out.checks.reducedForms = {};
  for (const k of Object.keys(POLY)) {
    let p = POLY[k].P.slice(), m = 0;
    for (;;) { const r = pdivmod(p, onePt2); if (r.length === 0 && pdeg(p) >= 2) { p = exactDiv(p, onePt2); m++; } else break; }
    out.checks.reducedForms[k] = { deg: pdeg(p), onePt2Power: m, coeffs: p.map(String) };
  }

  // 6d. pairwise gcd table (real shared structure beyond (1+t^2) artifacts)
  const keys = Object.keys(POLY);
  out.checks.pairwiseGcd = [];
  for (let i = 0; i < keys.length; i++) for (let k2 = i + 1; k2 < keys.length; k2++) {
    const gg = pgcd(POLY[keys[i]].P, POLY[keys[k2]].P);
    if (pdeg(gg) >= 1) out.checks.pairwiseGcd.push({ pair: keys[i] + '&' + keys[k2], deg: pdeg(gg), coeffs: gg.map(String) });
  }

  // 7. P2 factorization: expect 2*t*(t+1)*(1+t^2)^2 * R(t), R = t^4-4t^3-6t^2-4t+9 (K2689 rho_8)
  const R88 = pscale([9n, -4n, -6n, -4n, 1n], 1n);
  const P2fac = pscale(pmul(pmul([0n, 1n], [1n, 1n]), pmul(pmul(pow1Pt2(2), R88), [2n])), 1n);
  // careful: 2*t*(t+1)*(1+t^2)^2*R
  const P2expected = pmul(pmul(pmul([0n, 1n], [1n, 1n]), pow1Pt2(2)), pscale(R88, 2n));
  void P2fac;
  const same = P2expected.length === POLY.h2.P.length && P2expected.every((c, i) => c === POLY.h2.P[i]);
  out.checks.P2_factorization = {
    equals_2t_t1_1t2squared_R: same,
    R: R88.map(String),
  };
  if (!same) out.allOK = false;

  console.log(JSON.stringify(out, null, 1));
}
main();
