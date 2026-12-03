#!/usr/bin/env node
'use strict';
/*
 * w88b.js — exact periods of the k=8/k=9 (and k=4,5,6,7 control) quasipolynomials
 * N_k^PGL / N_k^PSL / G_split on PRIMES, via inter-class polynomial comparison.
 *
 * Method: K1560 theorem A (w87.js closedNumerators) is a proved single-sum closed
 * form. For a prime q > k in residue class r (mod M), every indicator [d | q∓1],
 * [2d | q∓1] is a constant, every term is an explicit rational polynomial in q,
 * and q^3-q divides the numerator *as a polynomial* per class (the remainder has
 * degree < 3 but vanishes at the infinitely many primes of the class, Dirichlet).
 * So each class has an exact rational polynomial P_r with
 *   f(q) = P_r(q)  for every prime q > k,  q ≡ r (mod M).
 * The exact period (among divisors of M) is the minimal T | M through which
 * r ↦ P_r factors; we exhibit, for every proper divisor T of M, a witness pair
 * r ≡ r' (mod T) with P_r ≠ P_{r'}.
 *
 * Modes: node w88b.js self | periods | validate <limit> | tables
 */
const PHI = { 2: 1n, 3: 2n, 4: 2n, 5: 4n, 6: 2n, 7: 6n, 8: 4n, 9: 6n };

/* ---------------- exact rational arithmetic (Frac) ---------------- */
function gcdB(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d = 1n) { if (d < 0n) { n = -n; d = -d; } if (n === 0n) return { n: 0n, d: 1n }; const g = gcdB(n, d) || 1n; return { n: n / g, d: d / g }; }
const F0 = () => ({ n: 0n, d: 1n });
const fAdd = (a, b) => fr(a.n * b.d + b.n * a.d, a.d * b.d);
const fSub = (a, b) => fr(a.n * b.d - b.n * a.d, a.d * b.d);
const fMul = (a, b) => fr(a.n * b.n, a.d * b.d);
const fEq = (a, b) => a.n === b.n && a.d === b.d;
const fIs0 = (a) => a.n === 0n;
const fStr = (a) => a.d === 1n ? a.n.toString() : a.n + '/' + a.d;

/* ---------------- Frac polynomials (dense, index = power) ---------------- */
const pZero = () => [];
function pTrim(p) { while (p.length && p[p.length - 1].n === 0n) p.pop(); return p; }
function pAdd(a, b) { const n = Math.max(a.length, b.length); const r = []; for (let i = 0; i < n; i++) r.push(fAdd(a[i] || F0(), b[i] || F0())); return pTrim(r); }
function pSub(a, b) { const n = Math.max(a.length, b.length); const r = []; for (let i = 0; i < n; i++) r.push(fSub(a[i] || F0(), b[i] || F0())); return pTrim(r); }
function pMul(a, b) { if (!a.length || !b.length) return pZero(); const r = new Array(a.length + b.length - 1).fill(null).map(() => F0()); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] = fAdd(r[i + j], fMul(a[i], b[j])); return pTrim(r); }
function pScale(a, f) { return pTrim(a.map(c => fMul(c, f))); }
function pEq(a, b) { if (a.length !== b.length) return false; for (let i = 0; i < a.length; i++) if (!fEq(a[i], b[i])) return false; return true; }
function pEval(p, x) { let r = F0(); const X = fr(BigInt(x)); for (let i = p.length - 1; i >= 0; i--) r = fAdd(fMul(r, X), p[i]); return r; }
function pDivExact(a, b) { // a, b Frac polys, b nonzero; asserts zero remainder
  a = a.slice(); const db = b.length - 1; const lc = b[db];
  let rem = a.slice(); const q = new Array(Math.max(0, a.length - db)).fill(null).map(() => F0());
  while (rem.length - 1 >= db && rem.length > 0) {
    const dr = rem.length - 1;
    const c = fDiv(rem[dr], lc);
    q[dr - db] = c;
    for (let i = 0; i <= db; i++) rem[dr - db + i] = fSub(rem[dr - db + i], fMul(c, b[i]));
    rem = pTrim(rem);
  }
  if (rem.length !== 0) throw new Error('pDivExact: nonzero remainder deg ' + (rem.length - 1));
  return pTrim(q);
}
const fDiv = (a, b) => fr(a.n * b.d, a.d * b.n);
function binomLinear(l0, l1, j) { // C(l1*q + l0, j) as Frac poly; l0,l1 BigInt
  let p = [fr(1n)]; // 1
  for (let i = 0n; i < BigInt(j); i++) {
    p = pMul(p, [fSub(fr(l0), fr(i)), fr(l1)]); // (l1 q + l0 - i)
  }
  let fact = 1n; for (let i = 2n; i <= BigInt(j); i++) fact *= i;
  return pScale(p, fr(1n, fact));
}

