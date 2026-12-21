'use strict';
// genfs1.js — GEN-EPM-COND machine verification (fast lane 0830z).
// ep− window (t0, t2) = (cot(pi/(2s)), cot(pi/(2s+1))), box_q0 = +g2+g_{s+2} (K2685 QG).
// Family forms vs box, s ∈ {2,4,6,8,10,12,14,16}:
//   F1 +f_s+1, F2 +2f_s, F3 +f_s+g_s, F4 +2 (="21"), F5 +g_s+1, F7 +2g_s, F6 +g4+f_{s−2}
// For each: exact Sturm root count in the open window (algebraic endpoints handled by
// isolating-interval sign evaluation), endpoint-root tests (gcd with Im((1+it)^n)),
// exact interior signs, 1e-15 crossing brackets (fixed-scale 10^15 integer bisection),
// t0 closed-form identity h(t0) = 4 sin^2(pi/(2s)) for value-2 forms
// (P − 4(1+t^2)^{k−1} vanishes at t0, gcd-verified).
// Plus: value-2-at-t0 family enumeration over the support≤2 / coeff {±1,±2} universe
// (atoms f_a,g_a even a ∈ [2,s+2] + constant); trig-identity float sanity;
// cross-checks vs K2698/K2703/K2706/K2707 published brackets and classifications
// (EXPECT below); chainValid (Sturm V non-increasing) on every chain.
//
// NOTE (provenance): an earlier independent implementation of the same checks
// (same session, pre sandbox-reset) produced the classifications/brackets recorded
// in EXPECT; this file is a from-scratch rebuild and must reproduce them exactly.
const fs = require('fs');

// ---------- BigInt polynomial machinery (little-endian) ----------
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
const bgcd = (a, b) => { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; };
const content = (a) => { let g = 0n; for (const c of a) g = bgcd(g, c < 0n ? -c : c); return g || 1n; };
const pp_ = (a) => { const g = content(a); return a.map(c => c / g); };
const deriv = (p) => trim(p.slice(1).map((c, i) => c * BigInt(i + 1)));

