'use strict';
/*
 * Kit: diag-vertex-odd (odd-m diagonal lattice family, Voronoi structure)
 *
 * THEOREM (per-m, machine-verified, m in {3,5,7,9,11,13,15,17}):
 *   For odd m >= 3, let h = 1/m, u = h^2, chi = +1 if m≡1 (mod 4) else -1.
 *   (a) rel(L_m) = 30 closed-form vectors:
 *         T  = ±(0, 2h)                                          (2)
 *         E  = ±(e_i^b, ±h), i=1..3, all sign combos              (12)
 *         S  = for each s in {±1}^3, sigma(s) = chi*sgn(s1 s2 s3):
 *              ±(s/2, sigma*h/2) and ±(s/2, -3*sigma*h/2)         (16)
 *   (b) V(L_m) = {|t| <= h} cap cap_i {|b_i| + h|t| <= 1/2 + u/2}
 *         cap cap_s {|b.s + sigma(s) h t| <= 3/4 + u/4}
 *         cap cap_s {|b.s - 3 sigma(s) h t| <= 3/4 + 9u/4}.
 *   (c) V has exactly 120 vertices, in five t-slices (24 each):
 *         t = 0    : b = perm(±(1+u)/2, ±(1-u)/4, 0)              (all 4 sign combos)
 *         t = ±h/2 : b = perm(±1/2, ±(1+u)/4, ±u/2) with sign product = -chi*sgn(t)
 *         t = ±h   : b = perm(±(1-u)/2, ±(1-u)/4, 0)              (all 4 sign combos)
 *   (d) every vertex is an iso-vertex: |x|^2 = (5m^4+6m^2+5)/(16m^4)
 *         => rho^2(L_m) = (5m^4+6m^2+5)/(16m^4).
 *   (e) each vertex has exactly 4 active relevant vectors (rank 4; simple polytope):
 *         t=0: {E_i(+h), E_i(-h), S1(s), S1(s')}; |t|=h/2: {E, S1(s), S2(s'), S1(s')};
 *         |t|=h: {T, E, S2(s), S2(s')}.
 *   (f) f-vector [120, 240, 150, 30], Euler 0; on-set of each vertex = {0} u active
 *       (5 lattice points, all at distance^2 rho^2); dual Delaunay cell = 4-simplex
 *       (affinely independent on-set) => census cell_types {"5,10,10,5": 120}.
 *
 * SYMBOLIC LAYER (chi = +1 and chi = -1, universally over h in (0, 1/3], i.e.
 * all odd m >= 3, by exact Sturm-sequence sign analysis over Q[h]):
 *   (S1) each of the 30 closed-form rel vectors is relevant: r/2 in V_30 (all 30
 *        constraints at r/2 hold as polynomial inequalities on (0,1/3]).
 *   (S2) each of the 120 predicted vertices: exactly 4 of the 30 constraints are
 *        tight (polynomial identity), the 4x4 active determinant has no root in
 *        (0,1/3] (rank 4), all remaining 26 constraints hold on (0,1/3], and
 *        |x|^2 - rho^2 = 0 identically.  Hence: if rel(L_m) equals the 30
 *        closed-form vectors, then all 120 predicted points are iso-vertices of
 *        V(L_m) -- for every odd m >= 3.
 *
 * Census pins from K2405 lat4-diag-allm-1658z (published): rel (ambient 1/m
 * units), rho2, f-vector, onset_hist {facet:2, face2:3, edge:4, vertex:5},
 * cell_types {"5,10,10,5": 120}.
 *
 * Epistemic status: per-m checks are exact finite verification (rational
 * arithmetic; vertex enumeration by integer Cramer over all 4-subsets of rel).
 * The symbolic layer is an exact universal proof over the polynomial family.
 * The universal converse (no further relevant vectors / vertices for m > 17)
 * is NOT machine-checked here; the per-m window brute force covers m <= 17.
 *
 * Determinism: pure exact arithmetic, fixed iteration order, no time/random.
 */
const MS = [3, 5, 7, 9, 11, 13, 15, 17];

/* ---------- exact rationals ---------- */
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d) {
  if (d < 0n) { n = -n; d = -d; }
  const g = bgcd(n, d); if (g > 1n) { n /= g; d /= g; }
  return { n, d };
}
const Z = (x) => fr(BigInt(x), 1n);
const F0 = Z(0), F1 = Z(1);
const add = (a, b) => fr(a.n * b.d + b.n * a.d, a.d * b.d);
const sub = (a, b) => fr(a.n * b.d - b.n * a.d, a.d * b.d);
const mul = (a, b) => fr(a.n * b.n, a.d * b.d);
const divf = (a, b) => fr(a.n * b.d, a.d * b.n);
const neg = (a) => fr(-a.n, a.d);
const cmpf = (a, b) => { const l = a.n * b.d, r = b.n * a.d; return l < r ? -1 : (l > r ? 1 : 0); };
const eqf = (a, b) => a.n === b.n && a.d === b.d;
const isInt = (a) => a.d === 1n;
const fstr = (a) => a.d === 1n ? a.n.toString() : a.n.toString() + '/' + a.d.toString();
const half = fr(1n, 2n);

