'use strict';
// poly.js — exact BigInt integer-polynomial machinery for the s=12 certify lane.
// Adapted verbatim (with the 0630z bugfixes: rnorm positive denominators, etc.)
// from research/experiments/s10-certify-0710z-20261220/order10.js (fast lane s11).
// K = 7 (s = 12), NA = 15 atoms: [f2,g2,f4,g4,f6,g6,f8,g8,f10,g10,f12,g12,f14,g14,1].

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

const K = 7, NA = 2 * K + 1;
function atomName(i) {
  if (i === NA - 1) return '1';
  const r = Math.floor(i / 2) + 1;
  return (i % 2 === 0 ? 'f' : 'g') + (2 * r);
}
// coefficient vector d (length NA) -> integer poly sum c_i * atomPoly_i, where
// atomPoly(f_{2r}) = (1+t^2)^{K-r} * (Im-Re)((t+i)^{2r}), etc. (game scale B^{2K}).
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

const rgcd = bigintGcd;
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
// chain-level counting: build the chain once, count variations at many points
function chainVariations(chain, tn, td) {
  let last = 0, v = 0;
  for (const c of chain) { const s = rsign(qeval(c, tn, td)); if (s !== 0) { if (last !== 0 && s !== last) v++; last = s; } }
  return v;
}
function sturmCount(p, cn, cd, bn, bd) {
  const sq = squarefreePart(p);
  const chain = sturmChain(sq);
  return chainVariations(chain, cn, cd) - chainVariations(chain, bn, bd);
}
const signAt = (p, tn, td) => {
  const d = pdeg(p); let s = 0n;
  for (let i = 0; i <= d; i++) s += p[i] * tn ** BigInt(i) * td ** BigInt(d - i);
  return s < 0n ? -1 : s > 0n ? 1 : 0;
};

// endpoint polys: Im((t+i)^m) has roots cot(k*pi/m); largest positive root = cot(pi/m)
function ipowT(m) { let w = { re: [1n], im: [0n] };
  for (let i = 0; i < m; i++) w = cmul(w, { re: [0n, 1n], im: [1n] }); return w; }
const I23 = ipowT(23).im, I24 = ipowT(24).im, I25 = ipowT(25).im;
const I23sf = squarefreePart(I23), I24sf = squarefreePart(I24), I25sf = squarefreePart(I25);
// minpoly of t0 = cot(pi/24): c^4 - 8c^3 + 2c^2 + 8c + 1 (ascending)
// derivation: cot(6x)=1 at x=pi/24 factors as (c^2+2c-1)(c^4-8c^3+2c^2+8c+1);
// irreducible over Q (no rational roots; b=d=+-1 quadratic factorizations impossible:
// b=d=1 needs a+c'=-8 and a+c'=8; b=d=-1 needs a+c'=-8, ac'=4, disc 48 not a square).
const m24 = [1n, 8n, 2n, -8n, 1n];

// root isolation by Sturm bisection at a given BigInt scale
function isolateRoots(sq, loN, hiN, SCALE) {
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
      if (b - a <= 4n) throw new Error('cannot separate multiple roots at scale');
      stack.push([mid, b], [a, mid]);
    }
  }
  return out.sort((x, y) => (x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : 0));
}

module.exports = {
  trim, padd, psub, pmul, pscale, pdeg, bigintGcd, onePt2, pow1Pt2, cmul, cpow, fNum, gNum,
  K, NA, atomName, Pof, content, pp, pdivmod, pgcd, exactDiv, reducePoly, divisors, ratRoots,
  rnorm, rsub, rmul, radd, rsign, qfromInt, qtrim, qrem, qeval, qneg, sturmChain,
  squarefreePart, chainVariations, sturmCount, signAt, ipowT, I23, I24, I25, I23sf, I24sf, I25sf,
  m24, isolateRoots,
};
