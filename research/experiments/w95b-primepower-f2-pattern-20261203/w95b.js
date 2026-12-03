#!/usr/bin/env node
// w95b.js — f=2 (q = p^2) pattern theory for PGL(2,q)/PSL(2,q) k-subset orbit counts.
//
// Extends the prime (f=1) pattern theory of K1567 to prime squares q = p^2 (p > k).
// Modes:
//   node w95b.js anchors   — engine vs published orbit-count anchors (k=5,7 at many q)
//   node w95b.js census    — independent brute-force orbit counting at q=9,25,49
//   node w95b.js census1 <p> <c> <k>  — single census case (for incremental runs)
//   node w95b.js patterns  — f=2 pattern tables k=4..28 (collapse, minimal period, live coords)
//   node w95b.js fit       — per-pattern rational-polynomial fit + full prime verification k=4..28
//   node w95b.js symbolic  — independent symbolic derivation of per-pattern closed forms k=4..9
//
// All arithmetic is exact (BigInt / BigInt fractions). No floating point anywhere.
'use strict';

// ---------------- rational numbers (BigInt fractions) ----------------
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
class Fr {
  constructor(n, d = 1n) {
    if (d === 0n) throw new Error('Fr: zero denominator');
    if (d < 0n) { n = -n; d = -d; }
    const g = bgcd(n, d) || 1n;
    this.n = n / g; this.d = d / g;
  }
  add(o) { return new Fr(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Fr(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return o instanceof Fr ? new Fr(this.n * o.n, this.d * o.d) : new Fr(this.n * BigInt(o), this.d * BigInt(o)); }
  div(o) { return o instanceof Fr ? new Fr(this.n * o.d, this.d * o.n) : new Fr(this.n, this.d * BigInt(o)); }
  neg() { return new Fr(-this.n, this.d); }
  isZero() { return this.n === 0n; }
  eq(o) { return this.n === o.n && this.d === o.d; }
  str() { return this.d === 1n ? this.n.toString() : this.n.toString() + '/' + this.d.toString(); }
}
const FR0 = new Fr(0n), FR1 = new Fr(1n);

// ---------------- polynomials over Q (arrays of Fr, index = degree) ----------------
function ptrim(p) { while (p.length && p[p.length - 1].isZero()) p.pop(); return p; }
function padd(a, b) { const r = []; for (let i = 0; i < Math.max(a.length, b.length); i++) r.push((a[i] || FR0).add(b[i] || FR0)); return ptrim(r); }
function psmul(a, s) { return ptrim(a.map(c => c.mul(s))); }
function pmul(a, b) { if (!a.length || !b.length) return []; const r = new Array(a.length + b.length - 1).fill(FR0); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] = r[i + j].add(a[i].mul(b[j])); return ptrim(r); }
function pevalFrInt(p, x) { // evaluate Fr poly at BigInt x; returns Fr
  let s = FR0;
  for (let i = p.length - 1; i >= 0; i--) { s = s.mul(new Fr(x)); s = s.add(p[i]); }
  return s;
}
function pdiv(a, b) { // exact division in Q[q]; throws if remainder nonzero
  const r = a.map(c => c); const degB = b.length - 1; const lead = b[degB];
  const q = new Array(Math.max(a.length - degB, 0)).fill(FR0);
  for (let i = a.length - 1; i >= degB; i--) {
    const c = r[i].div(lead); q[i - degB] = c;
    if (!c.isZero()) for (let j = 0; j <= degB; j++) r[i - degB + j] = r[i - degB + j].sub(c.mul(b[j]));
  }
  for (let i = 0; i < r.length; i++) if (r[i] && !r[i].isZero()) throw new Error('pdiv: nonzero remainder');
  return ptrim(q);
}
function pstr(p) { if (!p.length) return '0'; const t = []; for (let i = p.length - 1; i >= 0; i--) t.push(p[i].str() + (i ? '*q^' + i : '')); return t.join(' + '); }

// ---------------- number theory ----------------
function binom(n, k) { // BigInt binomial
  if (k < 0n || k > n) return 0n;
  let kk = k; if (kk > n - kk) kk = n - kk;
  let r = 1n;
  for (let i = 0n; i < kk; i++) r = r * (n - i) / (i + 1n);
  return r;
}
function binomPoly(lin, t) { // C(x, t) as poly in q, where x is affine in q: lin = [a, b] meaning x = a*q + b (Fr)
  let num = [FR1];
  for (let i = 0; i < t; i++) {
    const fac = [lin[1].sub(new Fr(BigInt(i))), lin[0]]; // poly array for x - i = a*q + (b - i)
    num = pmul(num, ptrim(fac));
  }
  return psmul(num, new Fr(1n, factBI(t)));
}
function factBI(t) { let r = 1n; for (let i = 2n; i <= BigInt(t); i++) r *= i; return r; }
function primeFactors(n) { const s = new Set(); let m = n; for (let i = 2n; i * i <= m; i++) { if (m % i === 0n) { s.add(i); while (m % i === 0n) m /= i; } } if (m > 1n) s.add(m); return [...s]; }
function phiBig(n) { let r = n; for (const p of primeFactors(n)) r = r / p * (p - 1n); return r; }
function divisorsSmall(n) { const r = []; for (let i = 1; i * i <= n; i++) if (n % i === 0) { r.push(i); if (i !== n / i) r.push(n / i); } return r.sort((a, b) => a - b); }
function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function sievePrimes(n) { const s = new Uint8Array(n + 1); const ps = []; for (let i = 2; i <= n; i++) { if (!s[i]) { ps.push(i); for (let j = i * i; j <= n; j += i) s[j] = 1; } } return ps; }

// ---------------- orbit-count engine (odd q, char p) ----------------
// Class data of PGL(2,q), q odd (K1558/K1560 class analysis, re-derived and anchor-verified here):
//   identity: 1 element, fixes C(q+1,k) k-subsets.
//   split semisimple of order d | q-1: d=2: one class of size q(q+1)/2; d>=3: phi(d)/2 classes of size q(q+1).
//   nonsplit semisimple of order d | q+1: d=2: one class of size q(q-1)/2; d>=3: phi(d)/2 classes of size q(q-1).
//   parabolic (nontrivial unipotent): q^2-1 elements total, each with fp=1 and q/p cycles of length p.
//   Fix_k of an element with fp fixed points and (q+1-fp)/d cycles of length d:
//     sum_t C(fp, k - t*d) * C((q+1-fp)/d, t).
//   Twisted (PSL membership) signs: eps_split(d) = +1 iff 2d | q-1; eps_ns(d) = +1 iff 2d | q+1;
//   eps_parabolic = eps_identity = +1.  G_split = (1/|PGL|) sum eps(g) Fix(g); N_PSL = N_PGL + G_split.
function fixS(k, d, Q) { // split semisimple order d: fp=2, cycles on q-1 points
  let s = 0n; const K = BigInt(k);
  for (let t = 0n; t * d <= K; t++) {
    const rem = K - t * d;
    if (rem <= 2n) s += binom(2n, rem) * binom((Q - 1n) / d, t);
  }
  return s;
}
function fixN(k, d, Q) { // nonsplit semisimple order d: fp=0, cycles on q+1 points
  const K = BigInt(k);
  return (K % d === 0n) ? binom((Q + 1n) / d, K / d) : 0n;
}
function fixPar(k, Q, P) { // nontrivial unipotent: fp=1, q/p cycles of length p
  const K = BigInt(k); const r = Number(K % P);
  if (r > 1) return 0n;
  const t = (K - BigInt(r)) / P;
  return binom(Q / P, t);
}
function engine(k, q, p) {
  const Q = BigInt(q), P = BigInt(p);
  let num = binom(Q + 1n, BigInt(k));
  let gnum = num;
  for (let d = 2; d <= k; d++) {
    const D = BigInt(d);
    if ((Q - 1n) % D === 0n) {
      const elems = d === 2 ? Q * (Q + 1n) / 2n : phiBig(D) / 2n * Q * (Q + 1n);
      const f = fixS(k, D, Q);
      num += elems * f;
      gnum += (((Q - 1n) % (2n * D) === 0n) ? 1n : -1n) * elems * f;
    }
    if ((Q + 1n) % D === 0n) {
      const elems = d === 2 ? Q * (Q - 1n) / 2n : phiBig(D) / 2n * Q * (Q - 1n);
      const f = fixN(k, D, Q);
      num += elems * f;
      gnum += (((Q + 1n) % (2n * D) === 0n) ? 1n : -1n) * elems * f;
    }
  }
  const fp = fixPar(k, Q, P);
  num += (Q * Q - 1n) * fp;
  gnum += (Q * Q - 1n) * fp;
  const den = Q * Q * Q - Q;
  if (num % den !== 0n) throw new Error('engine: N not integer (k=' + k + ', q=' + q + ')');
  if (gnum % den !== 0n) throw new Error('engine: G not integer (k=' + k + ', q=' + q + ')');
  const N = num / den, G = gnum / den;
  if (G < 0n || G > N) throw new Error('engine: G out of range (k=' + k + ', q=' + q + ')');
  return { N, G, NPSL: N + G };
}

// ---------------- published anchors (independent prior values) ----------------
// k=5 N_PGL -> N_PSL (w83/K1556 census-verified table):
const ANCHORS5 = [[9, 2n, 4n], [25, 8n, 16n], [29, 10n, 19n], [49, 25n, 50n], [121, 133n, 266n], [125, 141n, 281n], [127, 145n, 259n], [13, 3n, 5n], [37, 15n, 29n], [73, 51n, 102n], [625, 3308n, 6616n]];
// k=7 N_PGL -> N_PSL (w82/K1555 census/witness-verified table):
// NOTE: the w82 log lists q=127 as 46165->92327, but 46165 is internally inconsistent with the
// published NPSL=92327 via the K1555 trichotomy (q=3 mod 4: NPSL = N + N_T1 + N_C3, and
// N_T1 = N - sum of nontrivial-type counts = N - 651 here). Hand-recomputed Burnside sum gives
// 46479 (numerator 95,200,890,624 = 46479 * 2,048,256 exactly), and 46479 + 45828 + 20 = 92327.
// We therefore expect 46479 and flag the w82 log value as a transcription error.
const ANCHORS7 = [[9, 1n, 2n], [13, 5n, 10n], [19, 18n, 26n], [23, 36n, 57n], [27, 73n, 124n], [29, 97n, 194n], [31, 132n, 233n], [37, 276n, 552n], [41, 421n, 842n], [43, 519n, 974n], [47, 748n, 1419n], [49, 897n, 1794n], [121, 38112n, 76224n], [125, 43537n, 87074n], [127, 46479n, 92327n]];

function runAnchors() {
  const out = [];
  out.push('# w95b anchors: engine vs published independent values (odd q only)');
  out.push('# k=5 anchors from w83/K1556; k=7 anchors from w82/K1555.');
  out.push('# The k=7 q=127 anchor uses 46479 (hand-verified Burnside sum); the w82 log value 46165 is');
  out.push('# flagged as a transcription error: it is inconsistent with the published NPSL=92327 through');
  out.push('# the K1555 trichotomy NPSL = N + N_T1 + N_C3 (46165 + 45514 + 20 = 91699 != 92327).');
  let pass = 0, fail = 0;
  for (const [q, n, s] of ANCHORS5) {
    const p = charOf(q);
    const r = engine(5, q, p);
    const ok = r.N === n && r.NPSL === s;
    if (ok) pass++; else fail++;
    out.push('k=5 q=' + q + ' (char ' + p + '): engine N=' + r.N + ' NPSL=' + r.NPSL + '  published N=' + n + ' NPSL=' + s + '  ' + (ok ? 'OK' : 'FAIL'));
  }
  for (const [q, n, s] of ANCHORS7) {
    const p = charOf(q);
    const r = engine(7, q, p);
    const ok = r.N === n && r.NPSL === s;
    if (ok) pass++; else fail++;
    out.push('k=7 q=' + q + ' (char ' + p + '): engine N=' + r.N + ' NPSL=' + r.NPSL + '  published N=' + n + ' NPSL=' + s + '  ' + (ok ? 'OK' : 'FAIL'));
  }
  out.push('anchors: ' + pass + ' OK, ' + fail + ' FAIL');
  return out.join('\n') + '\n';
}
function charOf(q) { for (let i = 2; i * i <= q; i++) if (q % i === 0) return i; return q; }

// ---------------- brute-force census (GF(p^2)) ----------------
function makeGF(p, c) { // x^2 + c irreducible over F_p
  const negc = ((-c) % p + p) % p;
  const sq = new Set(); for (let i = 1; i < p; i++) sq.add((i * i) % p);
  if (sq.has(negc)) throw new Error('x^2+' + c + ' reducible mod ' + p);
  const N = p * p;
  const mul = (i, j) => { const a1 = i % p, b1 = (i / p) | 0, a2 = j % p, b2 = (j / p) | 0; return ((a1 * a2 - c * b1 * b2) % p + p) % p + p * (((a1 * b2 + a2 * b1) % p + p) % p); };
  const add = (i, j) => (i % p + j % p) % p + p * ((((i / p) | 0) + ((j / p) | 0)) % p);
  const neg = i => ((p - (i % p)) % p) + p * ((p - ((i / p) | 0)) % p);
  const inv = i => { const a = i % p, b = (i / p) | 0; const den = (a * a + c * b * b) % p; if (den === 0) throw new Error('inv0'); const di = modInv(den, p); return (a * di) % p + p * ((((-b * di) % p) + p) % p); };
  const div = (i, j) => mul(i, inv(j));
  const order = N - 1;
  const facs = primeFactors(BigInt(order)).map(Number);
  let g = null;
  for (let cand = 2; cand < N && !g; cand++) {
    let ok = true;
    for (const f of facs) {
      let acc = 1, r = cand, ex = order / f;
      while (ex) { if (ex & 1) acc = mul(acc, r); r = mul(r, r); ex >>= 1; }
      if (acc === 1) { ok = false; break; }
    }
    if (ok) g = cand;
  }
  if (g === null) throw new Error('no generator');
  let acc = 1, cnt = 0; do { acc = mul(acc, g); cnt++; } while (acc !== 1);
  if (cnt !== order) throw new Error('generator order wrong');
  return { p, c, N, inf: N, mul, add, neg, inv, div, g };
}
function modInv(a, m) { a = ((a % m) + m) % m; let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }
function tNorm(t, gf) {
  for (const v of t) if (v !== 0) { const iv = gf.inv(v); return t.map(x => gf.mul(x, iv)); }
  throw new Error('zero matrix');
}
function tCompose(a, b, gf) { // matrix product a*b
  const r = [
    gf.add(gf.mul(a[0], b[0]), gf.mul(a[1], b[2])),
    gf.add(gf.mul(a[0], b[1]), gf.mul(a[1], b[3])),
    gf.add(gf.mul(a[2], b[0]), gf.mul(a[3], b[2])),
    gf.add(gf.mul(a[2], b[1]), gf.mul(a[3], b[3])),
  ];
  return tNorm(r, gf);
}
function tApply(t, z, gf) {
  const [A, B, C, D] = t;
  if (z === gf.inf) return C === 0 ? gf.inf : gf.div(A, C);
  const den = gf.add(gf.mul(C, z), D);
  if (den === 0) return gf.inf;
  return gf.div(gf.add(gf.mul(A, z), B), den);
}
function groupOrder(gens, gf) {
  const id = [1, 0, 0, 1];
  const seen = new Set([id.join(',')]);
  const st = [id];
  while (st.length) {
    const t = st.pop();
    for (const g of gens) {
      const c = tCompose(g, t, gf);
      const k = c.join(',');
      if (!seen.has(k)) { seen.add(k); st.push(c); }
    }
  }
  return seen.size;
}
// precompute the full point-permutation of a generator; then orbit BFS is array lookups only
function permOf(t, npts, gf) {
  const perm = new Int32Array(npts);
  for (let z = 0; z < npts; z++) perm[z] = tApply(t, z, gf);
  return perm;
}
function* combos(n, k) {
  const idx = Array.from({ length: k }, (_, i) => i);
  while (true) {
    yield idx.slice();
    let i = k - 1;
    while (i >= 0 && idx[i] === n - k + i) i--;
    if (i < 0) return;
    idx[i]++;
    for (let j = i + 1; j < k; j++) idx[j] = idx[j - 1] + 1;
  }
}
function orbitCount(npts, k, perms, bits) {
  // pack a sorted k-tuple of point indices (< 2^bits each) into a JS number (k*bits <= 30)
  const visited = new Set();
  let orbits = 0;
  const keyOf = arr => { let k = 0; for (let i = 0; i < arr.length; i++) k = k * (1 << bits) + arr[i]; return k; };
  for (const sub of combos(npts, k)) {
    const key = keyOf(sub);
    if (visited.has(key)) continue;
    orbits++;
    visited.add(key);
    const st = [sub];
    while (st.length) {
      const s = st.pop();
      for (const perm of perms) {
        const img = s.map(z => perm[z]);
        img.sort((a, b) => a - b);
        const ik = keyOf(img);
        if (!visited.has(ik)) { visited.add(ik); st.push(img); }
      }
    }
  }
  return orbits;
}
function censusCase(p, c, ks) {
  const out = [];
  const gf = makeGF(p, c);
  const q = p * p;
  const g = gf.g, g2 = gf.mul(g, g);
  const pglGens = [[1, 1, 0, 1], [g, 0, 0, 1], [0, 1, 1, 0]].map(t => tNorm(t, gf));
  const pslGens = [[1, 1, 0, 1], [g2, 0, 0, 1], [0, gf.neg(1), 1, 0]].map(t => tNorm(t, gf));
  const ordPGL = groupOrder(pglGens, gf);
  const ordPSL = groupOrder(pslGens, gf);
  const expPGL = q * q * q - q, expPSL = q * (q * q - 1) / 2;
  out.push('q=' + q + ' (GF(' + p + '^2), x^2+' + c + '): |PGL| BFS=' + ordPGL + ' expected=' + expPGL + ' ' + (ordPGL === expPGL ? 'OK' : 'FAIL'));
  out.push('q=' + q + ': |PSL| BFS=' + ordPSL + ' expected=' + expPSL + ' ' + (ordPSL === expPSL ? 'OK' : 'FAIL'));
  if (ordPGL !== expPGL || ordPSL !== expPSL) { out.push('ABORT: generator sets wrong'); return out.join('\n') + '\n'; }
  const npts = q + 1;
  const bits = Math.ceil(Math.log2(npts));
  const pglPerms = pglGens.map(t => permOf(t, npts, gf));
  const pslPerms = pslGens.map(t => permOf(t, npts, gf));
  let pass = 0, fail = 0;
  for (const k of ks) {
    if (k * bits > 30) { out.push('q=' + q + ' k=' + k + ': SKIPPED (key width)'); continue; }
    const nPGL = orbitCount(npts, k, pglPerms, bits);
    const nPSL = orbitCount(npts, k, pslPerms, bits);
    const e = engine(k, q, p);
    const ok = e.N === BigInt(nPGL) && e.NPSL === BigInt(nPSL) && nPSL - nPGL === Number(e.G);
    if (ok) pass++; else fail++;
    out.push('q=' + q + ' k=' + k + ': census N_PGL=' + nPGL + ' N_PSL=' + nPSL + ' (G=' + (nPSL - nPGL) + ')  engine N=' + e.N + ' NPSL=' + e.NPSL + ' G=' + e.G + '  ' + (ok ? 'OK' : 'FAIL'));
  }
  out.push('census q=' + q + ': ' + pass + ' OK, ' + fail + ' FAIL');
  return out.join('\n') + '\n';
}
function runCensus() {
  const parts = [];
  parts.push('# w95b census: independent brute-force orbit counting vs engine (GF(p^2))');
  parts.push(censusCase(3, 1, [4, 5, 6]));
  parts.push(censusCase(5, 2, [4, 5, 6]));
  parts.push(censusCase(7, 1, [4]));
  return parts.join('');
}
function runCensus1(p, c, klist) {
  return censusCase(p, c, klist);
}

// ---------------- f=2 pattern machinery ----------------
function splitD(k) { const s = []; for (let d = 2; d <= k; d++) { for (let t = 1; t * d <= k; t++) { const rem = k - t * d; if (rem >= 0 && rem <= 2) { s.push(d); break; } } } return s; }
function nsDK(k) { const s = []; for (let d = 2; d <= k; d++) if (k % d === 0) s.push(d); return s; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }

// f=2 state of coordinate d at residue r (r coprime to L, stands for the prime p):
//   split coordinate: A_d(r) = [d | r^2 - 1]
//   ns coordinate:    B_d(r) = [d | r^2 + 1]
//   GSPLIT signs: eps_s(d) = [2d | r^2 - 1], eps_n(d) = [2d | r^2 + 1]
function f2PatternData(k) {
  const sD = splitD(k), nD = nsDK(k);
  const D = [...new Set([...sD, ...nD])];
  const L = lcmArr(D);
  const classes = []; // {r, npgl, gsplit}
  for (let r = 1; r <= L; r++) {
    if (gcdSmall(r, L) !== 1) continue;
    const np = [], gp = [];
    for (const d of sD) {
      if (d >= 3) np.push((r * r - 1) % d === 0 ? 1 : 0);
      gp.push((r * r - 1) % (2 * d) === 0 ? 1 : 0);
    }
    for (const d of nD) {
      if (d >= 3) np.push((r * r + 1) % d === 0 ? 2 : 0);
      gp.push((r * r + 1) % (2 * d) === 0 ? 1 : 0);
    }
    classes.push({ r, npgl: np.join(''), gsplit: gp.join('') });
  }
  return { sD, nD, D, L, classes };
}
function collapseAndPeriod(k) {
  const { sD, nD, D, L, classes } = f2PatternData(k);
  function analyze(key) {
    const pats = new Map();
    for (const c of classes) pats.set(c[key], (pats.get(c[key]) || 0) + 1);
    let T = L;
    for (const t of divisorsSmall(L)) {
      const rep = new Map();
      let ok = true;
      for (const c of classes) {
        const rr = c.r % t;
        if (rep.has(rr)) { if (rep.get(rr) !== c[key]) { ok = false; break; } }
        else rep.set(rr, c[key]);
      }
      if (ok) { T = t; break; }
    }
    return { collapse: pats.size, period: T, patterns: pats };
  }
  const npgl = analyze('npgl');
  const gsplit = analyze('gsplit');
  const live = [];
  for (const d of sD) {
    const vals = new Set(classes.map(c => ((c.r * c.r - 1) % d === 0) ? 1 : 0));
    if (vals.size > 1) live.push({ d, side: 'split', kind: liveKind(d, 'split') });
  }
  for (const d of nD) {
    const vals = new Set(classes.map(c => ((c.r * c.r + 1) % d === 0) ? 1 : 0));
    if (vals.size > 1) live.push({ d, side: 'ns', kind: liveKind(d, 'ns') });
  }
  // structural lemma checks over the enumeration:
  //   (i) split d with d | 24 is constant-A (24 | p^2-1 for every prime p >= 5)
  //   (ii) ns d = 2 is constant-B (2 | p^2+1 always); ns d with v2(d) >= 2 is constant-0
  //        (4 never divides p^2+1); ns d with a prime factor 3 mod 4 in odd(d) is constant-0
  //   (iii) the remaining ns coordinates (v2 <= 1, odd(d) > 1, all prime factors 1 mod 4) are live
  const structChecks = [];
  for (const d of sD) if (24 % d === 0) {
    const allA = classes.every(c => (c.r * c.r - 1) % d === 0);
    structChecks.push({ check: 'split d|24 constant-A', d, ok: allA });
  }
  for (const d of nD) {
    const oddPart = d === 2 ? 1 : (d % 2 === 1 ? d : d / 2);
    const has3mod4 = primeFactors(BigInt(oddPart)).some(pp => pp % 4n === 3n);
    const v2 = d % 2 === 0 ? (d % 4 === 0 ? (d % 8 === 0 ? (d % 16 === 0 ? 4 : 3) : 2) : 1) : 0;
    let expect;
    if (d === 2) expect = 'constB';
    else if (v2 >= 2 || has3mod4) expect = 'const0';
    else expect = 'live';
    const isConst0 = classes.every(c => (c.r * c.r + 1) % d !== 0);
    const isConstB = classes.every(c => (c.r * c.r + 1) % d === 0);
    let ok;
    if (expect === 'constB') ok = isConstB;
    else if (expect === 'const0') ok = isConst0;
    else ok = !isConst0 && !isConstB;
    structChecks.push({ check: 'ns d=' + d + ' expected ' + expect, d, ok });
  }
  return { k, sD, nD, D, L, npgl, gsplit, live, structChecks };
}
function liveKind(d, side) {
  if (side === 'split') {
    if (d % 2 === 1) return 'odd';
    if (d % 16 === 0) return '2-adic';
    return 'odd-part';
  }
  return d % 2 === 1 ? 'odd' : 'even';
}

// published f=1 values (K1567 machine-verified k=4..16; K1568 k=17..20; K1569 k=21..24)
const F1 = {
  4: [2, 3, 8, 24], 5: [8, 60, 12, 120], 6: [8, 60, 12, 120], 7: [8, 105, 16, 420],
  8: [16, 168, 24, 336], 9: [24, 504, 32, 1008], 10: [27, 360, 36, 720], 11: [12, 495, 24, 1980],
  12: [16, 660, 32, 1320], 13: [16, 1716, 24, 3432], 14: [24, 1092, 36, 2184], 15: [24, 1365, 48, 5460],
  16: [48, 1680, 64, 3360], 17: [32, 4080, 40, 8160], 18: [32, 2448, 40, 4896], 19: [12, 2907, 24, 11628],
  20: [36, 3420, 72, 6840], 21: [48, 7980, 72, 15960], 22: [48, 4620, 72, 9240], 23: [16, 5313, 32, 21252],
  24: [32, 6072, 48, 12144],
};
function runPatterns() {
  const out = [];
  out.push('# w95b patterns: f=2 (q=p^2) collapse counts and minimal periods, k=4..28');
  out.push('# NPGL pattern coordinates: split d>=3 state A=[d|r^2-1], ns d>=3 state B=[d|r^2+1] (d=2 constant).');
  out.push('# GSPLIT coordinates: eps_s(d)=[2d|r^2-1], eps_n(d)=[2d|r^2+1] for all d>=2.');
  out.push('# collapse = distinct patterns over coprime classes r mod L; period = minimal divisor T of L with fiber-constant pattern.');
  out.push('# f=1 columns are the published prime-case values (K1567/K1568/K1569).');
  out.push('');
  out.push('k | L(k) | live coords (f=2) | NPGL collapse f2/f1 | NPGL period f2/f1 | GSPLIT collapse f2/f1 | GSPLIT period f2/f1');
  for (let k = 4; k <= 28; k++) {
    const d = collapseAndPeriod(k);
    const f1 = F1[k] || [null, null, null, null];
    const live = d.live.map(x => (x.side === 'split' ? 's' : 'n') + x.d).join(',');
    out.push([k, d.L, live || '(none)',
      d.npgl.collapse + '/' + (f1[0] ?? '-'), d.npgl.period + '/' + (f1[1] ?? '-'),
      d.gsplit.collapse + '/' + (f1[2] ?? '-'), d.gsplit.period + '/' + (f1[3] ?? '-')].join(' | '));
  }
  out.push('');
  out.push('# structural lemma checks over full coprime-class enumeration:');
  let bad = 0, tot = 0;
  for (let k = 4; k <= 28; k++) {
    const d = collapseAndPeriod(k);
    for (const s of d.structChecks) { tot++; if (!s.ok) { bad++; out.push('k=' + k + ' ' + s.check + ' VIOLATED'); } }
  }
  out.push('# lemma checks: ' + (tot - bad) + '/' + tot + ' OK');
  out.push('');
  out.push('# per-k pattern enumeration detail (pattern -> #coprime classes), k=4..16:');
  for (let k = 4; k <= 16; k++) {
    const d = collapseAndPeriod(k);
    out.push('k=' + k + ' D=' + JSON.stringify(d.D) + ' L=' + d.L);
    out.push('  NPGL patterns (' + d.npgl.collapse + '): ' + [...d.npgl.patterns.entries()].map(([p, c]) => p + ':' + c).join(' '));
    out.push('  GSPLIT patterns (' + d.gsplit.collapse + '): ' + [...d.gsplit.patterns.entries()].map(([p, c]) => p + ':' + c).join(' '));
  }
  return out.join('\n') + '\n';
}

// ---------------- per-pattern polynomial fit + verification ----------------
function patternOf(k, L, sD, nD, r) {
  const np = [], gp = [];
  for (const d of sD) {
    if (d >= 3) np.push((r * r - 1) % d === 0 ? 1 : 0);
    gp.push((r * r - 1) % (2 * d) === 0 ? 1 : 0);
  }
  for (const d of nD) {
    if (d >= 3) np.push((r * r + 1) % d === 0 ? 2 : 0);
    gp.push((r * r + 1) % (2 * d) === 0 ? 1 : 0);
  }
  return { npgl: np.join(''), gsplit: gp.join('') };
}
function lagrangeFit(xs, ys, deg) {
  const n = xs.length;
  if (n !== deg + 1) throw new Error('fit: need deg+1 points');
  let P = [];
  for (let i = 0; i < n; i++) {
    let num = [FR1], den = FR1;
    for (let j = 0; j < n; j++) if (j !== i) {
      num = pmul(num, [new Fr(-xs[j]), FR1]);
      den = den.mul(new Fr(xs[i] - xs[j]));
    }
    P = padd(P, psmul(num, ys[i].div(den)));
  }
  if (P.length > deg + 1) throw new Error('fit: degree too high');
  return ptrim(P);
}
function runFit(kmin = 4, kmax = 28) {
  const out = [];
  out.push('# w95b fit: per-pattern rational polynomials in q = p^2, fit + full verification (k=' + kmin + '..' + kmax + ')');
  out.push('# For each k and each f=2 pattern: fit degree-(k-3) rational polynomial from the first k-2 primes');
  out.push('# of that pattern, then verify EXACTLY on every other prime p (k < p < PMAX2) with that pattern.');
  out.push('# Injectivity: distinct patterns must give distinct polynomials (machine check of the collapse count).');
  const PMAX = 400000, PMAX2 = 500000;
  const primes = sievePrimes(PMAX2);
  const primesFit = primes.filter(p => p <= PMAX);
  let totEval = 0, totFail = 0, totPat = 0;
  for (let k = kmin; k <= kmax; k++) {
    const pd = f2PatternData(k);
    const { sD, nD, L } = pd;
    const cd = collapseAndPeriod(k);
    const groupsN = new Map(), groupsG = new Map();
    for (const p of primesFit) {
      if (p <= k) continue;
      const pat = patternOf(k, L, sD, nD, p % L);
      if (!groupsN.has(pat.npgl)) groupsN.set(pat.npgl, []);
      groupsN.get(pat.npgl).push(p);
      if (!groupsG.has(pat.gsplit)) groupsG.set(pat.gsplit, []);
      groupsG.get(pat.gsplit).push(p);
    }
    if (groupsN.size !== cd.npgl.collapse) throw new Error('k=' + k + ': prime pattern count mismatch NPGL ' + groupsN.size + ' vs ' + cd.npgl.collapse);
    if (groupsG.size !== cd.gsplit.collapse) throw new Error('k=' + k + ': prime pattern count mismatch GSPLIT ' + groupsG.size + ' vs ' + cd.gsplit.collapse);
    totPat += groupsN.size + groupsG.size;
    const fitsN = new Map(), fitsG = new Map();
    for (const [pat, ps] of groupsN) {
      const need = k - 2;
      if (ps.length < need + 1) throw new Error('k=' + k + ' pattern ' + pat + ': not enough primes (' + ps.length + ')');
      const xs = ps.slice(0, need).map(p => BigInt(p) * BigInt(p));
      const ys = ps.slice(0, need).map(p => new Fr(engine(k, p * p, p).N));
      fitsN.set(pat, lagrangeFit(xs, ys, k - 3));
    }
    for (const [pat, ps] of groupsG) {
      const need = k - 2;
      const xs = ps.slice(0, need).map(p => BigInt(p) * BigInt(p));
      const ys = ps.slice(0, need).map(p => new Fr(engine(k, p * p, p).G));
      fitsG.set(pat, lagrangeFit(xs, ys, k - 3));
    }
    let ev = 0, fa = 0;
    for (const p of primes) {
      if (p <= k) continue;
      const e = engine(k, p * p, p);
      const pat = patternOf(k, L, sD, nD, p % L);
      const pn = fitsN.get(pat.npgl), pg = fitsG.get(pat.gsplit);
      if (!pn || !pg) throw new Error('k=' + k + ': unseen pattern at p=' + p);
      const vn = pevalFrInt(pn, BigInt(p) * BigInt(p));
      const vg = pevalFrInt(pg, BigInt(p) * BigInt(p));
      ev += 2;
      if (!vn.eq(new Fr(e.N)) || !vg.eq(new Fr(e.G))) {
        fa++;
        out.push('FAIL k=' + k + ' p=' + p + ' pat=' + pat.npgl + '/' + pat.gsplit);
      }
    }
    totEval += ev; totFail += fa;
    // Expected merges (Merge Lemma): the split-d=k and ns-d=k per-term quotients both equal
    // phi(k)/(2k) (proved: Fix^s_k(k) = (q-1)/k, E^s_k = phi(k)/2*q(q+1); Fix^n_k(k) = (q+1)/k,
    // E^n_k = phi(k)/2*q(q-1); both quotients = phi(k)/(2k)).
    //  NPGL side: patterns related by flipping the (A_k, B_k) coordinates (1,0) <-> (0,2)
    //   give numerators differing by T_s - T_n = 0, hence the SAME polynomial.
    //  GSPLIT side: patterns related by flipping the (eps^s_k, eps^n_k) bits (1,0) <-> (0,1)
    //   give numerators differing by 2(T_s - T_n) = 0, hence the SAME polynomial (k odd only:
    //   for even k, eps^n_k = -1 always since v2(p^2+1) = 1 < v2(2k), so no flip pair exists).
    // Any other equality between distinct patterns would be a genuine injectivity failure.
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    const posA = sD3.indexOf(k);
    const posB = sD3.length + nD3.indexOf(k);
    const posAg = sD.indexOf(k);
    const posBg = sD.length + nD.indexOf(k);
    const flipN = (pat) => {
      const arr = pat.split('').map(Number);
      if (posA >= 0 && posB >= sD3.length) {
        if (arr[posA] === 1 && arr[posB] === 0) { arr[posA] = 0; arr[posB] = 2; return arr.join(''); }
        if (arr[posA] === 0 && arr[posB] === 2) { arr[posA] = 1; arr[posB] = 0; return arr.join(''); }
      }
      return null;
    };
    const flipG = (pat) => {
      const arr = pat.split('').map(Number);
      if (arr[posAg] === 1 && arr[posBg] === 0) { arr[posAg] = 0; arr[posBg] = 1; return arr.join(''); }
      if (arr[posAg] === 0 && arr[posBg] === 1) { arr[posAg] = 1; arr[posBg] = 0; return arr.join(''); }
      return null;
    };
    function analyzeSide(fits, label, flipFn) {
      const keys = [...fits.keys()];
      // union-find over expected merge pairs
      const parent = new Map(keys.map(x => [x, x]));
      const find = x => { while (parent.get(x) !== x) { parent.set(x, parent.get(parent.get(x))); x = parent.get(x); } return x; };
      let mergePairs = 0;
      for (const P of keys) {
        const P2 = flipFn(P);
        if (P2 && fits.has(P2)) { const a = find(P), b = find(P2); if (a !== b) { parent.set(a, b); mergePairs++; } }
      }
      // observed equalities
      let unexpected = 0, expectedSeen = 0;
      for (let i = 0; i < keys.length; i++) for (let j = i + 1; j < keys.length; j++) {
        const a = fits.get(keys[i]), b = fits.get(keys[j]);
        const eq = a.length === b.length && a.every((c, t) => c.eq(b[t]));
        if (eq) {
          if (find(keys[i]) === find(keys[j])) expectedSeen++;
          else { unexpected++; out.push('UNEXPECTED EQUALITY ' + label + ' k=' + k + ' ' + keys[i] + ' == ' + keys[j]); }
        }
      }
      // distinct polynomial count
      const distinct = new Set(keys.map(x => find(x))).size;
      // every expected merge pair must actually be equal
      let mergeBroken = 0;
      for (const P of keys) {
        const P2 = flipFn(P);
        if (P2 && fits.has(P2)) {
          const a = fits.get(P), b = fits.get(P2);
          if (!(a.length === b.length && a.every((c, t) => c.eq(b[t])))) mergeBroken++;
        }
      }
      return { patterns: keys.length, distinct, mergePairs, expectedSeen, unexpected, mergeBroken };
    }
    const an = analyzeSide(fitsN, 'NPGL', flipN);
    const ag = analyzeSide(fitsG, 'GSPLIT', flipG);
    out.push('k=' + k + ': patterns NPGL/GSPLIT=' + an.patterns + '/' + ag.patterns +
      ' distinct polys=' + an.distinct + '/' + ag.distinct +
      ' merges N(expected,observed,broken)=' + '(' + an.mergePairs + ',' + an.expectedSeen + ',' + an.mergeBroken + ')' +
      ' merges G(expected,observed,broken)=' + '(' + ag.mergePairs + ',' + ag.expectedSeen + ',' + ag.mergeBroken + ')' +
      ' periods=' + cd.npgl.period + '/' + cd.gsplit.period +
      ' evals=' + ev + ' fails=' + fa + ' unexpectedEqualities=' + (an.unexpected + ag.unexpected));
  }
  out.push('');
  out.push('# total: ' + totPat + ' pattern-polynomials fitted, ' + totEval + ' exact evaluations, ' + totFail + ' failures');
  out.push('# verification range: primes k<p<' + PMAX2 + ' (fit uses first k-2 primes per pattern; all other evaluations are independent).');
  out.push(mergeQuotientCheck().join('\n'));
  out.push('');
  out.push('# per-pattern closed forms (fitted, degree k-3 in q = p^2), k=4..9:');
  for (let k = 4; k <= 9; k++) {
    const { sD, nD, L } = f2PatternData(k);
    const cd = collapseAndPeriod(k);
    const groupsN = new Map(), groupsG = new Map();
    for (const p of primes) {
      if (p <= k) continue;
      const pat = patternOf(k, L, sD, nD, p % L);
      if (!groupsN.has(pat.npgl)) groupsN.set(pat.npgl, []);
      groupsN.get(pat.npgl).push(p);
      if (!groupsG.has(pat.gsplit)) groupsG.set(pat.gsplit, []);
      groupsG.get(pat.gsplit).push(p);
    }
    const coordLegend = [];
    let i = 0;
    for (const d of sD) { if (d >= 3) { coordLegend.push('c' + i + '=A' + d + ' (split d=' + d + ')'); i++; } }
    for (const d of nD) { if (d >= 3) { coordLegend.push('c' + i + '=B' + d + ' (ns d=' + d + ')'); i++; } }
    out.push('k=' + k + ' coordinates: ' + (coordLegend.join(', ') || '(all constant)'));
    for (const [pat, ps] of groupsN) {
      const need = k - 2;
      const xs = ps.slice(0, need).map(p => BigInt(p) * BigInt(p));
      const ys = ps.slice(0, need).map(p => new Fr(engine(k, p * p, p).N));
      out.push('  NPGL pattern ' + pat + ' (e.g. p=' + ps[0] + '): N = ' + pstr(lagrangeFit(xs, ys, k - 3)));
    }
    for (const [pat, ps] of groupsG) {
      const need = k - 2;
      const xs = ps.slice(0, need).map(p => BigInt(p) * BigInt(p));
      const ys = ps.slice(0, need).map(p => new Fr(engine(k, p * p, p).G));
      out.push('  GSPLIT pattern ' + pat + ' (e.g. p=' + ps[0] + '): G = ' + pstr(lagrangeFit(xs, ys, k - 3)));
    }
  }
  return out.join('\n') + '\n';
}

function mergeQuotientCheck() {
  // Merge Lemma (f-independent): for k >= 3 the split-d=k and ns-d=k per-term quotients
  // both equal the constant phi(k)/(2k). Proof: Fix^s_k(k) = (q-1)/k (only partition t=1, rem=0),
  // E^s_k = phi(k)/2 * q(q+1); Fix^n_k(k) = (q+1)/k, E^n_k = phi(k)/2 * q(q-1); both give
  // phi(k)/(2k) * (q^3-q)/(q^3-q). Machine check of the polynomial identity, k=4..28.
  const out = [];
  let ok = 0, bad = 0;
  const q3mq = pmul(pmul([new Fr(-1n), FR1], [FR1, FR1]), [FR0, FR1]);
  for (let k = 4; k <= 28; k++) {
    const Es = psmul([FR0, FR1, FR1], new Fr(phiBig(BigInt(k)), 2n));
    const Fs = binomPoly([new Fr(1n, BigInt(k)), new Fr(-1n, BigInt(k))], 1);
    const qs = pdiv(pmul(Es, Fs), q3mq);
    const En = psmul([FR0, new Fr(-1n), FR1], new Fr(phiBig(BigInt(k)), 2n));
    const Fn = binomPoly([new Fr(1n, BigInt(k)), new Fr(1n, BigInt(k))], 1);
    const qn = pdiv(pmul(En, Fn), q3mq);
    const want = new Fr(phiBig(BigInt(k)), 2n * BigInt(k));
    const eq = qs.length === 1 && qn.length === 1 && qs[0].eq(qn[0]) && qs[0].eq(want);
    if (eq) ok++; else { bad++; out.push('k=' + k + ' MERGE QUOTIENT MISMATCH'); }
  }
  out.push('# Merge Lemma symbolic check (split d=k quotient == ns d=k quotient == phi(k)/(2k)), k=4..28: ' + ok + ' OK, ' + bad + ' FAIL');
  return out;
}

// ---------------- symbolic derivation (independent of fitting) ----------------
function symbolicForms(k, side) {
  const { sD, nD, L, classes } = f2PatternData(k);
  const q3mq = pmul(pmul([new Fr(-1n), FR1], [FR1, FR1]), [FR0, FR1]); // (q-1)(q+1)q
  const idTerm = binomPoly([FR1, FR1], k); // C(q+1, k)
  const results = new Map();
  for (const cl of classes) {
    const r = cl.r;
    let num = idTerm.map(c => c); // identity (eps +1 both sides)
    for (const d of sD) {
      const active = (r * r - 1) % d === 0;
      const epsPos = (r * r - 1) % (2 * d) === 0;
      const E = d === 2 ? psmul([FR0, FR1, FR1], new Fr(1n, 2n)) : psmul([FR0, FR1, FR1], new Fr(phiBig(BigInt(d)), 2n));
      let fix = [];
      for (let t = 0; BigInt(t) * BigInt(d) <= BigInt(k); t++) {
        const rem = k - t * d;
        if (rem <= 2) {
          const c2 = binom(2n, BigInt(rem));
          const bp = binomPoly([new Fr(1n, BigInt(d)), new Fr(-1n, BigInt(d))], t); // C((q-1)/d, t)
          fix = padd(fix, psmul(bp, new Fr(c2)));
        }
      }
      const term = pmul(E, fix);
      let sgn;
      if (side === 'npgl') sgn = active ? FR1 : FR0;
      else sgn = active ? (epsPos ? FR1 : new Fr(-1n)) : FR0; // class absent: no term
      num = padd(num, psmul(term, sgn));
    }
    for (const d of nD) {
      const active = (r * r + 1) % d === 0;
      const epsPos = (r * r + 1) % (2 * d) === 0;
      const E = d === 2 ? psmul([FR0, new Fr(-1n), FR1], new Fr(1n, 2n)) : psmul([FR0, new Fr(-1n), FR1], new Fr(phiBig(BigInt(d)), 2n));
      let fix = [];
      if (k % d === 0) fix = binomPoly([new Fr(1n, BigInt(d)), new Fr(1n, BigInt(d))], k / d); // C((q+1)/d, k/d)
      const term = pmul(E, fix);
      let sgn;
      if (side === 'npgl') sgn = active ? FR1 : FR0;
      else sgn = active ? (epsPos ? FR1 : new Fr(-1n)) : FR0; // class absent: no term
      num = padd(num, psmul(term, sgn));
    }
    const poly = pdiv(num, q3mq);
    const key = side === 'npgl' ? cl.npgl : cl.gsplit;
    const prev = results.get(key);
    if (prev) {
      if (prev.length !== poly.length || !prev.every((c, t) => c.eq(poly[t]))) throw new Error('symbolic: pattern representation violated k=' + k + ' side=' + side + ' pat=' + key);
    } else results.set(key, poly);
  }
  return results;
}
function runSymbolic() {
  const out = [];
  out.push('# w95b symbolic: per-pattern closed forms derived directly from the Burnside term construction');
  out.push('# (independent of the Lagrange fit; cross-checked against the engine on all primes k<p<2000).');
  out.push('# Also verifies the pattern-representation claim: same pattern => same polynomial (else throws).');
  let cross = 0, crossFail = 0;
  const primes = sievePrimes(2000);
  for (let k = 4; k <= 9; k++) {
    for (const side of ['npgl', 'gsplit']) {
      const sym = symbolicForms(k, side);
      const { sD, nD, L } = f2PatternData(k);
      for (const p of primes) {
        if (p <= k) continue;
        const e = engine(k, p * p, p);
        const pat = patternOf(k, L, sD, nD, p % L);
        const key = side === 'npgl' ? pat.npgl : pat.gsplit;
        const poly = sym.get(key);
        const v = pevalFrInt(poly, BigInt(p) * BigInt(p));
        const want = side === 'npgl' ? e.N : e.G;
        cross++;
        if (!v.eq(new Fr(want))) { crossFail++; out.push('SYMBOLIC FAIL k=' + k + ' ' + side + ' p=' + p); }
      }
      out.push('k=' + k + ' ' + side + ': ' + sym.size + ' distinct polynomials, degree ' + (k - 3) + ' in q');
      for (const [pat, poly] of sym) out.push('  ' + pat + ': ' + pstr(poly));
    }
  }
  out.push('');
  out.push('# symbolic-vs-engine cross-checks: ' + cross + ' evaluations, ' + crossFail + ' failures (primes k<p<2000)');
  return out.join('\n') + '\n';
}

function runXCheck() {
  // symbolic-vs-fit polynomial identity: two independent derivations must agree exactly
  const out = [];
  out.push("# w95b xcheck: symbolic closed forms vs Lagrange-fit polynomials (k=4..9, both sides)");
  out.push("# symbolic = direct Burnside term construction; fit = interpolation from engine values.");
  let agree = 0, disagree = 0;
  const primes = sievePrimes(3000);
  for (let k = 4; k <= 9; k++) {
    const { sD, nD, L } = f2PatternData(k);
    for (const side of ["npgl", "gsplit"]) {
      const sym = symbolicForms(k, side);
      const groups = new Map();
      for (const p of primes) {
        if (p <= k) continue;
        const pat = patternOf(k, L, sD, nD, p % L);
        const key = side === "npgl" ? pat.npgl : pat.gsplit;
        if (!groups.has(key)) groups.set(key, []);
        groups.get(key).push(p);
      }
      for (const [key, ps] of groups) {
        const need = k - 2;
        const xs = ps.slice(0, need).map(p => BigInt(p) * BigInt(p));
        const ys = ps.slice(0, need).map(p => new Fr(side === "npgl" ? engine(k, p * p, p).N : engine(k, p * p, p).G));
        const fitP = lagrangeFit(xs, ys, k - 3);
        const symP = sym.get(key);
        const eq = symP && fitP.length === symP.length && fitP.every((c, t) => c.eq(symP[t]));
        if (eq) agree++; else { disagree++; out.push("DISAGREE k=" + k + " " + side + " " + key); }
      }
    }
  }
  out.push("# symbolic-vs-fit polynomial identity: " + agree + " agree, " + disagree + " disagree");
  return out.join("\n") + "\n";
}

// ---------------- main ----------------
const mode = process.argv[2];
if (mode === 'anchors') process.stdout.write(runAnchors());
else if (mode === 'census') process.stdout.write(runCensus());
else if (mode === 'census1') process.stdout.write(runCensus1(Number(process.argv[3]), Number(process.argv[4]), process.argv.slice(5).map(Number)));
else if (mode === 'patterns') process.stdout.write(runPatterns());
else if (mode === 'fit') process.stdout.write(runFit(Number(process.argv[3] || 4), Number(process.argv[4] || 28)));
else if (mode === 'symbolic') process.stdout.write(runSymbolic());
else if (mode === 'xcheck') process.stdout.write(runXCheck());
else { console.error('usage: node w95b.js {anchors|census|census1 p c k...|patterns|fit|symbolic|xcheck}'); process.exit(1); }