/* ---------- polynomials over Q[h], coeff array of fractions, idx = power ---------- */
function ptrim(p) { let k = p.length; while (k > 0 && p[k - 1].n === 0n) k--; return p.slice(0, k); }
const pzero = [];
function pconst(c) { return c.n === 0n ? pzero : [c]; }
function padd(a, b) {
  const n = Math.max(a.length, b.length); const out = [];
  for (let i = 0; i < n; i++) out.push(add(a[i] || F0, b[i] || F0));
  return ptrim(out);
}
function psub(a, b) {
  const n = Math.max(a.length, b.length); const out = [];
  for (let i = 0; i < n; i++) out.push(sub(a[i] || F0, b[i] || F0));
  return ptrim(out);
}
function pmul(a, b) {
  if (!a.length || !b.length) return pzero;
  const out = new Array(a.length + b.length - 1).fill(F0);
  for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++)
    out[i + j] = add(out[i + j], mul(a[i], b[j]));
  return ptrim(out);
}
function pscale(a, c) { return ptrim(a.map((x) => mul(x, c))); }
function pderiv(a) { const out = []; for (let i = 1; i < a.length; i++) out.push(mul(a[i], Z(i))); return ptrim(out); }
function peval(a, x) { let s = F0; for (let i = a.length - 1; i >= 0; i--) s = add(mul(s, x), a[i]); return s; }
function pdivmod(a, b) { // exact over Q
  a = a.slice(); let q = new Array(Math.max(0, a.length - b.length + 1)).fill(F0);
  for (let i = a.length - b.length; i >= 0; i--) {
    const c = divf(a[i + b.length - 1] || F0, b[b.length - 1]);
    if (c.n === 0n) continue;
    q[i] = c;
    for (let j = 0; j < b.length; j++) a[i + j] = sub(a[i + j] || F0, mul(c, b[j]));
  }
  return [ptrim(q), ptrim(a)];
}
function piseq0(a) { return ptrim(a).length === 0; }
function pgcd(a, b) { a = ptrim(a); b = ptrim(b); while (b.length) { const r = pdivmod(a, b)[1]; a = b; b = r; } return a; }
function sturmChain(p) {
  p = ptrim(p);
  if (!p.length) return [];
  let sq = pgcd(p, pderiv(p));
  if (sq.length > 1 || (sq.length === 1 && !eqf(sq[0], F0))) p = pdivmod(p, sq)[0];
  // normalize sign of leading coeff positive
  const lead = p[p.length - 1];
  if (lead.n < 0n) p = pscale(p, neg(F1));
  const chain = [p];
  let a = p, b = pderiv(p);
  if (b.length) {
    if (b[b.length - 1].n < 0n) b = pscale(b, neg(F1));
    chain.push(b);
    while (b.length > 1 || (b.length === 1 && true)) {
      const r = pdivmod(a, b)[1];
      if (!r.length) break;
      let rn = pscale(r, neg(F1));
      if (rn[rn.length - 1].n < 0n) rn = pscale(rn, neg(F1));
      chain.push(rn);
      a = b; b = rn;
    }
  }
  return chain;
}
function variations(chain, x) {
  let vals = chain.map((p) => peval(p, x));
  vals = vals.filter((v) => v.n !== 0n);
  let v = 0;
  for (let i = 1; i < vals.length; i++) if (vals[i - 1].n * vals[i].n < 0n) v++;
  return v;
}
// roots of p in the half-open interval (lo, hi], lo/hi rational, p(0-root factored out by caller if needed
function isolateRoots(p, lo, hi) {
  p = ptrim(p);
  if (!p.length) return [];
  const chain = sturmChain(p);
  const cnt = (a, b) => variations(chain, a) - variations(chain, b);
  // exclude roots at lo (we want strictly > lo)
  const roots = [];
  const stack = [[lo, hi]];
  while (stack.length) {
    const [a, b] = stack.pop();
    if (cnt(a, b) === 0) continue;
    // check root at b
    if (eqf(peval(p, b), F0) && cnt(a, b) === 1) { roots.push(b); continue; }
    if (cnt(a, b) === 1) {
      // isolate: bisect until width tiny enough for bookkeeping; store interval
      let aa = a, bb = b;
      for (let it = 0; it < 60; it++) {
        const mid = divf(add(aa, bb), Z(2));
        if (eqf(peval(p, mid), F0)) { roots.push(mid); aa = null; break; }
        if (cnt(aa, mid) >= 1) bb = mid; else aa = mid;
      }
      if (aa) roots.push([aa, bb]); // interval form; exact root unknown
      continue;
    }
    const mid = divf(add(a, b), Z(2));
    stack.push([a, mid], [mid, b]);
  }
  return roots;
}
// exact check: p <= 0 for all h in (0, 1/3]. Returns true/false.
function polyNonposOn01_3(p) {
  p = ptrim(p);
  if (!p.length) return true; // identically 0
  // factor out h^k (root at 0 irrelevant)
  let k = 0; while (k < p.length && p[k].n === 0n) k++;
  if (k > 0) p = p.slice(k);
  if (!p.length) return true;
  const HI = fr(1n, 3n);
  if (cmpf(peval(p, HI), F0) > 0) return false; // endpoint must satisfy
  const roots = isolateRoots(p, F0, HI);
  if (roots.length === 0) return cmpf(peval(p, fr(1n, 6n)), F0) <= 0;
  // build rational test points in each gap between consecutive roots
  const pts = [];
  let prev = F0; // left end (open)
  for (const r of roots) {
    const rPt = Array.isArray(r) ? r[1] : r; // right end of isolating interval = rational > root (or exact)
    const leftPt = Array.isArray(r) ? r[0] : r; // rational < root (or exact)
    pts.push(divf(add(prev, leftPt), Z(2))); // gap (prev, root)
    prev = rPt;
  }
  pts.push(divf(add(prev, HI), Z(2))); // gap (last root, HI]
  for (const q of pts) if (cmpf(peval(p, q), F0) > 0) return false;
  return true;
}

// det (poly in h) evaluated at h = 1/m: R(y) = y^deg * det(1/y) (poly in y = m).
// det(1/m) != 0 for all odd m >= 3  <=>  R has no root at odd integers >= 3.
// Integer roots of the integer-coefficient normalization divide its constant term.
function detNonzeroAtAllOddM(p) {
  p = ptrim(p);
  if (!p.length) return false; // identically zero
  const deg = p.length - 1;
  // R(y) = sum_j p[j] * y^(deg - j)
  const R = new Array(deg + 1).fill(F0);
  for (let j = 0; j <= deg; j++) R[deg - j] = p[j];
  // clear denominators: multiply by lcm of all denominators
  let L = 1n;
  for (const c of R) L = L * c.d / bgcd(L, c.d);
  const Ri = R.map((c) => c.n * (L / c.d));
  const c0 = Ri[0];
  if (c0 === 0n) return false; // root at 0? irrelevant (m>=3) but R(0)=0 means y=0 root only
  const a0 = c0 < 0n ? -c0 : c0;
  // enumerate odd divisors d >= 3 of a0
  let ok = true;
  const testD = (d) => { if (d < 3n) return; if (d % 2n === 0n) return; let s = 0n; for (let i = deg; i >= 0; i--) s = s * d + Ri[i]; if (s === 0n) ok = false; };
  // divisors of a0 up to sqrt via trial division (a0 is small: entries are halves/quarters)
  const lim = BigInt(Math.floor(Math.sqrt(Number(a0)))) + 1n;
  for (let d = 1n; d <= lim && d <= a0; d++) {
    if (a0 % d === 0n) { testD(d); testD(a0 / d); }
    if (!ok) break;
  }
  return ok;
}

// exact check: p has no root in (0, 1/3]
function polyNoRootOn01_3(p) {
  p = ptrim(p);
  if (!p.length) return false; // identically zero -> "everywhere zero", not nonzero
  let k = 0; while (k < p.length && p[k].n === 0n) k++;
  if (k > 0) p = p.slice(k);
  if (!p.length) return false;
  return isolateRoots(p, F0, fr(1n, 3n)).length === 0;
}

/* ---------- lattice machinery (b,t) coords ---------- */
const BMAT = [
  [half, half, fr(-1n, 2n), fr(-1n, 2n)],
  [half, fr(-1n, 2n), half, fr(-1n, 2n)],
  [half, fr(-1n, 2n), fr(-1n, 2n), half],
];
const UVEC = [half, half, half, half];
function ambient(v) {
  const out = [F0, F0, F0, F0];
  for (let j = 0; j < 3; j++) for (let i = 0; i < 4; i++) out[i] = add(out[i], mul(v[j], BMAT[j][i]));
  for (let i = 0; i < 4; i++) out[i] = add(out[i], mul(v[3], UVEC[i]));
  return out;
}
function inL(v, m) {
  const M = BigInt(m);
  const x = ambient(v).map((c) => fr(c.n * M, c.d));
  for (const c of x) if (!isInt(c)) return false;
  const r0 = ((x[0].n % M) + M) % M;
  for (let i = 1; i < 4; i++) if (((x[i].n % M) + M) % M !== r0) return false;
  return true;
}
function norm2(u) { let s = F0; for (let i = 0; i < 4; i++) s = add(s, mul(u[i], u[i])); return s; }
function dot4(u, v) { let s = F0; for (let i = 0; i < 4; i++) s = add(s, mul(u[i], v[i])); return s; }
const vsub = (a, b) => [sub(a[0], b[0]), sub(a[1], b[1]), sub(a[2], b[2]), sub(a[3], b[3])];
const vneg = (a) => [neg(a[0]), neg(a[1]), neg(a[2]), neg(a[3])];
const vkey = (v) => v.map(fstr).join(',');
function rankFrac(rows) {
  const m = rows.map((r) => r.slice());
  let rk = 0;
  for (let c = 0; c < 4 && rk < m.length; c++) {
    let p = -1;
    for (let i = rk; i < m.length; i++) if (!eqf(m[i][c], F0)) { p = i; break; }
    if (p < 0) continue;
    const t = m[rk]; m[rk] = m[p]; m[p] = t;
    for (let i = rk + 1; i < m.length; i++) {
      if (eqf(m[i][c], F0)) continue;
      const f = divf(m[i][c], m[rk][c]);
      for (let j = c; j < 4; j++) m[i][j] = sub(m[i][j], mul(f, m[rk][j]));
    }
    rk++;
  }
  return rk;
}