/* ---------------- symbolic class polynomials from K1560 theorem A ---------------- */
const mod = (a, m) => ((a % m) + m) % m;
function classPolys(k, r) {
  // prime q > k, q ≡ r (mod M) where M covers all indicators below.
  // indicators: [d | q - 1] = [r ≡ 1 (d)], [d | q + 1] = [r ≡ -1 (d)],
  //            [d | (q-1)/2] = [2d | q-1] = [r ≡ 1 (2d)], similarly ns.
  const ind = (d, s) => (mod(r - s, d) === 0) ? 1 : 0;
  // identity term C(q+1, k)
  const idTerm = binomLinear(1n, 1n, k);
  // parabolic Fix_k = 0 for prime q > k (k-b in {k,k-1,k-2}, 0 < k-b < q, q ∤ k-b)
  let pgl = idTerm.slice();
  let psl = idTerm.slice();
  for (let d = 2; d <= k; d++) {
    // ---- counts ----
    const cntSplit = (d === 2) ? pScale([F0(), fr(1n), fr(1n)], fr(1n, 2n)) : pScale([F0(), fr(1n), fr(1n)], fr(PHI[d], 2n));
    const cntNs = (d === 2) ? pScale([fr(0n), fr(-1n), fr(1n)], fr(1n, 2n)) : pScale([fr(0n), fr(-1n), fr(1n)], fr(PHI[d], 2n));
    if (ind(d, 1)) {
      const fs = fixSplitPoly(d, k);
      if (fs.length) {
        const t = pMul(cntSplit, fs);
        pgl = pAdd(pgl, t);
        if (ind(2 * d, 1)) psl = pAdd(psl, t);
      }
    }
    if (ind(d, -1) && k % d === 0) {
      const t = pMul(cntNs, fixNsPoly(d, k));
      pgl = pAdd(pgl, t);
      if (ind(2 * d, -1)) psl = pAdd(psl, t);
    }
  }
  const den = [fr(0n), fr(-1n), F0(), fr(1n)]; // q^3 - q
  const nPGL = pDivExact(pgl, den);
  const nPSL = pDivExact(pScale(psl, fr(2n)), den);
  const gs = pDivExact(pSub(pScale(psl, fr(2n)), pgl), den);
  return { nPGL, nPSL, gs, pgl, psl };
}
function binom(n, r) { let x = 1; for (let i = 0; i < r; i++) x = x * (n - i) / (i + 1); return x; }
function fixSplitPoly(d, k) { // Fix_k of split order-d element, symbolic in q (per class)
  let s = pZero();
  for (let b = 0; b <= 2; b++) {
    const rem = k - b;
    if (rem >= 0 && rem % d === 0) {
      const c2 = binom(2, b);
      if (c2 === 0) continue;
      const j = rem / d;
      if (j === 0) { s = pAdd(s, pScale([fr(1n)], fr(BigInt(c2)))); continue; }
      // C((q-1)/d, j): substitute L = (q-1)/d: coefficients l1 = 1/d, l0 = -1/d
      s = pAdd(s, pScale(binomLinearF(fr(-1n, BigInt(d)), fr(1n, BigInt(d)), j), fr(BigInt(c2))));
    }
  }
  return s;
}
function fixNsPoly(d, k) { // Fix_k of ns order-d element (k % d == 0), symbolic
  const j = k / d;
  if (j === 0) return [fr(1n)];
  return binomLinearF(fr(1n, BigInt(d)), fr(1n, BigInt(d)), j);
}
function binomLinearF(l0, l1, j) { // C(l1*q + l0, j), Frac linear args
  let p = [fr(1n)];
  for (let i = 0n; i < BigInt(j); i++) p = pMul(p, [fSub(l0, fr(i)), l1]);
  let fact = 1n; for (let i = 2n; i <= BigInt(j); i++) fact *= i;
  return pScale(p, fr(1n, fact));
}