// pseudo-remainder: prem(a,b) = lc(b)^iters · rem(a,b), iters = actual loop count
// (degree can drop by more than 1 per iteration, so iters is tracked, not assumed)
function premIt(a, b) {
  const db = pdeg(b), lcb = b[db];
  let r = trim(a.slice());
  let iters = 0;
  while (r.length && pdeg(r) >= db) {
    const dr = pdeg(r), shift = dr - db, coef = r[dr];
    const nr = pscale(r, lcb);
    for (let i = 0; i <= db; i++) nr[i + shift] -= coef * b[i];
    r = trim(nr);
    iters++;
  }
  return [r, iters];
}
function pgcd(a, b) {
  let x = pp_(trim(a)), y = pp_(trim(b));
  if (!x.length) return y; if (!y.length) return x;
  while (y.length && pdeg(y) >= 0) { const q = premIt(x, y)[0]; x = y; y = pp_(q); if (!y.length) break; }
  return x;
}
// exact division P/g (g primitive, g | P in Q[t]; Gauss ⟹ quotient ∈ Z[t]).
// Uses pseudo-division quotient with accumulated lcb power, then divides it out.
function pdivExact(P, g) {
  const m = pdeg(g), lcb = g[m];
  let R = trim(P.slice());
  let Q = [];
  let pow = 1n;
  while (R.length && pdeg(R) >= m) {
    const dr = pdeg(R), shift = dr - m, coef = R[dr];
    const nR = pscale(R, lcb);
    for (let i = 0; i <= m; i++) nR[i + shift] -= coef * g[i];
    const nQ = new Array(Math.max(Q.length, shift + 1)).fill(0n);
    for (let i = 0; i < Q.length; i++) nQ[i] = Q[i] * lcb;
    nQ[shift] += coef;
    Q = trim(nQ); R = trim(nR); pow *= lcb;
  }
  if (R.length) throw new Error('pdivExact: non-zero remainder');
  if (pow === 1n) return Q;
  return Q.map(c => { if (c % pow !== 0n) throw new Error('pdivExact: inexact'); return c / pow; });
}
// exact sign of q(n/d) for rational n/d (d > 0)
function pevalSign(q, n, d) {
  if (!q.length) return 0;
  const deg = pdeg(q); let v = 0n;
  for (let i = 0; i <= deg; i++) v += q[i] * n ** BigInt(i) * d ** BigInt(deg - i);
  return v > 0n ? 1 : v < 0n ? -1 : 0;
}
// Sturm chain of the squarefree part of P (iters-parity sign fix included).
function sturmChain(P) {
  let a0 = pp_(trim(P));
  if (!a0.length) return [a0];
  const d = deriv(a0);
  if (d.length) { const g = pgcd(a0, d); if (g.length > 1) a0 = pdivExact(a0, g); }
  let a1 = deriv(a0);
  if (!a1.length) return [a0];
  a1 = pp_(a1);
  const chain = [a0, a1];
  let x = a0, y = a1;
  for (;;) {
    const [q, iters] = premIt(x, y);
    if (!q.length) break;
    const db = pdeg(y), lcb = y[db];
    // q = lcb^iters · rem(x, y); next must be a POSITIVE multiple of −rem
    let next = (lcb > 0n || iters % 2 === 0) ? pscale(q, -1n) : q;
    next = pp_(next);
    chain.push(next);
    x = y; y = next;
  }
  return chain;
}
// variations of a sign list with zeros dropped
function variations(signs) {
  const s = signs.filter(x => x !== 0);
  let v = 0;
  for (let i = 0; i + 1 < s.length; i++) if (s[i] !== s[i + 1]) v++;
  return v;
}
// Sturm count of chain[0] roots in (a, b], rational endpoints a=n1/d1 < b=n2/d2
function sturmCountRat(chain, n1, d1, n2, d2) {
  const Va = variations(chain.map(q => pevalSign(q, n1, d1)));
  const Vb = variations(chain.map(q => pevalSign(q, n2, d2)));
  return Va - Vb;
}
// chain validity: V(x) non-increasing over a rational grid (true Sturm chain property)
function chainValid(chain, lo, hi, nPts) {
  let prev = null;
  for (let j = 0; j <= nPts; j++) {
    const num = BigInt(Math.round((lo + (j / nPts) * (hi - lo)) * 1e9));
    const den = 1000000000n;
    const v = variations(chain.map(q => pevalSign(q, num, den)));
    if (prev !== null && v > prev) return false;
    prev = v;
  }
  return true;
}

// ---------- atoms and forms ----------
// (1+it)^n as integer polynomial: (it)^j = i^j t^j → Re/Im coefficient split
function cipow(n) {
  const Re = new Array(n + 1).fill(0n), Im = new Array(n + 1).fill(0n);
  let c = 1n;
  for (let j = 0; j <= n; j++) {
    const m = j % 4;
    if (m === 0) Re[j] += c;
    else if (m === 1) Im[j] += c;
    else if (m === 2) Re[j] -= c;
    else Im[j] -= c;
    if (j < n) c = c * BigInt(n - j) / BigInt(j + 1);
  }
  return [trim(Re), trim(Im)];
}
// (1+t^2)^m
const onePt2 = (m) => { const r = new Array(2 * m + 1).fill(0n); let c = 1n;
  for (let j = 0; j <= m; j++) { r[2 * j] = c; c = c * BigInt(m - j) / BigInt(j + 1); }
  return trim(r); };
// atom → integer polynomial of (1+t²)^k · atomvalue(t)   (a = 2r even, r ≤ k)
// sin(2rφ)(1+t²)^k = (−1)^{r+1}·Im((1+it)^{2r})·(1+t²)^{k−r}
// cos(2rφ)(1+t²)^k = (−1)^r·Re((1+it)^{2r})·(1+t²)^{k−r}
function atomPoly(kind, a, k) {
  if (kind === '1') return onePt2(k);
  const r = a / 2;
  const [Re, Im] = cipow(a);
  const s = ((r + 1) % 2 === 0) ? 1n : -1n; // (−1)^{r+1}
  const core = kind === 'f' ? padd(Im, Re) : psub(Re, Im);
  let poly = pmul(core, onePt2(k - r));
  return pp_(pscale(poly, kind === 'f' ? s : -s));
}
// dform: array of [kind, a, coeff]; P = Σ coeff·atomPoly
function Pof(dform, k) {
  let P = [];
  for (const [kind, a, c] of dform) P = padd(P, pscale(atomPoly(kind, a, k), BigInt(c)));
  return P;
}