/* ---------- window: all lattice v with 0 < |v|^2 <= 2 ----------
 * completeness for on-set scan: any lattice p with |p - x|^2 = rho^2 for x in V
 * has |p| <= 2 rho <= 2*sqrt(464/1296) < 2.4, and (2rho)^2 = 4*rho^2 <= 4*(464/1296)
 * = 29/18 < 2 for u <= 1/9.  So WMAX = 2 contains all such p. */
const WMAX = Z(2);
function windowList(m) {
  const M = BigInt(m);
  const hstep = fr(1n, 2n * M);
  const betas = [];
  for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) for (let k = -2; k <= 2; k++) {
    const b = [fr(BigInt(i), 2n), fr(BigInt(j), 2n), fr(BigInt(k), 2n)];
    if (cmpf(norm2([b[0], b[1], b[2], F0]), WMAX) <= 0) betas.push(b);
  }
  const J = Math.ceil(2 * m * Math.sqrt(2)) + 2;
  const taus = [];
  for (let j = -J; j <= J; j++) {
    const t = mul(Z(j), hstep);
    if (cmpf(mul(t, t), WMAX) <= 0) taus.push(t);
  }
  const W = [];
  const seen = new Set();
  for (const b of betas) for (const t of taus) {
    const v = [b[0], b[1], b[2], t];
    if (!inL(v, m)) continue;
    const n2 = norm2(v);
    if (cmpf(n2, F0) > 0 && cmpf(n2, WMAX) <= 0) {
      const k2 = vkey(v);
      if (!seen.has(k2)) { seen.add(k2); W.push({ v, n2 }); }
    }
  }
  return W;
}
function cosetKey(v, m) {
  const M = BigInt(m);
  const x = ambient(v).map((c) => fr(c.n * M, c.d));
  const k = x.map((c) => { if (!isInt(c)) throw new Error('noninteger m*ambient'); return Number(((c.n % 2n) + 2n) % 2n); });
  return k.join(',');
}
function relSet(m, W) {
  const buckets = new Map();
  for (const w of W) {
    const k = cosetKey(w.v, m);
    if (!buckets.has(k)) buckets.set(k, []);
    buckets.get(k).push(w);
  }
  const cands = [];
  for (const arr of buckets.values()) {
    if (cosetKey(arr[0].v, m) === '0,0,0,0') continue;
    let mn = arr[0].n2;
    for (const w of arr) if (cmpf(w.n2, mn) < 0) mn = w.n2;
    const mins = arr.filter((w) => eqf(w.n2, mn));
    const keys = new Set(mins.map((w) => vkey(w.v)));
    if (keys.size !== 2) continue;
    const v0 = mins[0].v, v1 = mins[1].v;
    const okNeg = eqf(add(v0[0], v1[0]), F0) && eqf(add(v0[1], v1[1]), F0) &&
      eqf(add(v0[2], v1[2]), F0) && eqf(add(v0[3], v1[3]), F0);
    if (!okNeg) continue;
    cands.push({ vec: v0, n2: mn });
  }
  const rel = [];
  for (const c of cands) {
    for (const v of [c.vec, vneg(c.vec)]) {
      const halfV = v.map((x) => mul(x, half));
      if (inL(halfV, m)) continue;
      const vk = vkey(v);
      let strict = true;
      for (const w of W) {
        if (vkey(w.v) === vk) continue;
        const s = add(w.n2, norm2(vsub(v, w.v)));
        if (cmpf(s, c.n2) <= 0) { strict = false; break; }
      }
      if (strict) rel.push(v);
    }
  }
  return { rel, nBuckets: buckets.size };
}

/* ---------- closed forms ---------- */
function chiOf(m) { return (m % 4 === 1) ? 1 : -1; }
function predictedRel(m) {
  const h = fr(1n, BigInt(m));
  const chi = chiOf(m);
  const P = [];
  { const v = [F0, F0, F0, mul(Z(2), h)]; P.push(v); P.push(vneg(v)); }
  for (const s of [[1,1,1],[1,1,-1],[1,-1,1],[1,-1,-1],[-1,1,1],[-1,1,-1],[-1,-1,1],[-1,-1,-1]]) {
    const sg = chi * (s[0] * s[1] * s[2]);
    const b = [fr(BigInt(s[0]), 2n), fr(BigInt(s[1]), 2n), fr(BigInt(s[2]), 2n)];
    P.push([b[0], b[1], b[2], mul(Z(sg), divf(h, Z(2)))]);
    P.push([b[0], b[1], b[2], mul(Z(-sg * 3), divf(h, Z(2)))]);
  }
  for (let i = 0; i < 3; i++) for (const th of [h, neg(h)]) {
    const v = [F0, F0, F0, F0]; v[i] = F1; v[3] = th;
    P.push(v); P.push(vneg(v));
  }
  return P;
}
const PERMS = [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function predictedVertices(m) {
  const M = BigInt(m), h = fr(1n, M), u = mul(h, h);
  const chi = chiOf(m);
  const A0 = add(half, divf(u, Z(2)));
  const B0 = sub(fr(1n, 4n), divf(u, Z(4)));
  const A2 = sub(half, divf(u, Z(2)));
  const C1 = add(fr(1n, 4n), divf(u, Z(4)));
  const U2 = divf(u, Z(2));
  const V = [];
  // t = 0
  for (const p of PERMS) for (const e1 of [1, -1]) for (const e2 of [1, -1]) {
    const b = [F0, F0, F0];
    b[p[0]] = mul(Z(e1), A0); b[p[1]] = mul(Z(e2), B0);
    V.push([b[0], b[1], b[2], F0]);
  }
  // t = ±h/2
  for (const ts of [1, -1]) {
    const t = mul(Z(ts), divf(h, Z(2)));
    const need = -chi * ts;
    for (const p of PERMS) for (const e1 of [1, -1]) for (const e2 of [1, -1]) {
      const e3 = need / (e1 * e2);
      const b = [F0, F0, F0];
      b[p[0]] = mul(Z(e1), half); b[p[1]] = mul(Z(e2), C1); b[p[2]] = mul(Z(e3), U2);
      V.push([b[0], b[1], b[2], t]);
    }
  }
  // t = ±h
  for (const ts of [1, -1]) {
    const t = mul(Z(ts), h);
    for (const p of PERMS) for (const e1 of [1, -1]) for (const e2 of [1, -1]) {
      const b = [F0, F0, F0];
      b[p[0]] = mul(Z(e1), A2); b[p[1]] = mul(Z(e2), B0);
      V.push([b[0], b[1], b[2], t]);
    }
  }
  return V;
}

/* ---------- census pins (K2405 lat4-diag-allm-1658z) ---------- */
const CENSUS = {
  3: { rho2: '29/81' }, 5: { rho2: '41/125' }, 7: { rho2: '769/2401' },
  9: { rho2: '2081/6561' }, 11: { rho2: '4621/14641' }, 13: { rho2: '8989/28561' },
  15: { rho2: '3181/10125' }, 17: { rho2: '26209/83521' },
};

/* ---------- integer Cramer vertex enumeration ---------- */
function det3i(a) {
  return a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
    - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
    + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]);
}
function det4i(a) {
  let s = 0n;
  const sg = [1n, -1n, 1n, -1n];
  for (let j = 0; j < 4; j++) {
    if (a[0][j] === 0n) continue;
    const min = [];
    for (let r = 1; r < 4; r++) { const row = []; for (let c = 0; c < 4; c++) { if (c === j) continue; row.push(a[r][c]); } min.push(row); }
    s += sg[j] * a[0][j] * det3i(min);
  }
  return s;
}
function enumerateVertices(m, R) {
  const M = BigInt(m);
  const n = R.length;
  const rowsI = R.map((v) => {
    const y = v.map((c) => mul(c, Z(2 * m)));
    return y.map((c) => { if (!isInt(c)) throw new Error('noninteger'); return c.n; });
  });
  const rhsI = R.map((v) => {
    const r = mul(norm2(v), fr(4n * M * M, 1n));
    if (!isInt(r)) throw new Error('noninteger rhs');
    return r.n;
  });
  const verts = []; const seen = new Set();
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) for (let c = b + 1; c < n; c++) for (let d = c + 1; d < n; d++) {
    const quad = [a, b, c, d];
    const Mt = quad.map((i) => rowsI[i]);
    const D = det4i(Mt);
    if (D === 0n) continue;
    const Dsg = D > 0n ? 1n : -1n;
    const Da = D < 0n ? -D : D;
    const Ny = [];
    let ok = true;
    for (let j = 0; j < 4; j++) {
      const Mj = Mt.map((row, i) => row.map((cc, c2) => (c2 === j ? rhsI[quad[i]] : cc)));
      Ny.push(det4i(Mj));
    }
    for (let i = 0; i < n && ok; i++) {
      let s = 0n;
      for (let j = 0; j < 4; j++) s += Ny[j] * rowsI[i][j];
      if (Dsg > 0n) { if (s > Da * rhsI[i]) { ok = false; break; } }
      else { if (-s > Da * rhsI[i]) { ok = false; break; } }
    }
    if (!ok) continue;
    const x = Ny.map((ny) => fr(ny, 4n * M * D));
    const k2 = vkey(x);
    if (!seen.has(k2)) { seen.add(k2); verts.push(x); }
  }
  return verts;
}

