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

// ---------------- refine: 1e-15 brackets for the NEW conditional crossings ----------------
// For each new conditional form (+2f10, +21, +f10+g10), the in-window root r
// (simple, since squarefreePart was used for counting but `reduced` may have
// multiplicity; signAt on `reduced` still flips only at odd-multiplicity roots,
// and the formscan proved exactly one sign flip in-window) is bisected at
// 1e-15 integer scale starting from the 1e-12 bracket.
function main() {
  const out = { generated: new Date().toISOString(), script: 'refine10m.js', targets: [] };
  const boxq0 = new Array(NA).fill(0);
  boxq0[1] = 1; boxq0[2 * (K - 1) + 1] = 1; // +g2+g12
  const targets = [
    { name: '+2f10', bracket12: [6433653617762n, 6433653617765n], kind: 'new' },
    { name: '+21',   bracket12: [6625151965965n, 6625151965966n], kind: 'new' },
    { name: '+f10+g10', bracket12: [6608842052199n, 6608842052202n], kind: 'new' },
    { name: '+f10+1', bracket12: [6486054846775n, 6486054846778n], kind: 'prescan-known', tFloat: '6.4860548467766534' },
    { name: '+g4+f8', bracket12: [6548211459234n, 6548211459237n], kind: 'prescan-known', tFloat: '6.5482114592345635' },
    { name: '+g6+f8', bracket12: [6571333056962n, 6571333056965n], kind: 'prescan-known', tFloat: '6.571333056963857' },
  ];
  // atom index map: atomName(i) for K=6: 0..12 -> f0..f6? check names
  // build forms and pick by name (same enumeration as formscan10m)
  const all = [];
  for (let p = 0; p < NA; p++) for (const s of [1, -1]) {
    const c = new Array(NA).fill(0); c[p] = s;
    all.push({ c, name: (s > 0 ? '+' : '-') + atomName(p) });
    const c2 = new Array(NA).fill(0); c2[p] = 2 * s;
    all.push({ c: c2, name: (s > 0 ? '+' : '-') + '2' + atomName(p) });
  }
  for (let p = 0; p < NA; p++) for (let q = p + 1; q < NA; q++)
    for (const sp of [1, -1]) for (const sq of [1, -1]) {
      const c = new Array(NA).fill(0); c[p] = sp; c[q] = sq;
      all.push({ c, name: (sp > 0 ? '+' : '-') + atomName(p) + (sq > 0 ? '+' : '-') + atomName(q) });
    }
  const S15 = 10n ** 15n;
  for (const t of targets) {
    const f = all.find(x => x.name === t.name);
    const d = f.c.map((x, i) => x - boxq0[i]);
    const P = Pof(d);
    const { reduced } = reducePoly(P);
    // sanity: exactly one sign flip in the 1e-12 bracket on `reduced`
    const sLo = signAt(reduced, t.bracket12[0], 10n ** 12n);
    const sHi = signAt(reduced, t.bracket12[1], 10n ** 12n);
    // bisect at 1e-15: lo15 = bracket12[0]*1000, hi15 = bracket12[1]*1000
    let lo = t.bracket12[0] * 1000n, hi = t.bracket12[1] * 1000n;
    const sBelow = signAt(reduced, hi, S15); // sign on the below side (high t)
    while (hi - lo > 1n) {
      const mid = (lo + hi) / 2n;
      const s = signAt(reduced, mid, S15);
      if (s === sBelow) hi = mid; else lo = mid;
    }
    // final: sign(lo/1e15) != sBelow, sign(hi/1e15) == sBelow, hi-lo == 1
    const ok = signAt(reduced, lo, S15) !== sBelow && signAt(reduced, hi, S15) === sBelow && hi - lo === 1n;
    // verify: no rational root of reduced in window (irrationality support, already in formscan)
    const rr = ratRoots(reduced).filter(([p, q]) => q > 0n && inWindowRational(p, q));
    out.targets.push({
      name: t.name, signBelowSide: sBelow < 0 ? 'below(negative)' : 'positive',
      sLo12: sLo, sHi12: sHi,
      bracket15: [lo.toString(), hi.toString()],
      width: '1e-15', ok, rationalRootsInWindow: rr.length,
      kind: t.kind,
      // prescan float consistency at the prescan's own accuracy (1e-12):
      tFloatWithin1e12: t.tFloat ? Math.abs(parseFloat(t.tFloat) - (Number(lo) + 0.5) / 1e15) < 1e-12 : null,
    });
  }
  out.allOK = out.targets.every(t => t.ok && t.rationalRootsInWindow === 0 && t.signBelowSide === 'below(negative)');
  console.log(JSON.stringify(out, null, 1));
}
main();