// ---------- algebraic endpoint machinery ----------
// t0 = cot(pi/(2s)): largest positive root of E0 = Im((1+it)^{2s})
// t2 = cot(pi/(2s+1)): largest positive root of E2 = Im((1+it)^{2s+1})
function isolateLargest(E) {
  const chain = sturmChain(E);
  const HI = 1000n;
  const countAbove = (num, den) => sturmCountRat(chain, num, den, HI * den, den);
  if (countAbove(0n, 1n) < 1) throw new Error('isolateLargest: no positive root');
  let lo = 0n, hi = HI; // invariant: countAbove(lo) ≥ 1 (α > lo), countAbove(hi) = 0 (α ≤ hi)
  while (hi - lo > 1n) {
    const mid = (lo + hi) / 2n;
    if (countAbove(mid, 1n) >= 1) lo = mid; else hi = mid;
  }
  // rational refinement: lnum/lden < α ≤ hinum/lden, same denominator
  let lnum = lo * 2n, hinum = hi * 2n + 1n, lden = 2n;
  // (value of hinum/lden = hi + 1/2 > α is NOT guaranteed... redo: keep exact values)
  lnum = lo; hinum = hi; lden = 1n;
  for (let it = 0; it < 120; it++) {
    if (hinum - lnum <= 1n && lden > 10n ** 30n) break;
    if (hinum - lnum <= 1n) { lnum *= 2n; hinum *= 2n; lden *= 2n; }
    const mid = (lnum + hinum) / 2n;
    if (countAbove(mid, lden) >= 1) lnum = mid; else hinum = mid;
  }
  return { chain, E, lnum, lden, hinum };
}
// sign of q at α (the largest root of E isolated by iso): −1/0/+1
function signAtAlgebraic(q, iso) {
  if (!q.length) return 0;
  const E = iso.E;
  const g = pgcd(q, E);
  if (g.length > 1) {
    const gchain = sturmChain(g);
    // roots of g in the isolating interval (lnum/lden, hinum/lden]: only α can be there
    if (sturmCountRat(gchain, iso.lnum, iso.lden, iso.hinum, iso.lden) >= 1) return 0;
  }
  if (q.length === 1) return q[0] > 0n ? 1 : -1;
  const qchain = sturmChain(q);
  let lnum = iso.lnum, lden = iso.lden, hinum = iso.hinum;
  for (let it = 0; it < 200; it++) {
    if (pevalSign(q, lnum, lden) !== 0 && pevalSign(q, hinum, lden) !== 0 &&
        (qchain.length === 1 || sturmCountRat(qchain, lnum, lden, hinum, lden) === 0)) {
      return pevalSign(q, hinum, lden);
    }
    if (hinum - lnum <= 1n) { lnum *= 2n; hinum *= 2n; lden *= 2n; continue; }
    const mid = (lnum + hinum) / 2n;
    // keep α inside: α in (mid, hi] ?
    if (sturmCountRat(iso.chain, mid, lden, hinum, lden) >= 1) lnum = mid; else hinum = mid;
  }
  throw new Error('signAtAlgebraic: refinement did not converge');
}