/* ---------- per-m verification ---------- */
const LOG = [];
function logln(s) { LOG.push(s); console.log(s); }
let CHECKS = 0, FAILURES = 0;
function check(name, ok) { CHECKS++; if (!ok) FAILURES++; logln(`  [${ok ? 'OK' : 'FAIL'}] ${name}`); return ok; }

function relType(r, m) {
  const h = fr(1n, BigInt(m));
  const bz = eqf(r[0], F0) && eqf(r[1], F0) && eqf(r[2], F0);
  if (bz) return 'T';
  const isE = (eqf(r[0], F1) || eqf(r[0], neg(F1))) + (eqf(r[1], F1) || eqf(r[1], neg(F1))) + (eqf(r[2], F1) || eqf(r[2], neg(F1)));
  if (isE === 1) return 'E';
  const at = r[3];
  if (eqf(at, divf(h, Z(2))) || eqf(at, neg(divf(h, Z(2))))) return 'S1';
  if (eqf(at, mul(Z(3), divf(h, Z(2)))) || eqf(at, neg(mul(Z(3), divf(h, Z(2)))))) return 'S2';
  return '?';
}

function verifyM(m) {
  const M = BigInt(m);
  const h = fr(1n, M); const u = mul(h, h);
  logln(`m=${m}:`);
  const W = windowList(m);
  const { rel, nBuckets } = relSet(m, W);
  check(`rel count = 30 (got ${rel.length})`, rel.length === 30);
  check(`window buckets = 16 (got ${nBuckets})`, nBuckets === 16);
  // (S3b) cross-check the (S3) L-membership formula against direct inL on the
  // full grid beta in {-2..2}^3, j in {-4..4}:  v in L_m iff all beta_i same
  // parity and m*P + j === 0 (mod 4), P = beta1+beta2+beta3.
  {
    let mism = 0, nIn = 0;
    for (let b1 = -2; b1 <= 2; b1++) for (let b2 = -2; b2 <= 2; b2++) for (let b3 = -2; b3 <= 2; b3++) {
      const samePar = (((b1 % 2)+2)%2) === (((b2 % 2)+2)%2) && (((b2 % 2)+2)%2) === (((b3 % 2)+2)%2);
      const Psum = b1 + b2 + b3;
      for (let j = -4; j <= 4; j++) {
        const v = [fr(BigInt(b1),2n), fr(BigInt(b2),2n), fr(BigInt(b3),2n), mul(Z(j), fr(1n, 2n*M))];
        const direct = inL(v, m);
        const formula = samePar && (((m * Psum + j) % 4) + 4) % 4 === 0;
        if (direct !== formula) mism++;
        if (direct) nIn++;
      }
    }
    check(`(S3b) grid L-membership formula matches direct inL (in=${nIn}, mismatches=${mism})`, mism === 0);
  }
  const P = predictedRel(m);
  const relKeys = new Set(rel.map(vkey));
  const pKeys = new Set(P.map(vkey));
  check(`rel closed form set-equality`, relKeys.size === pKeys.size && [...pKeys].every((k) => relKeys.has(k)));
  // census rel pin (ambient 1/m units) - reuse K2405 ambient list via m*ambient of closed form
  const ambSet = new Set();
  for (const v of rel) {
    const x = ambient(v).map((c) => mul(c, Z(m)));
    ambSet.add(x.map((c) => c.n.toString()).join(','));
  }
  check(`rel ambient set size 30`, ambSet.size === 30);

  const verts = enumerateVertices(m, rel);
  check(`vertex count = 120 (got ${verts.length})`, verts.length === 120);
  const PV = predictedVertices(m);
  const vKeys = new Set(verts.map(vkey));
  const pvKeys = new Set(PV.map(vkey));
  check(`predicted vertices subset of enumerated`, [...pvKeys].every((k) => vKeys.has(k)));
  check(`enumerated vertices subset of predicted`, [...vKeys].every((k) => pvKeys.has(k)));
  check(`predicted vertex count = 120 (got ${PV.length})`, PV.length === 120);

  // iso-vertex + rho2
  const rho2 = fr(5n * M ** 4n + 6n * M * M + 5n, 16n * M ** 4n);
  const norms = new Set(verts.map((v) => fstr(norm2(v))));
  check(`all vertices iso with rho^2 = ${fstr(rho2)}`, norms.size === 1 && [...norms][0] === fstr(rho2));
  check(`rho^2 matches census pin ${CENSUS[m].rho2}`, fstr(rho2) === CENSUS[m].rho2);

  // active sets
  const n = rel.length;
  const actSets = verts.map((x) => {
    const act = [];
    for (let i = 0; i < n; i++) if (eqf(mul(dot4(x, rel[i]), Z(2)), norm2(rel[i]))) act.push(i);
    return act;
  });
  check(`all active ranks == 4`, actSets.every((a) => rankFrac(a.map((i) => rel[i])) === 4));
  check(`all active set sizes == 4 (simple)`, actSets.every((a) => a.length === 4));
  // structural active patterns
  let patOk = true;
  for (let vi = 0; vi < verts.length; vi++) {
    const t = verts[vi][3];
    const types = actSets[vi].map((i) => relType(rel[i], m)).sort();
    const tk = fstr(t);
    let want;
    if (eqf(t, F0)) want = ['E', 'E', 'S1', 'S1'];
    else if (eqf(absf(t), divf(h, Z(2)))) want = ['E', 'S1', 'S1', 'S2'];
    else want = ['E', 'S1', 'S2', 'T'];
    if (types.join(',') !== want.join(',')) { patOk = false; break; }
  }
  check(`active type patterns per slice {E,E,S1,S1}/{E,S1,S1,S2}/{E,S1,S2,T}`, patOk);
  // t-slice histogram
  const tCount = new Map();
  for (const v of verts) { const k = fstr(v[3]); tCount.set(k, (tCount.get(k) || 0) + 1); }
  const expT = { [fstr(F0)]: 24, [fstr(divf(h, Z(2)))]: 24, [fstr(neg(divf(h, Z(2))))]: 24, [fstr(h)]: 24, [fstr(neg(h))]: 24 };
  check(`t-slice histogram 5 x 24 (${[...tCount.entries()].map(([k, c]) => k + 'x' + c).join(' ')})`,
    tCount.size === 5 && [...tCount.entries()].every(([k, c]) => expT[k] === c));

  // on-set = {0} u active, all at rho^2; window scan finds no others
  let onsetOk = true, onsetSizes = new Map();
  for (let vi = 0; vi < verts.length; vi++) {
    const x = verts[vi];
    const pts = [F0v(), ...actSets[vi].map((i) => rel[i])];
    for (const p of pts) if (!eqf(norm2(vsub(x, p)), rho2)) { onsetOk = false; }
    // window scan
    let cnt = 0;
    for (const w of W) if (eqf(norm2(vsub(x, w.v)), rho2)) cnt++;
    // active rel are in W; count must be exactly |active ∩ W| = 4 (all active rel in W)
    let actInW = 0;
    for (const i of actSets[vi]) { if (W.some((w) => vkey(w.v) === vkey(rel[i]))) actInW++; }
    if (cnt !== actInW) onsetOk = false;
    onsetSizes.set(pts.length, (onsetSizes.get(pts.length) || 0) + 1);
  }
  check(`on-set = {0} u active (size 5), all at rho^2, no other window point at rho^2`, onsetOk);
  check(`on-set size histogram = {5:120} (census onset vertex:5)`, onsetSizes.size === 1 && onsetSizes.get(5) === 120);
  // Delaunay dual = 4-simplex: on-set affinely independent
  let delOk = true;
  for (let vi = 0; vi < verts.length; vi++) {
    const pts = [F0v(), ...actSets[vi].map((i) => rel[i])];
    const diffs = pts.slice(1).map((p) => vsub(p, pts[0]));
    if (rankFrac(diffs) !== 4) { delOk = false; break; }
  }
  check(`dual Delaunay cells are 4-simplices (census cell_types 5,10,10,5)`, delOk);

  // f-vector
  const f3 = new Set(actSets.flat()).size;
  check(`f3 = 30 (each rel supports a facet) (got ${f3})`, f3 === 30);
  // facet vertex counts uniform 16
  const facetCnt = new Map();
  for (const a of actSets) for (const i of a) facetCnt.set(i, (facetCnt.get(i) || 0) + 1);
  // facet vertex counts by rel type: T:24, S1:24, S2:12, E:12 (total 2*24+8*24+8*12+12*12 = 480)
  let facetHistOk = facetCnt.size === 30;
  const wantF = { T: 24, S1: 24, S2: 12, E: 12 };
  for (const [i, c] of facetCnt) if (wantF[relType(rel[i], m)] !== c) facetHistOk = false;
  const fhist = new Map();
  for (const [i, c] of facetCnt) { const ty = relType(rel[i], m); fhist.set(ty, (fhist.get(ty) || 0) + c); }
  check(`facet vertex counts by type T:24 S1:24 S2:12 E:12 (got ${JSON.stringify([...fhist.entries()])})`, facetHistOk);
  // f2 via rel pairs
  let f2 = 0;
  const seenFaces = new Set();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const vs = [];
    for (let vi = 0; vi < verts.length; vi++) if (actSets[vi].includes(i) && actSets[vi].includes(j)) vs.push(verts[vi]);
    if (vs.length < 3) continue;
    if (rankFrac(vs.slice(1).map((q) => vsub(q, vs[0]))) !== 2) continue;
    const fk = vs.map(vkey).sort().join('|');
    if (seenFaces.has(fk)) continue;
    seenFaces.add(fk);
    f2++;
  }
  check(`f2 = 150 (got ${f2})`, f2 === 150);
  // f1 via vertex pairs (midpoint feasibility + active rank 3)
  let f1 = 0;
  for (let a = 0; a < verts.length; a++) for (let b = a + 1; b < verts.length; b++) {
    const mid = verts[a].map((c, i) => mul(add(c, verts[b][i]), half));
    let feas = true;
    for (const r of rel) if (cmpf(mul(dot4(mid, r), Z(2)), norm2(r)) > 0) { feas = false; break; }
    if (!feas) continue;
    const act = [];
    for (let i = 0; i < n; i++) if (eqf(mul(dot4(mid, rel[i]), Z(2)), norm2(rel[i]))) act.push(i);
    if (rankFrac(act.map((i) => rel[i])) === 3) f1++;
  }
  check(`f1 = 240 (got ${f1})`, f1 === 240);
  check(`f-vector = [120,240,150,30] (census) and Euler = 0`,
    verts.length === 120 && f1 === 240 && f2 === 150 && f3 === 30 && (verts.length - f1 + f2 - f3) === 0);

  return {
    m, rel: rel.length, verts: verts.length, f: [verts.length, f1, f2, f3], rho2: fstr(rho2),
    rel_bt: rel.map(vkey).sort(),
    vertices_bt: verts.map(vkey).sort(),
  };
}
function F0v() { return [F0, F0, F0, F0]; }
function absf(a) { return a.n < 0n ? neg(a) : a; }