/* ---------------- modulus per (k, function) ---------------- */
function classModulus(k, fn) { // fn in {'pgl','psl','gs'}
  // PSL/GS need [2d | q∓1] for all d with a split/ns Fix_k term; PGL needs [d | q∓1].
  let ds = [];
  for (let d = 2; d <= k; d++) {
    let hasSplit = false, hasNs = false;
    for (let b = 0; b <= 2; b++) { const rem = k - b; if (rem >= 0 && rem % d === 0 && binom(2, b) > 0) hasSplit = true; }
    if (k % d === 0) hasNs = true;
    if (hasSplit || hasNs) ds.push(d);
  }
  let M = 1;
  for (const d of ds) {
    M = lcm(M, fn === 'pgl' ? d : 2 * d);
  }
  return M;
}
function lcm(a, b) { return a / gcdN(a, b) * b; }
function gcdN(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function divisors(M) { const ds = []; for (let i = 1; i <= M; i++) if (M % i === 0) ds.push(i); return ds; }
function coprimeClasses(M) { const cs = []; for (let r = 1; r < M; r++) if (gcdN(r, M) === 1) cs.push(r); return cs; }

/* ---------------- build all class polys + minimality ---------------- */
function analyze(k) {
  const out = { k };
  for (const fn of ['pgl', 'psl', 'gs']) {
    const M = classModulus(k, fn);
    const classes = coprimeClasses(M);
    const polys = new Map();
    for (const r of classes) polys.set(r, classPolys(k, r)[fn === 'pgl' ? 'nPGL' : fn === 'psl' ? 'nPSL' : 'gs']);
    // minimality among divisors of M
    const results = [];
    let exactPeriod = M;
    for (const T of divisors(M)) {
      if (T === M) continue;
      // does r ↦ P_r factor through mod T? need P_r == P_{r'} for all coprime r ≡ r' (T)
      let witness = null, pairs = 0;
      outer: for (const r of classes) {
        for (let r2 = r + T; r2 < M; r2 += T) {
          if (gcdN(r2, M) !== 1) continue;
          pairs++;
          if (!pEq(polys.get(r), polys.get(r2))) { witness = [r, r2]; break outer; }
        }
      }
      if (pairs === 0) { exactPeriod = Math.min(exactPeriod, T); results.push({ T, factors: true, vacuous: true }); continue; } // no coprime pairs: parity artifact (true but vacuous period)
      if (!witness) { exactPeriod = Math.min(exactPeriod, T); results.push({ T, factors: true }); }
      else results.push({ T, factors: false, witness });
    }
    out[fn] = { M, nClasses: classes.length, deg: (polys.get(classes[0]) || []).length - 1, exactPeriod, results, polys };
  }
  return out;
}

/* ---------------- validation against w87 closedCounts ---------------- */
function validate(k, limit) {
  const w87 = require('./w87.js');
  const sieve = (n) => { const c = new Uint8Array(n + 1); const ps = []; for (let i = 2; i <= n; i++) if (!c[i]) { ps.push(i); for (let j = i * i; j <= n; j += i) c[j] = 1; } return ps; };
  const A = { pgl: analyze2(k, 'pgl'), psl: analyze2(k, 'psl'), gs: analyze2(k, 'gs') };
  let n = 0, bad = 0;
  for (const q of sieve(limit)) {
    if (q <= k) continue;
    const cc = w87.closedCounts(q, k, q);
    if (cc.fail) throw new Error('closedCounts fail q=' + q);
    for (const fn of ['pgl', 'psl', 'gs']) {
      const r = mod(q, A[fn].M);
      const P = A[fn].polys.get(r);
      if (!P) throw new Error(`no class poly k=${k} ${fn} r=${r} q=${q}`);
      const v = pEval(P, q);
      const target = fn === 'pgl' ? cc.nPGL : fn === 'psl' ? cc.nPSL : cc.gsplit;
      if (!(v.d === 1n && v.n === target)) { bad++; if (bad < 10) console.log(`MISMATCH k=${k} ${fn} q=${q} r=${r}: poly ${v.n}/${v.d} vs closed ${target}`); }
    }
    n++;
  }
  return { n, bad };
}
function analyze2(k, fn) { const a = analyze(k); return a[fn]; }

/* ---------------- CLI ---------------- */
if (require.main === module) {
  const mode = process.argv[2] || 'self';
  if (mode === 'periods') {
    for (const k of [4, 5, 6, 7, 8, 9]) {
      const a = analyze(k);
      for (const fn of ['pgl', 'psl', 'gs']) {
        const d = a[fn];
        console.log(`k=${k} ${fn}: modulus M=${d.M} classes=${d.nClasses} deg=${d.deg} exactPeriod=${d.exactPeriod}`);
        for (const res of d.results) {
          if (res.factors && res.vacuous) console.log(`   T=${res.T}: VACUOUS (no coprime pairs; parity artifact)`);
          else if (res.factors) console.log(`   T=${res.T}: FACTORS THROUGH (smaller period!)`);
          else if (res.T >= d.M / 10 || res.T <= 12) console.log(`   T=${res.T}: blocked by witness r=${res.witness[0]}, r'=${res.witness[1]}`);
        }
      }
    }
  } else if (mode === 'validate') {
    const limit = Number(process.argv[3] || 200000);
    for (const k of [4, 5, 6, 7, 8, 9]) {
      const t0 = Date.now();
      const { n, bad } = validate(k, limit);
      console.log(`validate k=${k}: primes ${k}<q<=${limit}: ${n} checked, mismatches=${bad}, ${Date.now() - t0}ms`);
    }
  } else if (mode === 'witnesses') {
    // dump every proper divisor T with its status and witness pair (full record)
    for (const k of [4, 5, 6, 7, 8, 9]) {
      const a = analyze(k);
      for (const fn of ['pgl', 'psl', 'gs']) {
        const d = a[fn];
        console.log(`k=${k} ${fn}: M=${d.M} classes=${d.nClasses} exactPeriod=${d.exactPeriod}`);
        for (const res of d.results) {
          if (res.factors && res.vacuous) console.log(`  T=${res.T}: VACUOUS period (no coprime pairs; parity artifact)`);
          else if (res.factors) console.log(`  T=${res.T}: FACTORS THROUGH`);
          else console.log(`  T=${res.T}: blocked, witness r=${res.witness[0]} r'=${res.witness[1]}`);
        }
      }
    }
  } else if (mode === 'dump') {
    // dump all class polynomials k=4..9 as JSON to stdout
    const out = {};
    for (const k of [4, 5, 6, 7, 8, 9]) {
      const a = analyze(k); out[k] = {};
      for (const fn of ['pgl', 'psl', 'gs']) {
        const d = a[fn];
        out[k][fn] = { M: d.M, exactPeriod: d.exactPeriod, polys: {} };
        for (const [r, P] of d.polys) out[k][fn].polys[r] = P.map(fStr);
      }
    }
    console.log(JSON.stringify(out, null, 1));
  } else if (mode === 'tables') {
    for (const k of [8, 9]) {
      const a = analyze(k);
      for (const fn of ['pgl', 'psl', 'gs']) {
        const d = a[fn];
        console.log(`k=${k} ${fn}: M=${d.M} exactPeriod=${d.exactPeriod} classes=${d.nClasses}`);
        const rs = [...d.polys.keys()].sort((x, y) => x - y);
        for (const r of rs.slice(0, 6)) console.log(`   r=${r}: ` + d.polys.get(r).map(fStr).join(', '));
        console.log(`   ... (${rs.length} classes total)`);
      }
    }
  } else if (mode === 'self') {
    // k=4 control: must reproduce w88 C24 constants exactly
    const a = analyze(4);
    const gs = a.gs;
    const C24 = { 1: 23, 5: -5, 7: 17, 11: -11, 13: 11, 17: 7, 19: 5, 23: 1 };
    let ok = true;
    for (const r of Object.keys(C24).map(Number)) {
      const P = gs.polys.get(r);
      // expect P(q) = (q + c)/24: coeff of q: 1/24, constant c/24
      const c = fMul(P[1], fr(24n)); // should be 1
      const k1 = fMul(P[0], fr(24n)); // should be c
      if (!(fEq(c, fr(1n)) && fEq(k1, fr(BigInt(C24[r]))))) { ok = false; console.log(`k=4 gs r=${r}: got ${fStr(P[0])}q+${fStr(P[0])} / c=${fStr(k1)} expected c=${C24[r]}`); }
    }
    console.log('k=4 control (C24 reproduction):', ok ? 'OK' : 'FAIL');
    console.log('k=4 periods: pgl', a.pgl.exactPeriod, 'psl', a.psl.exactPeriod, 'gs', a.gs.exactPeriod, '(expect gs=24)');
  }
}
module.exports = { analyze, validate, classPolys, classModulus, _h: { fr, F0, fAdd, fSub, fMul, fDiv, pAdd, pSub, pMul, pScale, pEval, binomLinear, binomLinearF, fixSplitPoly, fixNsPoly } };