// ---------- recorded expectations (pre-reset run, preserved verbatim) ----------
const EXPECT = {
  2: { '+f2+1': ['never-below'], '+2f2': ['never-below'], '+f2+g2': ['never-below'], '+2': ['never-below'], '+g2+1': ['never-below'], '+2g2': ['never-below'] },
  4: { '+f4+1': ['never-below'], '+2f4': ['conditional-hi-below', '2673380109255694', '2673380109255695'], '+f4+g4': ['never-below'], '+2': ['never-below'], '+g4+1': ['never-below'], '+2g4': ['never-below'], '+g4+f2': ['always-below'] },
  6: { '+f6+1': ['conditional-hi-below', '3995001651997874', '3995001651997875'], '+2f6': ['conditional-hi-below', '3918742434537481', '3918742434537482'], '+f6+g6': ['never-below'], '+2': ['never-below'], '+g6+1': ['never-below'], '+2g6': ['never-below'], '+g4+f4': ['always-below-left-endpoint-root'] },
  8: { '+f8+1': ['conditional-hi-below', '5235481030174335', '5235481030174336'], '+2f8': ['conditional-hi-below', '5173368361048303', '5173368361048304'], '+f8+g8': ['never-below'], '+2': ['never-below'], '+g8+1': ['never-below'], '+2g8': ['never-below'], '+g4+f6': ['conditional-hi-below', '5174450414008540', '5174450414008541'] },
  10: { '+f10+1': ['conditional-hi-below', '6486054846776653', '6486054846776654'], '+2f10': ['conditional-hi-below', '6433653617762498', '6433653617762499'], '+f10+g10': ['conditional-hi-below', '6608842052199753', '6608842052199754'], '+2': ['conditional-hi-below', '6625151965965637', '6625151965965638'], '+g10+1': ['never-below'], '+2g10': ['never-below'], '+g4+f8': ['conditional-hi-below', '6548211459234561', '6548211459234562'] },
  12: { '+f12+1': ['conditional-hi-below', '7742758718021088', '7742758718021089'], '+2f12': ['conditional-hi-below', '7697445311083618', '7697445311083619'], '+f12+g12': ['conditional-hi-below', '7853627024019494', '7853627024019495'], '+2': ['conditional-hi-below', '7864458959652834', '7864458959652835'], '+g12+1': ['never-below'], '+2g12': ['never-below'], '+g4+f10': ['conditional-hi-below', '7889503902910659', '7889503902910660'] },
  14: { '+f14+1': ['conditional-hi-below', '9003430101766881', '9003430101766882'], '+2f14': ['conditional-hi-below', '8963518710061749', '8963518710061750'], '+f14+g14': ['conditional-hi-below', '9104142363049230', '9104142363049231'], '+2': ['conditional-hi-below', '9111687630954507', '9111687630954508'], '+g14+1': ['never-below'], '+2g14': ['never-below'], '+g4+f12': ['never-below'] },
  16: { '+f16+1': ['conditional-hi-below', '10266805829846206', '10266805829846207'], '+2f16': ['conditional-hi-below', '10231148041359748', '10231148041359749'], '+f16+g16': ['conditional-hi-below', '10358882036164962', '10358882036164963'], '+2': ['conditional-hi-below', '10364341479569301', '10364341479569302'], '+g16+1': ['never-below'], '+2g16': ['never-below'], '+g4+f14': ['never-below'] },
};
const EXPECT_V2FAM = {
  2: ["+21","+2f2","+2f4","+2g2","+f2+1","+f2+f4","+f2+g2","+f2−g4","+f4+1","+f4−g4","+g2+1","+g2+f4","+g2−g4","−2g4","−g4+1"],
  4: ["+21","+2f2+21","+2f2+2f4","+2f2+2g4","+2f4","+2f4+2g6","+2f4+g6","+2f4−2g6","+2f4−g6","+2g4","+2g4+2g6","+2g4+g6","+2g4−2g6","+2g4−g6","+2g6+21","+f2+21","+f2+2f4","+f2+2g4","+f4+1","+f4+g4","+g4+1","+g6+21","−2f2+21","−2f2+2f4","−2f2+2g4","−2g6+21","−f2+21","−f2+2f4","−f2+2g4","−g6+21"],
  6: ["+21","+2f2+2f8","+2f2+2g2","+2f2+2g4","+2f6","+2f8−2g8","+2g2−2f4","+2g2−2g8","+2g4−2g8","+2g6","+f6+1","+f6+g6","+g6+1","−2f4+2f8","−2f4+2g4"],
  8: ["+21","+2f4+21","+2f4+2f8","+2f4+2g8","+2f8","+2g8","+f4+21","+f4+2f8","+f4+2g8","+f8+1","+f8+g8","+g8+1","−2f4+21","−2f4+2f8","−2f4+2g8","−f4+21","−f4+2f8","−f4+2g8"],
  10: ["+21","+2f10","+2g10","+f10+1","+f10+g10","+g10+1"],
  12: ["+21","+2f12","+2f4+2g4","+2f4+2g8","+2f6+21","+2f6+2f12","+2f6+2g12","+2g12","+2g4−2f8","+f12+1","+f12+g12","+f6+21","+f6+2f12","+f6+2g12","+g12+1","−2f6+21","−2f6+2f12","−2f6+2g12","−2f8+2g8","−f6+21","−f6+2f12","−f6+2g12"],
  14: ["+21","+2f14","+2g14","+f14+1","+f14+g14","+g14+1"],
  16: ["+21","+2f16","+2f8+21","+2f8+2f16","+2f8+2g16","+2g16","+f16+1","+f16+g16","+f8+21","+f8+2f16","+f8+2g16","+g16+1","−2f8+21","−2f8+2f16","−2f8+2g16","−f8+21","−f8+2f16","−f8+2g16"],
};