/* ---------- symbolic layer (universal, per chi class) ---------- */
// rel as polys in h: entry j -> poly. vertex as polys in h.
// (helper constructors below)
function cvec(c1, c2, c3, tp) {
  // entries as polys: constants c_i (fractions), t-part poly tp
  return [pconst(c1), pconst(c2), pconst(c3), tp];
}
function relPolys(chi) {
  const H = [F0, F1];
  const out = [];
  out.push(cvec(F0, F0, F0, pscale(H, Z(2))));
  out.push(cvec(F0, F0, F0, pscale(H, Z(-2))));
  for (const s of [[1,1,1],[1,1,-1],[1,-1,1],[1,-1,-1],[-1,1,1],[-1,1,-1],[-1,-1,1],[-1,-1,-1]]) {
    const sg = chi * (s[0] * s[1] * s[2]);
    out.push(cvec(fr(BigInt(s[0]), 2n), fr(BigInt(s[1]), 2n), fr(BigInt(s[2]), 2n), pscale(H, fr(BigInt(sg), 2n))));
    out.push(cvec(fr(BigInt(s[0]), 2n), fr(BigInt(s[1]), 2n), fr(BigInt(s[2]), 2n), pscale(H, fr(BigInt(-sg * 3), 2n))));
  }
  for (let i = 0; i < 3; i++) for (const eb of [1, -1]) for (const et of [1, -1]) {
    const v = [pzero, pzero, pzero, pzero];
    v[i] = pconst(Z(eb));
    v[3] = pscale(H, Z(et));
    out.push(v);
  }
  return out; // 2 + 16 + 12 = 30
}
// NOTE: t=±h/2 vertices depend on chi through the sign-product; generate per chi.
function vertexPolysChi(chi) {
  const U = [F0, F0, F1];
  const H = [F0, F1];
  const A0 = padd(pconst(half), pscale(U, fr(1n, 2n)));
  const B0 = psub(pconst(fr(1n, 4n)), pscale(U, fr(1n, 4n)));
  const A2 = psub(pconst(half), pscale(U, fr(1n, 2n)));
  const C1 = padd(pconst(fr(1n, 4n)), pscale(U, fr(1n, 4n)));
  const U2 = pscale(U, fr(1n, 2n));
  const V = [];
  for (const p of PERMS) for (const e1 of [1, -1]) for (const e2 of [1, -1]) {
    const b = [pzero, pzero, pzero];
    b[p[0]] = pscale(A0, Z(e1)); b[p[1]] = pscale(B0, Z(e2));
    V.push([b[0], b[1], b[2], pzero]);
  }
  for (const ts of [1, -1]) {
    const t = pscale(H, fr(BigInt(ts), 2n));
    const need = -chi * ts;
    for (const p of PERMS) for (const e1 of [1, -1]) for (const e2 of [1, -1]) {
      const e3 = need / (e1 * e2);
      const b = [pzero, pzero, pzero];
      b[p[0]] = pconst(mul(Z(e1), half)); b[p[1]] = pscale(C1, Z(e2)); b[p[2]] = pscale(U2, Z(e3));
      V.push([b[0], b[1], b[2], t]);
    }
  }
  for (const ts of [1, -1]) {
    const t = pscale(H, Z(ts));
    for (const p of PERMS) for (const e1 of [1, -1]) for (const e2 of [1, -1]) {
      const b = [pzero, pzero, pzero];
      b[p[0]] = pscale(A2, Z(e1)); b[p[1]] = pscale(B0, Z(e2));
      V.push([b[0], b[1], b[2], t]);
    }
  }
  return V;
}
function pdot4(a, b) { // vector of polys dot
  let s = pzero;
  for (let i = 0; i < 4; i++) s = padd(s, pmul(a[i], b[i]));
  return s;
}
function pnorm2(a) { let s = pzero; for (let i = 0; i < 4; i++) s = padd(s, pmul(a[i], a[i])); return s; }
function det4p(a) { // 4x4 determinant of polys: brute-force permutation expansion (24 terms)
  const P = [[0,1,2,3],[0,1,3,2],[0,2,1,3],[0,2,3,1],[0,3,1,2],[0,3,2,1],
             [1,0,2,3],[1,0,3,2],[1,2,0,3],[1,2,3,0],[1,3,0,2],[1,3,2,0],
             [2,0,1,3],[2,0,3,1],[2,1,0,3],[2,1,3,0],[2,3,0,1],[2,3,1,0],
             [3,0,1,2],[3,0,2,1],[3,1,0,2],[3,1,2,0],[3,2,0,1],[3,2,1,0]];
  const sgn = (p) => { let s = 1; for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) if (p[i] > p[j]) s = -s; return s; };
  let s = pzero;
  for (const p of P) {
    let t = pconst(Z(sgn(p)));
    for (let r = 0; r < 4; r++) t = pmul(t, a[r][p[r]]);
    s = padd(s, t);
  }
  return s;
}
function symbolicLayer(chi) {
  logln(`symbolic chi=${chi > 0 ? '+1 (m≡1 mod 4)' : '-1 (m≡3 mod 4)'}:`);
  const R = relPolys(chi);
  check(`symbolic rel count = 30 (got ${R.length})`, R.length === 30);
  // (S1) relevance: r/2 in V_30 for each rel r
  let relOK = 0;
  for (const r of R) {
    const rh = r.map((p) => pscale(p, half));
    let ok = true;
    for (const r2 of R) {
      const P = psub(pscale(pdot4(rh, r2), Z(2)), pnorm2(r2)); // 2 x.r - |r|^2 <= 0
      if (!polyNonposOn01_3(P)) { ok = false; break; }
    }
    if (ok) relOK++;
  }
  check(`(S1) all 30 rel relevant (r/2 in V_30) on h in (0,1/3] (got ${relOK}/30)`, relOK === 30);
  // (S2) predicted vertices
  const V = vertexPolysChi(chi);
  check(`symbolic vertex count = 120 (got ${V.length})`, V.length === 120);
  let tightOk = 0, rankOk = 0, feasOk = 0, isoOk = 0;
  const rho2Poly = () => {
    // rho^2 = (5 + 6u + 5u^2)/16 with u = h^2 -> (5 + 6h^2 + 5h^4)/16
    const p = [fr(5n, 16n), F0, fr(6n, 16n), F0, fr(5n, 16n)];
    return p;
  };
  const RHO = rho2Poly();
  for (const x of V) {
    // tightness: count constraints with 2x.r - |r|^2 == 0 identically
    const tightIdx = [];
    let feas = true;
    for (let i = 0; i < R.length; i++) {
      const P = psub(pscale(pdot4(x, R[i]), Z(2)), pnorm2(R[i]));
      if (piseq0(P)) tightIdx.push(i);
      else if (!polyNonposOn01_3(P)) { feas = false; }
    }
    if (tightIdx.length === 4) tightOk++;
    if (tightIdx.length === 4) {
      const D = det4p(tightIdx.map((i) => R[i]));
      if (detNonzeroAtAllOddM(D)) rankOk++;
    }
    if (feas) feasOk++;
    if (piseq0(psub(pnorm2(x), RHO))) isoOk++;
  }
  check(`(S2a) exactly 4 tight constraints per vertex (got ${tightOk}/120)`, tightOk === 120);
  check(`(S2b) active determinant nonzero at h=1/m for all odd m>=3 (got ${rankOk}/120)`, rankOk === 120);
  check(`(S2c) all 30 constraints hold at each vertex on (0,1/3] (got ${feasOk}/120)`, feasOk === 120);
  check(`(S2d) |x|^2 = rho^2 identically (iso) (got ${isoOk}/120)`, isoOk === 120);
  return { chi, rel_relevant: relOK, tight4: tightOk, rank4: rankOk, feasible: feasOk, iso: isoOk };
}


/* ---------- Sturm self-test (runs every execution; deterministic) ---------- */
function selfTest() {
  logln('sturm self-test:');
  let pass = 0, total = 0;
  const np = (name, p, want) => { total++; const got = polyNonposOn01_3(p); if (got === want) pass++; else logln('  selftest FAIL: ' + name); };
  const dn = (name, p, want) => { total++; const got = detNonzeroAtAllOddM(p); if (got === want) pass++; else logln('  selftest FAIL: ' + name); };
  np('h - 1/5', [fr(-1n, 5n), F1], false);
  np('1/5 - h', [fr(1n, 5n), Z(-1)], false);
  np('-(h-1/5)^2', [fr(-1n, 25n), fr(2n, 5n), Z(-1)], true);
  np('(h-1/5)(h-1/4)', [fr(1n, 20n), fr(-9n, 20n), F1], false);
  np('-h', [F0, Z(-1)], true);
  np('h^2 - 1', [Z(-1), F0, F1], true);
  np('h^2 - 1/16', [fr(-1n, 16n), F0, F1], false);
  np('-(h^2 - 1/16)', [fr(1n, 16n), F0, Z(-1)], false);
  np('h - 1/3 (root at endpoint)', [fr(-1n, 3n), F1], true);
  dn('h', [F0, F1], true);
  dn('2h^2 - 1 (irrational roots)', [Z(-1), F0, Z(2)], true);
  dn('1/m - 1/5 (root m=5)', [fr(-1n, 5n), F1], false);
  dn('1/m - 1/4 (root m=4 even)', [fr(-1n, 4n), F1], true);
  dn('1/m^2 - 1/9 (root m=3)', [fr(-1n, 9n), F0, F1], false);
  check(`sturm self-test ${pass}/${total}`, pass === total);
}