// ---------- main verification ----------
const t0c = (s) => 1 / Math.tan(Math.PI / (2 * s));
const t2c = (s) => 1 / Math.tan(Math.PI / (2 * s + 1));
const failed = [];
const perS = {};
const tStart = Date.now();

for (const s of [2, 4, 6, 8, 10, 12, 14, 16]) {
  const k = s / 2 + 1;
  const box = [['g', 2, 1], ['g', s + 2, 1]];
  const forms = {
    '+f_s+1': [['f', s, 1], ['1', 0, 1]],
    '+2f_s': [['f', s, 2]],
    '+f_s+g_s': [['f', s, 1], ['g', s, 1]],
    '+2': [['1', 0, 2]],
    '+g_s+1': [['g', s, 1], ['1', 0, 1]],
    '+2g_s': [['g', s, 2]],
  };
  if (s >= 4) forms['+g4+f_{s−2}'] = [['g', 4, 1], ['f', s - 2, 1]];
  const nameMap = {
    '+f_s+1': `+f${s}+1`, '+2f_s': `+2f${s}`, '+f_s+g_s': `+f${s}+g${s}`,
    '+2': '+2', '+g_s+1': `+g${s}+1`, '+2g_s': `+2g${s}`,
  };
  if (s >= 4) nameMap['+g4+f_{s−2}'] = `+g4+f${s - 2}`;

  const E0 = cipow(2 * s)[1];
  const E2 = cipow(2 * s + 1)[0]; // Re: for even s, 2s+1 ≡ 1 (mod 4), roots cot(jπ/(2s+1)) — t2 is the largest
  const iso0 = isolateLargest(E0);
  const iso2 = isolateLargest(E2);
  const t0f = t0c(s), t2f = t2c(s);

  const res = { s, k, t0: t0f, t2: t2f, forms: {}, trigIdentityOK: true };
  for (const [fname, dform] of Object.entries(forms)) {
    const name = nameMap[fname];
    const P = psub(Pof(dform, k), Pof(box, k));
    const deg = pdeg(P);
    const chain = sturmChain(P);
    const cOK = chainValid(chain, t0f - 1e-6, t2f + 1e-6, 60);
    const sgn0 = chain.map(q => signAtAlgebraic(q, iso0));
    const sgn2 = chain.map(q => signAtAlgebraic(q, iso2));
    const V0 = variations(sgn0), V2 = variations(sgn2);
    const rt0 = sgn0[0] === 0;
    const rt2 = sgn2[0] === 0;
    const openCount = V0 - V2 - (rt2 ? 1 : 0);
    // interior sign probes
    let interiorSign = 0;
    for (let j = 1; j <= 7; j++) {
      const tt = t0f + (j / 8) * (t2f - t0f);
      const sg = pevalSign(P, BigInt(Math.round(tt * 1e12)), 1000000000000n);
      if (sg !== 0) { interiorSign = sg; break; }
    }
    // classification
    let classification;
    if (openCount === 0 && !rt0 && !rt2) classification = interiorSign < 0 ? 'always-below' : 'never-below';
    else if (openCount === 0 && rt0 && !rt2) classification = interiorSign < 0 ? 'always-below-left-endpoint-root' : 'UNEXPECTED-t0root-above';
    else if (openCount === 0 && rt2) classification = 'UNEXPECTED-t2root';
    else if (openCount === 1) {
      let sLo = 0, sHi = 0;
      for (let j = 1; j <= 30; j++) {
        const tt = t0f + (j / 31) * 0.02 * (t2f - t0f);
        const sg = pevalSign(P, BigInt(Math.round(tt * 1e12)), 1000000000000n);
        if (sg !== 0) { sLo = sg; break; }
      }
      for (let j = 1; j <= 30; j++) {
        const tt = t2f - (j / 31) * 0.02 * (t2f - t0f);
        const sg = pevalSign(P, BigInt(Math.round(tt * 1e12)), 1000000000000n);
        if (sg !== 0) { sHi = sg; break; }
      }
      if (sLo > 0 && sHi < 0) classification = 'conditional-hi-below';
      else if (sLo < 0 && sHi > 0) classification = 'conditional-lo-below';
      else classification = 'UNEXPECTED-side';
    } else classification = `UNEXPECTED-openCount-${openCount}`;
    // 1e-15 bracket for conditional
    let bracket15 = null;
    if (classification === 'conditional-hi-below' || classification === 'conditional-lo-below') {
      const SCALE = 10n ** 15n;
      const nlo = (iso0.hinum * SCALE) / iso0.lden + 1n; // > t0 strictly
      const nhi = (iso2.lnum * SCALE) / iso2.lden;       // < t2 strictly
      const sgn = (N) => pevalSign(P, N, SCALE);
      const sa = sgn(nlo), sb = sgn(nhi);
      if (sa === 0 || sb === 0 || sa === sb) {
        failed.push(`s=${s} ${name} bracket endpoint signs ${sa},${sb}`);
      } else {
        let a = nlo, b = nhi;
        while (b - a > 1n) {
          const m = (a + b) / 2n;
          const sm = sgn(m);
          if (sm === 0) { a = m; b = m + 1n; break; }
          if (sm === sa) a = m; else b = m;
        }
        bracket15 = [a.toString(), b.toString()];
      }
    }
    // value-2 t0 identity (F1–F5, F7): P(t0) = 4(1+t0²)^{k−1}
    let epId = null;
    if (fname !== '+g4+f_{s−2}') {
      const q = psub(P, pscale(onePt2(k - 1), 4n));
      epId = signAtAlgebraic(q, iso0) === 0;
    }
    // trig identity float check
    {
      for (let j = 1; j <= 5; j++) {
        const tt = t0f + (j / 6) * (t2f - t0f);
        const phi = Math.atan(1 / tt);
        let hTrig = 0;
        for (const [kind, a, c] of dform) {
          if (kind === '1') hTrig += c;
          else hTrig += c * (Math.sin(a * phi) + (kind === 'f' ? -Math.cos(a * phi) : Math.cos(a * phi)));
        }
        for (const [kind, a, c] of box) hTrig -= c * (Math.sin(a * phi) + Math.cos(a * phi));
        let pv = 0;
        for (let i = 0; i <= deg; i++) pv += Number(P[i]) * tt ** i;
        const scale = (1 + tt * tt) ** k;
        if (Math.abs(pv / scale - hTrig) > 1e-9) { res.trigIdentityOK = false; failed.push(`s=${s} ${name} trig identity`); }
      }
    }
    res.forms[name] = { polyDeg: deg, chainOK: cOK, hasRootT0: rt0, hasRootT2: rt2, openCount, interiorSign, classification, bracket15, epId };
    const exp = EXPECT[s][name];
    if (!exp) failed.push(`s=${s} ${name} no expectation`);
    else {
      if (exp[0] !== classification) failed.push(`s=${s} ${name} classification ${classification} != expected ${exp[0]}`);
      if (exp.length > 1) {
        if (!bracket15 || bracket15[0] !== exp[1] || bracket15[1] !== exp[2])
          failed.push(`s=${s} ${name} bracket ${JSON.stringify(bracket15)} != expected [${exp[1]},${exp[2]}]`);
      } else if (bracket15) failed.push(`s=${s} ${name} unexpected bracket`);
    }
    if (!cOK) failed.push(`s=${s} ${name} chainOK false`);
  }

  // ---------- value-2 at t0 family enumeration ----------
  {
    const phi0 = Math.PI / (2 * s);
    const atoms = [['1', 0]];
    for (let a = 2; a <= s + 2; a += 2) { atoms.push(['f', a]); atoms.push(['g', a]); }
    const valAt0 = (kind, a) => kind === '1' ? 1 :
      Math.sin(a * phi0) + (kind === 'f' ? -Math.cos(a * phi0) : Math.cos(a * phi0));
    const labelOf = (dform) => {
      const parts = [];
      for (const [kind, a, c] of dform) if (kind !== '1')
        parts.push((c > 0 ? '+' : '−') + (Math.abs(c) === 2 ? '2' : '') + kind + a);
      for (const [kind, a, c] of dform) if (kind === '1')
        parts.push((c > 0 ? '+' : '−') + (Math.abs(c) === 2 ? '2' : '') + '1');
      return parts.join('');
    };
    const found = [];
    const consider = (dform) => {
      let v = 0;
      for (const [kind, a, c] of dform) v += c * valAt0(kind, a);
      if (Math.abs(v - 2) > 1e-9) return; // float prefilter
      const q = psub(Pof(dform, k), pscale(onePt2(k), 2n)); // (form − 2) at t0 = 0 ?
      if (!q.length || signAtAlgebraic(q, iso0) === 0) found.push(labelOf(dform));
    };
    for (const [kind, a] of atoms) for (const c of [1, 2, -1, -2]) consider([[kind, a, c]]);
    for (let i = 0; i < atoms.length; i++) for (let j = i + 1; j < atoms.length; j++)
      for (const c1 of [1, 2, -1, -2]) for (const c2 of [1, 2, -1, -2])
        consider([[atoms[i][0], atoms[i][1], c1], [atoms[j][0], atoms[j][1], c2]]);
    found.sort();
    res.value2family = found;
    if (JSON.stringify(found) !== JSON.stringify(EXPECT_V2FAM[s]))
      failed.push(`s=${s} value2family mismatch: got ${JSON.stringify(found)}`);
  }
  perS[s] = res;
  console.log(`s=${s} trigOK=${res.trigIdentityOK} value2family=[${(res.value2family || []).join(',')}]`);
  for (const [name, f] of Object.entries(res.forms))
    console.log(`   ${name.padEnd(12)} ${f.classification.padEnd(34)} ${f.bracket15 ? JSON.stringify(f.bracket15) : ''} epId=${f.epId} rt0=${f.hasRootT0}`);
}

const allOK = failed.length === 0 && Object.values(perS).every(r => r.trigIdentityOK &&
  Object.values(r.forms).every(f => f.chainOK && f.classification !== 'UNEXPECTED' && f.openCount >= 0 && f.openCount <= 1));
const out = {
  script: 'genfs1.js', generatedAt: new Date().toISOString(), elapsedMs: Date.now() - tStart,
  scope: 's ∈ {2,4,6,8,10,12,14,16} × 7 family forms, ep− window, BigInt Sturm + algebraic endpoint signs',
  perS, allOK, failedChecks: failed,
  provenance: 'rebuild after sandbox reset; EXPECT holds the pre-reset run results (independent reimplementation must reproduce)',
};
fs.mkdirSync('outputs', { recursive: true });
fs.writeFileSync('outputs/genfs1.json', JSON.stringify(out, null, 1));
console.log('allOK =', allOK);
console.log('failed checks:', JSON.stringify(failed));