/* (S3) universal rel converse (per chi class).
 * Every relevant v satisfies v in L_m and v/2 in V_30 (since rel_true >= rel_30
 * by (S1), V_true subset V_30).  Grid completeness: v/2 in V_30 implies
 * |v_t| <= 2h and |v_{b,i}| <= 1+u <= 10/9; lattice (b,t)-coords have
 * b in (1/2)Z^3 (b = BMAT^T z, delta contributes b = 0) and t in (h/2)Z
 * (t-coords of Z^4 are in (1/2)Z = (m/2)(h/2), and (2j/m) = 4j(h/2); gcd(m,4)=1).
 * So candidates: beta in {-2..2}^3, j in {-4..4}.  L-membership for odd m is
 * m-independent: v in L_m iff beta1+beta2+beta3 === j (mod 2) (parity of the
 * four ambient sign-pattern sums is common; integrality needs m*sum+j even,
 * congruence mod m is automatic).  For each non-closed-form candidate with
 * correct parity, v/2 in V_30 must have NO solution u in (0, 1/9]:
 * each constraint is P(u) = v.r - |r|^2 = A + B*u (LINEAR in u = h^2), so the
 * feasible u-set is an intersection of half-lines, computed exactly. */
function relConverseSymbolic(chi) {
  const SPATS = [[1,1,1],[1,1,-1],[1,-1,1],[1,-1,-1],[-1,1,1],[-1,1,-1],[-1,-1,1],[-1,-1,-1]];
  // closed-form 30 as (beta, j) patterns
  const cf = new Set();
  const bk = (b, j) => b.join(',') + ';' + j;
  cf.add(bk([0,0,0], 4)); cf.add(bk([0,0,0], -4));
  for (let i = 0; i < 3; i++) for (const eb of [2,-2]) for (const jj of [2,-2]) {
    const b = [0,0,0]; b[i] = eb; cf.add(bk(b, jj));
  }
  for (const s of SPATS) {
    const sg = chi * (s[0]*s[1]*s[2]);
    cf.add(bk(s, sg)); cf.add(bk(s, -3*sg));
  }
  if (cf.size !== 30) throw new Error('closed-form pattern count ' + cf.size);
  // rel list as (r_b [3 fractions], c) with t-part = c*h
  const REL = [];
  REL.push([ [F0,F0,F0], Z(2) ]); REL.push([ [F0,F0,F0], Z(-2) ]);
  for (const s of SPATS) {
    const sg = chi * (s[0]*s[1]*s[2]);
    REL.push([ [fr(BigInt(s[0]),2n), fr(BigInt(s[1]),2n), fr(BigInt(s[2]),2n)], fr(BigInt(sg), 2n) ]);
    REL.push([ [fr(BigInt(s[0]),2n), fr(BigInt(s[1]),2n), fr(BigInt(s[2]),2n)], fr(BigInt(-3*sg), 2n) ]);
  }
  for (let i = 0; i < 3; i++) for (const eb of [1,-1]) for (const et of [1,-1]) {
    const rb = [F0,F0,F0]; rb[i] = Z(eb);
    REL.push([ rb, Z(et) ]);
  }
  if (REL.length !== 30) throw new Error('rel count');
  // feasible u-set for candidate (beta, j): intersection of A + B u <= 0 over rel, u in (0, 1/9]
  const UMAX = fr(1n, 9n);
  let feasLo = null, feasHi = null;
  function feasible(beta, j) {
    feasLo = null; feasHi = null;
    let lo = null, hi = UMAX; // lo = max lower bounds (or null = -inf), hi = min(upper bounds, 1/9)
    for (const [rb, c] of REL) {
      // A = (beta.rb)/2 - |rb|^2 ; B = j*c/2 - c^2
      let br = F0; for (let k = 0; k < 3; k++) br = add(br, mul(Z(beta[k]), rb[k]));
      const A = sub(mul(br, half), norm2([rb[0], rb[1], rb[2], F0]));
      const B = sub(mul(mul(Z(j), c), half), mul(c, c));
      if (isInt(B) ? B.n === 0n : B.n === 0n) { if (cmpf(A, F0) > 0) return false; continue; }
      const x = divf(neg(A), B); // A + B u <= 0 <=> u <= x (B>0) or u >= x (B<0)
      if (cmpf(B, F0) > 0) { if (cmpf(hi, x) > 0) hi = x; }
      else { if (lo === null || cmpf(lo, x) < 0) lo = x; }
    }
    const loEff = lo === null ? F0 : (cmpf(lo, F0) > 0 ? lo : F0);
    // nonempty (0,1/9] cap [loEff, hi]: need hi > 0 and loEff <= hi and loEff < ... u in (0,1/9]
    if (cmpf(hi, F0) <= 0) return false;
    if (cmpf(loEff, hi) > 0) return false;
    if (cmpf(loEff, UMAX) > 0) return false;
    // interval [loEff, min(hi,1/9)] intersect (0,1/9]: nonempty iff min(hi,UMAX) > 0 and loEff <= min(hi,UMAX)
    const hEff = cmpf(hi, UMAX) > 0 ? UMAX : hi;
    if (cmpf(hEff, F0) <= 0) return false;
    if (cmpf(loEff, hEff) > 0) return false;
    feasLo = loEff; feasHi = hEff;
    return true;
  }
  let scanned = 0, parityOk = 0, excluded = 0, cfFeasible = 0, badCf = 0, badOther = 0;
  const offenders = [];
  for (let b1 = -2; b1 <= 2; b1++) for (let b2 = -2; b2 <= 2; b2++) for (let b3 = -2; b3 <= 2; b3++) {
    const beta = [b1, b2, b3];
    // L-membership (odd m, chi class): all beta_i same parity, and m*P + j === 0 (mod 4),
    // i.e. j === -chi*P (mod 4)  (m = 1 mod 4 -> mP = P;  m = 3 mod 4 -> mP = 3P = -P)
    const samePar = (((b1 % 2)+2)%2) === (((b2 % 2)+2)%2) && (((b2 % 2)+2)%2) === (((b3 % 2)+2)%2);
    if (!samePar) continue; // congruence mod m fails for every odd m
    const P = b1 + b2 + b3;
    for (let j = -4; j <= 4; j++) {
      scanned++;
      if (b1 === 0 && b2 === 0 && b3 === 0 && j === 0) continue; // v = 0 is never relevant
      const jm = ((j % 4) + 4) % 4, pm = ((-chi * P) % 4 + 4) % 4;
      if (jm !== pm) continue; // not in L_m for any m in this chi class
      parityOk++;
      const isCf = cf.has(bk(beta, j));
      const feas = feasible(beta, j);
      if (isCf) { if (feas) cfFeasible++; else { badCf++; offenders.push('CF-INFEASIBLE ' + beta + ';' + j); } }
      else { if (feas) { badOther++; offenders.push('NONCF-FEASIBLE beta=' + beta + ' j=' + j + ' lo=' + (feasLo===null?'-inf':feasLo) + ' hi=' + feasHi); } else excluded++; }
    }
  }
  check(`(S3) rel converse chi=${chi}: grid ${scanned} cand, ${parityOk} in L(parity), non-closed-form all infeasible (excluded ${excluded}, offenders ${badOther + badCf})`, badOther === 0 && badCf === 0 && cfFeasible === 30);
  return { chi, scanned, parity_ok: parityOk, excluded, cf_feasible: cfFeasible, offenders: offenders.length };
}


/* (S4) universal upper bound |x|^2 <= rho^2 on V_30: machine check of the
 * hand-proof polynomial identities.  WLOG B = |b| >= 0, T = |t| = h*x,
 * x in [0,1]; sign cases reduce to kappa = +1 with chi in {+-1} (kappa = -1
 * is chi -> -chi).  d = 1/4 - u/4, a(T) = 1/2 + u/2 - hT.
 * chi=+1:  max_B sum B_i^2 = a^2 + d^2 (attained at perms of (a, d, 0);
 *   one-minus bounds get C_- >= C_+ = a + d and are satisfied).
 *   f(T) - rho^2 = u(1+u) x (x - 1)                     <= 0 on [0,1].
 * chi=-1 regime I  (x in [0,1/2], g = 2hT):
 *   max = a^2 + (d+hT)^2 + (hT)^2  (vertex (a, d+g/2, g/2) dominates);
 *   f(T) - rho^2 = u(1+3u) x (x - 1/2)                  <= 0 on [0,1/2].
 * chi=-1 regime II (x in [1/2,1], g = 2(u-hT)):
 *   max = a^2 + (d+u-hT)^2 + (u-hT)^2;
 *   f(T) - rho^2 = u(1+3u) (x - 1/2)(x - 1)             <= 0 on [1/2,1].
 * Each identity is verified as an exact polynomial identity in (u, x). */
function upperBoundSymbolic() {
  // polynomials in (u, x) with exact rational coefficients (kit fraction type)
  const P0 = () => new Map();
  const mono = (ci, cj, c) => { const p = P0(); if (!eqf(c, F0)) p.set(ci + ',' + cj, c); return p; };
  const padd = (p, q) => { const r = new Map(p); for (const [k, v] of q) { const w = r.get(k); r.set(k, w === undefined ? v : add(w, v)); } return r; };
  const psub = (p, q) => { const r = new Map(p); for (const [k, v] of q) { const w = r.get(k); r.set(k, w === undefined ? neg(v) : sub(w, v)); } return r; };
  const pmul = (p, q) => { const r = P0(); for (const [ka, va] of p) for (const [kb, vb] of q) { const [i1, j1] = ka.split(',').map(Number); const [i2, j2] = kb.split(',').map(Number); const k = (i1 + i2) + ',' + (j1 + j2); const w = r.get(k); r.set(k, w === undefined ? mul(va, vb) : add(w, mul(va, vb))); } return r; };
  const pzero = (p) => { for (const v of p.values()) if (!eqf(v, F0)) return false; return true; };
  const C = (n, d) => fr(BigInt(n), BigInt(d));
  const rho2 = padd(padd(mono(0,0, C(5,16)), mono(1,0, C(3,8))), mono(2,0, C(5,16))); // 5/16 + 3u/8 + 5u^2/16
  const u = mono(1,0, Z(1)), x = mono(0,1, Z(1)), one = mono(0,0, Z(1));
  // a = 1/2 + u/2 - u*x ; d = 1/4 - u/4
  const a = psub(padd(mono(0,0, half), mono(1,0, half)), pmul(u, x));
  const dd = psub(mono(0,0, C(1,4)), mono(1,0, C(1,4)));
  const a2 = pmul(a, a), d2 = pmul(dd, dd);
  const T2 = pmul(u, pmul(x, x)); // T^2 = u x^2
  // (S4a) chi=+1: f - rho^2 - u(1+u)x(x-1) == 0
  const fA = padd(padd(a2, d2), T2);
  const idA = psub(psub(fA, rho2), pmul(pmul(u, padd(one, u)), pmul(x, psub(x, one))));
  check('(S4a) chi=+1 identity f-rho^2 = u(1+u)x(x-1)', pzero(idA));
  // (S4b) chi=-1 regime I: max = a^2 + (d+hT)^2 + (hT)^2, hT = u*x
  const hT = pmul(u, x);
  const fI = padd(padd(a2, pmul(padd(dd, hT), padd(dd, hT))), padd(pmul(hT, hT), T2));
  const idI = psub(psub(fI, rho2), pmul(pmul(u, padd(padd(one, u), padd(u, u))), pmul(x, psub(x, mono(0,0, half)))));
  check('(S4b) chi=-1 regime I identity f-rho^2 = u(1+3u)x(x-1/2)', pzero(idI));
  // (S4c) chi=-1 regime II: max = a^2 + (d+u-hT)^2 + (u-hT)^2
  const e2 = psub(padd(dd, u), hT); // d + u - hT
  const e3 = psub(u, hT);          // u - hT
  const fII = padd(padd(a2, pmul(e2, e2)), padd(pmul(e3, e3), T2));
  const idII = psub(psub(fII, rho2), pmul(pmul(u, padd(padd(one, u), padd(u, u))), pmul(psub(x, mono(0,0, half)), psub(x, one))));
  check('(S4c) chi=-1 regime II identity f-rho^2 = u(1+3u)(x-1/2)(x-1)', pzero(idII));
  // sign facts: u in (0,1/9] => u(1+u)x(x-1) <= 0 on [0,1] etc. are manifest
  // from the factorizations (u > 0, 1+u > 0, 1+3u > 0, x in [0,1]).
  return { s4a: pzero(idA), s4b: pzero(idI), s4c: pzero(idII) };
}


/* ---------- main ---------- */
function main() {
  const results = { kit: 'diag-vertex-odd', per_m: [], symbolic: [] };
  selfTest();
  for (const m of MS) results.per_m.push(verifyM(m));
  results.symbolic.push(symbolicLayer(1));
  results.symbolic.push(symbolicLayer(-1));
  results.symbolic.push(relConverseSymbolic(1));
  results.symbolic.push(relConverseSymbolic(-1));
  results.symbolic.push(upperBoundSymbolic());
  logln(`CHECKS=${CHECKS} FAILURES=${FAILURES}`);
  results.checks = CHECKS; results.failures = FAILURES;
  if (process.argv.includes('--json')) {
    console.log('@@JSON@@');
    console.log(JSON.stringify(results, null, 1));
  }
}
main();
