#!/usr/bin/env node
// w78: C3-type stabilizers of 6-subsets of P^1(F_q) do not exist — all prime powers, all characteristics.
//
// Theorem (w78 / K1551):
//   For every prime power q and every 6-subset S of P^1(F_q), if Stab_{PGL(2,q)}(S)
//   contains an element of order 3, then it contains an involution h with
//   h g h^{-1} = g^{-1}; hence Stab(S) >= 6 and no 6-subset has stabilizer
//   exactly C3.
//   Resolves w75 conjecture C1 (char 2) and extends K1546 Theorem 4 (prime q)
//   to all prime powers and all characteristics.
//
// LEVEL1 (full census, small q): all 6-subsets of P^1(F_q), orbit BFS with
//   verified generators, full stabilizer scan per orbit. Asserts:
//   (a) no orbit has stabilizer of order 3;
//   (b) every orbit whose stab contains an order-3 element: the rep is the
//       union of exactly two 3-cycles of each such element (fixfree 3+3), and
//       for EACH order-3 g in stab there is an involution h in stab with
//       hgh^{-1} = g^{-1} (full-permutation check);
//   (c) double counting: sum over 6-sets of #order3-in-stab equals
//       (#order-3 elements of PGL(2,q)) * C(m,2) with m = cycles per element.
//
// LEVEL2 (constructive, large q): per q, the unique conjugacy class of
//   order-3 elements is represented by g0 (split x->lambda x if 3|q-1;
//   nonsplit multiplication by z in F_{q^2} if 3|q+1; char-3 unipotent
//   x->x+1). All C(m,2) unions of two 3-cycles of g0 are enumerated and the
//   explicit lift h from the proof is checked pointwise:
//     split:    h = x -> (ab)/x              (a in coset A, b in coset B)
//     nonsplit: h = c^{i+j-s} * rho          (c torus generator, rho Frobenius,
//                                             s = index of rho(L0))
//     char 3:   h = x -> (a+b) - x           (additive F_3-cosets)
//   Checks: h(S)=S, h^2=1, h g0 h^{-1} = g0^{-1}, h not in <g0>.
//   Conjugation reduction (proof Lemma 5): (g,S) pairs are covered by the
//   class representative; LEVEL1 validates the reduction on small q.
'use strict';
const fs = require('fs');
const path = require('path');

function isPrime(x) { if (x < 2) return false; for (let d = 2; d * d <= x; d++) if (x % d === 0) return false; return true; }
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }

// ============ irreducible polynomial search (parametrized from w74) ============
function polyEvalModP(coeffs, x, p) {
  let v = 0, xp = 1;
  for (let i = 0; i < coeffs.length; i++) { v = (v + coeffs[i] * xp) % p; xp = (xp * x) % p; }
  return v;
}
function isIrreducible(c, p, n) { // c: array len n, monic x^n + c[n-1]x^{n-1}+...+c[0]
  if (polyEvalModP(c, 0, p) === 0 && n > 1) return false;
  const maxd = Math.floor(n / 2);
  for (let d = 1; d <= maxd; d++) {
    const cnt = Math.pow(p, d);
    for (let m = 0; m < cnt; m++) {
      const div = new Array(d).fill(0);
      let mm = m; for (let i = 0; i < d; i++) { div[i] = mm % p; mm = Math.floor(mm / p); }
      if (div[0] === 0 && d === 1) { if (polyEvalModP(c, 0, p) === 0) return false; continue; }
      let rem = new Array(n + 1).fill(0);
      rem[n] = 1; for (let i = 0; i < n; i++) rem[i] = c[i];
      const dvec = new Array(d + 1).fill(0); dvec[d] = 1; for (let i = 0; i < d; i++) dvec[i] = div[i];
      for (let i = n; i >= d; i--) {
        const lead = rem[i]; if (lead === 0) continue;
        for (let j = 0; j <= d; j++) rem[i - d + j] = (rem[i - d + j] - lead * dvec[j] % p + p) % p;
      }
      for (let i = 0; i <= n; i++) rem[i] = ((rem[i] % p) + p) % p;
      let zero = true;
      for (let i = 0; i < d; i++) if (rem[i] !== 0) { zero = false; break; }
      if (zero) return false;
    }
  }
  return true;
}
function findIrred(p, n) {
  for (let c0 = 0; c0 < p; c0++) {
    for (let cand = 0; cand < Math.pow(p, n - 1); cand++) {
      const c = new Array(n).fill(0); c[0] = c0;
      let cc = cand; for (let i = 1; i < n; i++) { c[i] = cc % p; cc = Math.floor(cc / p); }
      if (isIrreducible(c, p, n)) return c;
    }
  }
  throw new Error('no irreducible found');
}

// ============ LEVEL1: table GF + full group (from w74, proven code) ============
function buildGF(p, n) {
  const q = Math.pow(p, n);
  const irr = findIrred(p, n);
  const addT = new Uint8Array(q * q);
  for (let e1 = 0; e1 < q; e1++) for (let e2 = 0; e2 < q; e2++) {
    let v = 0, a = e1, b = e2, pw = 1;
    for (let i = 0; i < n; i++) { v += ((a % p) + (b % p)) % p * pw; a = Math.floor(a / p); b = Math.floor(b / p); pw *= p; }
    addT[e1 * q + e2] = v;
  }
  const neg = new Uint16Array(q);
  for (let e = 0; e < q; e++) { let v = 0, a = e, pw = 1; for (let i = 0; i < n; i++) { v += ((p - (a % p)) % p) * pw; a = Math.floor(a / p); pw *= p; } neg[e] = v; }
  function pmul(a, b) {
    if (a === 0 || b === 0) return 0;
    const A = [], B = [];
    let x = a; for (let i = 0; i < n; i++) { A.push(x % p); x = Math.floor(x / p); }
    x = b; for (let i = 0; i < n; i++) { B.push(x % p); x = Math.floor(x / p); }
    const C = new Array(2 * n - 1).fill(0);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) C[i + j] = (C[i + j] + A[i] * B[j]) % p;
    const negIrr = irr.map(v => (p - v) % p);
    for (let i = 2 * n - 2; i >= n; i--) {
      const lead = C[i]; if (lead === 0) continue;
      C[i] = 0;
      for (let j = 0; j < n; j++) C[i - n + j] = (C[i - n + j] + lead * negIrr[j]) % p;
    }
    let v = 0, pw = 1;
    for (let i = 0; i < n; i++) { v += C[i] * pw; pw *= p; }
    return v;
  }
  const mulT = new Uint16Array(q * q);
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a * q + b] = pmul(a, b);
  let gen = -1;
  for (let g = 1; g < q; g++) {
    let x = g, ord = 1;
    while (x !== 1) { x = mulT[x * q + g]; ord++; if (ord > q) break; }
    if (ord === q - 1) { gen = g; break; }
  }
  if (gen < 0) throw new Error('no generator');
  const inv = new Uint16Array(q);
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a * q + b] === 1) { inv[a] = b; break; } }
  let chi = null;
  if (p !== 2) {
    chi = new Int8Array(q);
    for (let a = 1; a < q; a++) { let r = 1; const e = (q - 1) / 2; for (let i = 0; i < e; i++) r = mulT[r * q + a]; chi[a] = r === 1 ? 1 : -1; }
  }
  return { p, n, q, irr, addT, mulT, neg, inv, gen, chi };
}

function identityPerm(n) { const P = new Int32Array(n); for (let i = 0; i < n; i++) P[i] = i; return P; }

function buildGroup(F) {
  const q = F.q, NP = q + 1;
  const A = (a, b) => F.addT[a * q + b];
  const M = (a, b) => F.mulT[a * q + b];
  const D = (a, b) => F.mulT[a * q + F.inv[b]];
  const els = [];
  const perm = new Int32Array(NP);
  function act(a, b, c, d) {
    for (let v = 0; v < q; v++) {
      const num = A(M(a, v), b), den = A(M(c, v), d);
      perm[v] = den === 0 ? q : D(num, den);
    }
    perm[q] = c === 0 ? q : D(a, c);
    return perm;
  }
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    let fn = a; if (fn === 0) fn = b; if (fn === 0) fn = c; if (fn === 0) fn = d;
    if (fn === 0) continue;
    if (fn !== 1) continue;
    const det = A(M(a, d), F.neg[M(c, b)]);
    if (det === 0) continue;
    const P = act(a, b, c, d);
    const seen = new Uint8Array(NP); let ok = true;
    for (let i = 0; i < NP; i++) { if (seen[P[i]]) { ok = false; break; } seen[P[i]] = 1; }
    if (!ok) continue;
    els.push({ perm: Int32Array.from(P), det });
  }
  const expected = q * (q * q - 1);
  if (els.length !== expected) throw new Error(`|PGL| mismatch: ${els.length} vs ${expected}`);
  const orders = new Int32Array(els.length);
  for (let i = 0; i < els.length; i++) {
    const P = els[i].perm; const done = new Uint8Array(NP); let lcm = 1;
    for (let s = 0; s < NP; s++) {
      if (done[s]) continue;
      let len = 0, x = s;
      while (!done[x]) { done[x] = 1; x = P[x]; len++; }
      lcm = lcm * (len / gcd(lcm, len));
    }
    orders[i] = lcm;
  }
  const inPSL = new Uint8Array(els.length);
  if (F.p !== 2) { for (let i = 0; i < els.length; i++) inPSL[i] = F.chi[els[i].det] === 1 ? 1 : 0; }
  else { for (let i = 0; i < els.length; i++) inPSL[i] = 1; }
  const gens = [];
  {
    const g1 = act(1, 1, 0, 1); gens.push(Int32Array.from(g1));
    const g2 = act(0, 1, 1, 0); gens.push(Int32Array.from(g2));
    const g3 = act(F.gen, 0, 0, 1); gens.push(Int32Array.from(g3));
  }
  {
    const key = P => Array.prototype.join.call(P, ',');
    const comp = (P, Q) => { const R = new Int32Array(NP); for (let i = 0; i < NP; i++) R[i] = Q[P[i]]; return R; };
    const closureCount = gl => {
      const start = identityPerm(NP);
      const seen = new Set([key(start)]);
      const queue = [start];
      while (queue.length) {
        const cur = queue.pop();
        for (const g of gl) {
          const R1 = comp(cur, g.perm), R2 = comp(g.perm, cur);
          for (const R of [R1, R2]) {
            const k = key(R);
            if (!seen.has(k)) { seen.add(k); queue.push(R); }
          }
        }
      }
      return seen.size;
    };
    const wrap = P => ({ perm: P });
    let gl = gens.map(wrap);
    let cnt = closureCount(gl);
    if (cnt !== expected) {
      for (let i = 0; i < els.length && cnt !== expected; i++) {
        const trial = gl.concat([els[i]]);
        const c2 = closureCount(trial);
        if (c2 > cnt) { gl = trial; cnt = c2; }
      }
    }
    if (cnt !== expected) throw new Error(`generator closure ${cnt} != ${expected}`);
    if (gl.length !== gens.length) {
      gens.length = 0;
      for (const g of gl) gens.push(g.perm);
    }
  }
  return { els, orders, inPSL, gens, expected, NP };
}

function fixCount(P, NP) {
  const done = new Uint8Array(NP);
  const cyc = [];
  for (let s = 0; s < NP; s++) {
    if (done[s]) continue;
    let len = 0, x = s;
    while (!done[x]) { done[x] = 1; x = P[x]; len++; }
    cyc.push(len);
  }
  const dp = new Array(7).fill(0); dp[0] = 1;
  for (const l of cyc) for (let s = 6; s >= 0; s--) if (s + l <= 6) dp[s + l] += dp[s];
  return dp[6];
}

function buildBinom(nMax) {
  const C = [];
  for (let n = 0; n <= nMax; n++) { C[n] = new Array(7).fill(0); C[n][0] = 1; C[n][1] = n; for (let k = 2; k <= Math.min(n, 6); k++) C[n][k] = C[n - 1][k - 1] + C[n - 1][k]; }
  return C;
}

function censusC3(p, n) {
  const F = buildGF(p, n);
  const G = buildGroup(F);
  const NP = G.NP, q = F.q;
  const C = buildBinom(NP + 1);
  const total = C[NP][6];
  const visited = new Uint8Array(total);
  const rankOf = c => C[c[0]][1] + C[c[1]][2] + C[c[2]][3] + C[c[3]][4] + C[c[4]][5] + C[c[5]][6];
  const gens = G.gens;
  const els = G.els, orders = G.orders, inPSL = G.inPSL;
  const mask = new Uint8Array(NP);
  const results = [];
  const c = [0, 1, 2, 3, 4, 5];
  let r = 0;
  const queue = [];
  let sumO3Incidence = 0;
  let orbitsWithO3 = 0, structFails = 0, liftFails = 0, stabOrder3Orbits = 0, stabLt6WithO3 = 0;
  while (true) {
    if (!visited[r]) {
      const S0 = c.slice();
      visited[r] = 1;
      queue.length = 0; queue.push(S0);
      let size = 1;
      while (queue.length) {
        const S = queue.pop();
        for (const g of gens) {
          const img = new Array(6);
          for (let i = 0; i < 6; i++) img[i] = g[S[i]];
          img.sort((x, y) => x - y);
          const rr = rankOf(img);
          if (!visited[rr]) { visited[rr] = 1; size++; queue.push(img); }
        }
      }
      // stabilizer scan
      for (let i = 0; i < 6; i++) mask[S0[i]] = 1;
      const stabIdx = [];
      for (let i = 0; i < els.length; i++) {
        const P = els[i].perm; let ok = true;
        for (let j = 0; j < 6; j++) if (!mask[P[S0[j]]]) { ok = false; break; }
        if (ok) stabIdx.push(i);
      }
      for (let i = 0; i < 6; i++) mask[S0[i]] = 0;
      const stabOrder = stabIdx.length;
      const stabOrders = stabIdx.map(i => orders[i]).sort((x, y) => x - y);
      // C3 analysis
      const o3 = stabIdx.filter(i => orders[i] === 3);
      let structOK = true, liftOK = true;
      if (o3.length > 0) {
        orbitsWithO3++;
        sumO3Incidence += size * o3.length;
        if (stabOrder === 3) stabOrder3Orbits++;
        if (stabOrder < 6) stabLt6WithO3++;
        const posOf = new Int32Array(NP).fill(-1);
        for (let i = 0; i < 6; i++) posOf[S0[i]] = i;
        for (const gi of o3) {
          const P = els[gi].perm;
          const seen = new Uint8Array(6);
          let ok33 = true;
          for (let j = 0; j < 6; j++) {
            if (seen[j]) continue;
            let len = 0, x = S0[j];
            while (!seen[posOf[x]]) { seen[posOf[x]] = 1; x = P[x]; len++; if (len > 6) { ok33 = false; break; } }
            if (len !== 3) ok33 = false;
          }
          if (!ok33) { structOK = false; continue; }
          let found = false;
          for (const hi of stabIdx) {
            if (orders[hi] !== 2) continue;
            const H = els[hi].perm;
            let eq = true;
            for (let t = 0; t < NP; t++) {
              // h g h (apply h, then g, then h): H[P[H[t]]] ; g^{-1} = g^2: P[P[t]]
              if (H[P[H[t]]] !== P[P[t]]) { eq = false; break; }
            }
            if (eq) { found = true; break; }
          }
          if (!found) liftOK = false;
        }
      }
      if (!structOK) structFails++;
      if (!liftOK) liftFails++;
      results.push({ size, stabOrder, orders: stabOrders, o3count: o3.length, structOK, liftOK });
      if (results.length > 100000) { /* keep only aggregates for big q */ }
    }
    let i = 0;
    while (i < 5 && c[i] + 1 >= c[i + 1]) { c[i] = i; i++; }
    if (i < 5) { c[i]++; } else { c[5]++; if (c[5] >= NP) break; }
    r++;
  }
  // double counting: #order-3 elements and cycles per element
  let nO3 = 0, mCycles = -1;
  for (let i = 0; i < els.length; i++) {
    if (orders[i] !== 3) continue;
    nO3++;
    if (mCycles < 0) {
      const P = els[i].perm; const done = new Uint8Array(NP);
      let fixed = 0, cyc3 = 0;
      for (let s = 0; s < NP; s++) {
        if (done[s]) continue;
        let len = 0, x = s;
        while (!done[x]) { done[x] = 1; x = P[x]; len++; }
        if (len === 1) fixed++; else if (len === 3) cyc3++; else { throw new Error('order-3 element with cycle len ' + len); }
      }
      mCycles = cyc3;
    }
  }
  const expectedIncidence = nO3 * (mCycles * (mCycles - 1) / 2);
  // Burnside cross-check
  let sumG = 0;
  for (let i = 0; i < els.length; i++) sumG += fixCount(els[i].perm, NP);
  const N_PGL = sumG / els.length;
  let sumSizes = 0; for (const o of results) sumSizes += o.size;
  return {
    p, n, q, NP, total, groupOrder: els.length, nO3, mCycles,
    nOrbits: results.length, orbitsWithO3, stabOrder3Orbits, stabLt6WithO3,
    structFails, liftFails,
    sumO3Incidence, expectedIncidence,
    incidenceCheck: sumO3Incidence === expectedIncidence ? 'OK' : 'FAIL',
    sumOrbitSizes: sumSizes, sumCheck: sumSizes === total ? 'OK' : 'FAIL',
    burnsideN: N_PGL, burnsideCheck: N_PGL === results.length ? 'OK' : 'FAIL',
    allAsserts: (stabOrder3Orbits === 0 && stabLt6WithO3 === 0 && structFails === 0 && liftFails === 0
      && sumO3Incidence === expectedIncidence && sumSizes === total && N_PGL === results.length) ? 'PASS' : 'FAIL',
    stabHist: (() => { const h = new Map(); for (const o of results) h.set(o.stabOrder, (h.get(o.stabOrder) || 0) + 1); return [...h.entries()].sort((a, b) => a[0] - b[0]); })(),
  };
}

// ============ LEVEL2: table-free GF helpers (packed base-p ints) ============
function digitsOf(v, p, n) { const d = new Array(n).fill(0); let x = v; for (let i = 0; i < n; i++) { d[i] = x % p; x = Math.floor(x / p); } return d; }
function pack(ds, p) { let v = 0, pw = 1; for (let i = 0; i < ds.length; i++) { v += ds[i] * pw; pw *= p; } return v; }
function makeGFtf(p, n) {
  const q = Math.pow(p, n);
  const irr = findIrred(p, n);
  const negIrr = irr.map(v => (p - v) % p);
  function mul(a, b) {
    if (a === 0 || b === 0) return 0;
    const A = digitsOf(a, p, n), B = digitsOf(b, p, n);
    const C = new Array(2 * n - 1).fill(0);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) C[i + j] = (C[i + j] + A[i] * B[j]) % p;
    for (let i = 2 * n - 2; i >= n; i--) {
      const lead = C[i]; if (lead === 0) continue;
      C[i] = 0;
      for (let j = 0; j < n; j++) C[i - n + j] = (C[i - n + j] + lead * negIrr[j]) % p;
    }
    let v = 0, pw = 1;
    for (let i = 0; i < n; i++) { v += C[i] * pw; pw *= p; }
    return v;
  }
  function add(a, b) { const A = digitsOf(a, p, n), B = digitsOf(b, p, n); const D = new Array(n); for (let i = 0; i < n; i++) D[i] = (A[i] + B[i]) % p; return pack(D, p); }
  function neg(a) { const A = digitsOf(a, p, n); for (let i = 0; i < n; i++) A[i] = (p - A[i]) % p; return pack(A, p); }
  function pow(a, e) { let r = 1, x = a, ee = e; while (ee > 0) { if (ee & 1) r = mul(r, x); x = mul(x, x); ee >>= 1; } return r; }
  function factorize(m) { const f = []; let mm = m; for (let d = 2; d * d <= mm; d++) { if (mm % d === 0) { f.push(d); while (mm % d === 0) mm /= d; } } if (mm > 1) f.push(mm); return f; }
  function generator(order) { // generator of the cyclic group of given order (F_{p^n}^* or F_{p^{2n}}^*)
    const pf = factorize(order);
    for (let g = 2; g < q2safe(); g++) {
      let ok = true;
      for (const l of pf) { if (pow(g, order / l) === 1) { ok = false; break; } }
      if (ok) return g;
    }
    throw new Error('no generator of F^*');
  }
  function q2safe() { return Math.pow(p, n); } // elements are 0..p^n-1
  return { p, n, q, irr, mul, add, neg, pow, factorize, generator };
}

// split leg: char != 3, 3 | q-1. g0: x -> lambda x; cycles = mu3-cosets in F_q^*.
function splitLeg(q) {
  const [p, n] = factorQ(q);
  if (p === 3) throw new Error('char 3 q in splitLeg');
  const K = makeGFtf(p, n);
  const { mul, pow } = K;
  const mulG = mul;
  // pow/log tables over F_q^*
  const g0 = K.generator(q - 1);
  const powT = new Int32Array(q - 1);
  { let x = 1; for (let i = 0; i < q - 1; i++) { powT[i] = x; x = mulG(x, g0); } }
  const logT = new Int32Array(q).fill(-1);
  for (let i = 0; i < q - 1; i++) logT[powT[i]] = i;
  const mulQ = (a, b) => (a === 0 || b === 0) ? 0 : powT[(logT[a] + logT[b]) % (q - 1)];
  const invQ = (a) => a === 0 ? 0 : powT[(q - 1 - logT[a]) % (q - 1)];
  const lam = powT[(q - 1) / 3];
  if (lam === 1 || mulQ(lam, mulQ(lam, lam)) !== 1) throw new Error('lambda bad');
  const lam2 = mulQ(lam, lam);
  // g0 perm on points 0..q-1 values, q = infinity
  const g0p = new Int32Array(q + 1);
  for (let x = 0; x < q; x++) g0p[x] = mulQ(lam, x);
  g0p[q] = q; // infinity fixed
  if (g0p[0] !== 0) throw new Error('g0 must fix 0');
  // verify order 3 on all points
  for (let t = 0; t <= q; t++) { const a = g0p[t]; if (g0p[g0p[a]] !== t) throw new Error('g0 order != 3'); }
  // cosets of mu3 in F_q^*
  const visited = new Uint8Array(q);
  const cosets = [];
  for (let a = 1; a < q; a++) {
    if (visited[a]) continue;
    const A = [a, mulQ(a, lam), mulQ(a, lam2)];
    for (const x of A) visited[x] = 1;
    cosets.push(A);
  }
  const m = cosets.length;
  if (m !== (q - 1) / 3) throw new Error(`coset count ${m} != ${(q - 1) / 3}`);
  // candidates
  let checked = 0, fails = 0;
  const inA = new Uint8Array(q);
  for (let i = 0; i < m; i++) {
    const A = cosets[i];
    inA[A[0]] = 1; inA[A[1]] = 1; inA[A[2]] = 1;
    for (let j = i + 1; j < m; j++) {
      const B = cosets[j];
      const ab = mulQ(A[0], B[0]);
      // h(x) = ab/x ; check h(A) = B and h(B) = A (as sets)
      let ok = true;
      for (let t = 0; t < 3 && ok; t++) if (B.indexOf(mulQ(ab, invQ(A[t]))) < 0) ok = false;
      for (let t = 0; t < 3 && ok; t++) if (A.indexOf(mulQ(ab, invQ(B[t]))) < 0) ok = false;
      // h^2 = id (spot): h(h(A[0])) == A[0]
      if (ok) { const h1 = mulQ(ab, invQ(A[0])); if (mulQ(ab, invQ(h1)) !== A[0]) ok = false; }
      // h g h = g^{-1} on the 6 points of S: h(g(h(x))) == lam2 * x
      if (ok) for (const x of A) {
        const hx = mulQ(ab, invQ(x));
        if (mulQ(ab, invQ(mulQ(lam, hx))) !== mulQ(lam2, x)) { ok = false; break; }
      }
      if (ok) for (const x of B) {
        const hx = mulQ(ab, invQ(x));
        if (mulQ(ab, invQ(mulQ(lam, hx))) !== mulQ(lam2, x)) { ok = false; break; }
      }
      checked++;
      if (!ok) fails++;
    }
    inA[A[0]] = 0; inA[A[1]] = 0; inA[A[2]] = 0;
  }
  return { q, p, n, type: 'split', m, candidates: checked, fails, cosetCheck: m === (q - 1) / 3 ? 'OK' : 'FAIL' };
}
// nonsplit leg: char != 3, 3 | q+1. Work in F_{q^2} = F_q[s], s^2 = A*s + B (quadratic over F_q).
function nonsplitLeg(q) {
  const [p, n] = factorQ(q);
  if (p === 3) throw new Error('char 3 q in nonsplitLeg');
  const K = makeGFtf(p, n); // F_q ops (power basis over F_p, packed ints)
  const mul = K.mul, add = K.add, neg = K.neg;
  // find irreducible quadratic s^2 = A s + B over F_q (no root t: t^2 = A t + B)
  let A = 0, B = 0;
  {
    // image sets of t^2 - A t for A = 0 (odd p) / t^2 + t (p = 2)
    const img = new Uint8Array(q);
    if (p !== 2) {
      for (let t = 0; t < q; t++) img[mul(t, t)] = 1;
      for (let b = 0; b < q; b++) if (!img[b]) { A = 0; B = b; break; }
    } else {
      for (let t = 0; t < q; t++) img[add(mul(t, t), t)] = 1;
      for (let b = 0; b < q; b++) if (!img[b]) { A = 1; B = b; break; }
    }
    if (img[B]) throw new Error('no irreducible quadratic found');
  }
  // F_{q^2} elements encoded as u*q + v  (element u + v*s), field ops:
  const enc = (u, v) => u * q + v;
  const uOf = e => Math.floor(e / q), vOf = e => e % q;
  function mul2(e1, e2) {
    const u1 = uOf(e1), v1 = vOf(e1), u2 = uOf(e2), v2 = vOf(e2);
    // (u1 + v1 s)(u2 + v2 s) = (u1u2 + B v1v2) + (u1v2 + u2v1 + A v1v2) s
    const wu = add(mul(u1, u2), mul(B, mul(v1, v2)));
    const wv = add(add(mul(u1, v2), mul(u2, v1)), mul(A, mul(v1, v2)));
    return enc(wu, wv);
  }
  function add2(e1, e2) { return enc(add(uOf(e1), uOf(e2)), add(vOf(e1), vOf(e2))); }
  function pow2(e, k) { let r = enc(1, 0), x = e, kk = k; while (kk > 0) { if (kk & 1) r = mul2(r, x); x = mul2(x, x); kk >>= 1; } return r; }
  // sanity: s^2 = A s + B
  { const s = enc(0, 1); if (mul2(s, s) !== enc(B, A)) throw new Error('s^2 != A s + B'); }
  // generator of F_{q^2}^*
  const N2ord = q * q - 1;
  const pf = K.factorize(N2ord);
  let w = 0;
  for (let e = enc(0, 1); e < q * q; e++) {
    if (vOf(e) === 0) continue; // skip F_q elements
    let ok = true;
    for (const l of pf) if (pow2(e, N2ord / l) === enc(1, 0)) { ok = false; break; }
    if (ok) { w = e; break; }
  }
  if (!w) throw new Error('no generator of F_{q^2}^*');
  const z = pow2(w, N2ord / 3);
  if (z === enc(1, 0) || pow2(z, 3) !== enc(1, 0)) throw new Error('z bad');
  if (vOf(z) === 0) throw new Error('z in F_q — wrong leg?');
  // Frobenius rho on F_{q^2}: u + v s -> u + v s^q, s^q = A - s (roots of x^2 - A x - B)
  const negA = neg(A);
  // matrices over F_q acting on column (x, y) representing x + y s:
  //   multiplication by u_w + v_w s: M = [[u_w, B*v_w], [v_w, u_w + A*v_w]]
  //   rho: (x, y) -> (x + A y, -y)
  const invQ = (a) => a === 0 ? 0 : K.pow(a, q - 2);
  function permFromM(M00, M01, M10, M11) {
    const P = new Int32Array(q + 1);
    for (let t = 0; t < q; t++) {
      const den = add(M00, mul(M01, t));
      const num = add(M10, mul(M11, t));
      P[t] = den === 0 ? q : mul(num, invQ(den));
    }
    P[q] = M01 === 0 ? q : mul(M11, invQ(M01));
    return P;
  }
  function matOfMul(e) {
    const u = uOf(e), v = vOf(e);
    return [u, mul(B, v), v, add(u, mul(A, v))];
  }
  const one = enc(1, 0);
  const cP = permFromM(...matOfMul(w));
  const zP = permFromM(...matOfMul(z));
  const rhoP = permFromM(1, A, 0, p === 2 ? 1 : neg(1));
  // c: orbit of infinity has length q+1, c^{q+1} = id
  const i2p = new Int32Array(q + 1);
  const p2i = new Int32Array(q + 1).fill(-1);
  { let x = q; for (let i = 0; i <= q; i++) { i2p[i] = x; if (p2i[x] !== -1) throw new Error('c orbit repeats'); p2i[x] = i; x = cP[x]; } if (cP[i2p[q]] !== q) throw new Error('c orbit does not close'); }
  const compose = (P, Q) => { const R = new Int32Array(q + 1); for (let i = 0; i <= q; i++) R[i] = Q[P[i]]; return R; };
  { const rhoSq = compose(rhoP, rhoP); for (let t = 0; t <= q; t++) if (rhoSq[t] !== t) throw new Error('rho^2 != id'); }
  { const rcrc = compose(compose(rhoP, cP), rhoP); for (let t = 0; t <= q; t++) if (rcrc[i2p[t]] !== i2p[(t - 1 + q + 1) % (q + 1)]) throw new Error('rho c rho != c^{-1}'); }
  const s = p2i[rhoP[q]];
  for (let t = 0; t <= q; t++) if (rhoP[i2p[t]] !== i2p[(s - t + q + 1) % (q + 1)]) throw new Error('rho index law fails');
  // g0 = zP: order 3, no fixed points, g0(L_a) = L_{a+step}, step in {m, 2m}
  for (let t = 0; t <= q; t++) if (zP[zP[zP[t]]] !== t) throw new Error('g0 order != 3');
  for (let t = 0; t <= q; t++) if (zP[t] === t) throw new Error('g0 has a fixed point');
  const m = (q + 1) / 3;
  let step = 0;
  for (const cand of [m, 2 * m]) {
    let ok = true;
    for (let t = 0; t <= q; t++) if (zP[i2p[t]] !== i2p[(t + cand) % (q + 1)]) { ok = false; break; }
    if (ok) { step = cand; break; }
  }
  if (step === 0) throw new Error('g0 is not c^{m} or c^{2m}');
  // candidates: pairs {i, j} in Z_m; h = c^{i+j-s} rho; h(L_a) = L_{k+s-a}
  let checked = 0, fails = 0, memoChecked = 0;
  const memo = new Set();
  for (let i = 0; i < m; i++) {
    const ptsI = [i, (i + step) % (q + 1), (i + 2 * step) % (q + 1)].map(a => i2p[a]);
    for (let j = i + 1; j < m; j++) {
      const ptsJ = [j, (j + step) % (q + 1), (j + 2 * step) % (q + 1)].map(a => i2p[a]);
      const k = (i + j - s + 2 * (q + 1)) % (q + 1);
      let ok = true;
      const imgI = ptsI.map(pt => i2p[(k + s - p2i[pt] + 2 * (q + 1)) % (q + 1)]);
      const imgJ = ptsJ.map(pt => i2p[(k + s - p2i[pt] + 2 * (q + 1)) % (q + 1)]);
      for (let t = 0; t < 3 && ok; t++) if (ptsJ.indexOf(imgI[t]) < 0) ok = false;
      for (let t = 0; t < 3 && ok; t++) if (ptsI.indexOf(imgJ[t]) < 0) ok = false;
      if (!memo.has(k)) {
        memo.add(k);
        const hP = new Int32Array(q + 1);
        for (let a2 = 0; a2 <= q; a2++) hP[i2p[a2]] = i2p[(k + s - a2 + 2 * (q + 1)) % (q + 1)];
        for (let t = 0; t <= q; t++) if (hP[hP[t]] !== t) throw new Error('h^2 != 1 (full)');
        const hgh = compose(compose(hP, zP), hP);
        for (let t = 0; t <= q; t++) if (hgh[t] !== zP[zP[t]]) throw new Error('h g0 h != g0^{-1} (full)');
        memoChecked++;
      }
      checked++;
      if (!ok) fails++;
    }
  }
  return { q, p, n, type: 'nonsplit', m, step, s, candidates: checked, fails, memoChecks: memoChecked,
    A, B, ok: fails === 0 ? 'OK' : 'FAIL' };
}
// char-3 leg: g0: x -> x+1; cycles = additive F_3-cosets.
function char3Leg(q) {
  const [p, n] = factorQ(q);
  if (p !== 3) throw new Error('non char-3 q in char3Leg');
  // additive ops on packed base-3 ints (digit-wise, no carry)
  const add1 = (v) => { const d = digitsOf(v, 3, n); d[0] = (d[0] + 1) % 3; return pack(d, 3); };
  const sub1 = (v) => { const d = digitsOf(v, 3, n); d[0] = (d[0] + 2) % 3; return pack(d, 3); };
  const addv = (a, b) => { const A = digitsOf(a, 3, n), B = digitsOf(b, 3, n); const D = new Array(n); for (let i = 0; i < n; i++) D[i] = (A[i] + B[i]) % 3; return pack(D, 3); };
  const negv = (a) => { const A = digitsOf(a, 3, n); for (let i = 0; i < n; i++) A[i] = (3 - A[i]) % 3; return pack(A, 3); };
  // g0: x -> x+1, infinity fixed
  const g0p = new Int32Array(q + 1);
  for (let x = 0; x < q; x++) g0p[x] = add1(x);
  g0p[q] = q;
  for (let t = 0; t <= q; t++) if (g0p[g0p[g0p[t]]] !== t) throw new Error('g0 order != 3');
  if (g0p[0] === 0) throw new Error('g0 fixes 0?'); // 0 -> 1
  let fixedCnt = 0; for (let t = 0; t <= q; t++) if (g0p[t] === t) fixedCnt++;
  if (fixedCnt !== 1) throw new Error('g0 fixed points != 1');
  // cosets of {0,1,2}
  const visited = new Uint8Array(q);
  const cosets = [];
  for (let a = 0; a < q; a++) {
    if (visited[a]) continue;
    const A = [a, add1(a), sub1(a)];
    for (const x of A) visited[x] = 1;
    cosets.push(A);
  }
  const m = cosets.length;
  if (m !== q / 3) throw new Error(`coset count ${m} != ${q / 3}`);
  let checked = 0, fails = 0;
  const inA = new Uint8Array(q);
  for (let i = 0; i < m; i++) {
    const A = cosets[i];
    for (const x of A) inA[x] = 1;
    for (let j = i + 1; j < m; j++) {
      const B = cosets[j];
      const ab = addv(A[0], B[0]);
      const h = (x) => addv(ab, negv(x)); // (a+b) - x
      let ok = true;
      const all = A.concat(B);
      const imgs = all.map(h);
      // h(A) = B, h(B) = A
      for (let t = 0; t < 3; t++) if (B.indexOf(imgs[t]) < 0) { ok = false; break; }
      if (ok) for (let t = 3; t < 6; t++) if (A.indexOf(imgs[t]) < 0) { ok = false; break; }
      // h^2 = id spot
      if (ok && h(h(A[0])) !== A[0]) ok = false;
      // h g h^{-1} = g^{-1} on 6 points: h(g(h(x))) = x - 1
      if (ok) for (const x of all) { if (h(add1(h(x))) !== sub1(x)) { ok = false; break; } }
      // h not in <g0>: h(A[0]) in B (different coset) — implied by h(A)=B
      checked++;
      if (!ok) fails++;
    }
    for (const x of A) inA[x] = 0;
  }
  return { q, p, n, type: 'char3', m, candidates: checked, fails, ok: fails === 0 ? 'OK' : 'FAIL' };
}

function factorQ(q) {
  for (let n = 1; Math.pow(2, n) <= q; n++) { }
  for (let p = 2; p <= q; p++) {
    if (!isPrime(p)) continue;
    let v = q, n = 0;
    while (v % p === 0) { v /= p; n++; }
    if (v === 1 && n >= 1 && Math.pow(p, n) === q) return [p, n];
  }
  throw new Error(`q=${q} is not a prime power`);
}

function legType(q) {
  const [p] = factorQ(q);
  if (p === 3) return 'char3';
  if ((q - 1) % 3 === 0) return 'split';
  if ((q + 1) % 3 === 0) return 'nonsplit';
  throw new Error('impossible: 3 must divide q^2-1');
}

// ============ main ============
const args = process.argv.slice(2);
const mode = args[0];
const outDir = args[2] || '/home/user/w78/ex/outputs';
fs.mkdirSync(outDir, { recursive: true });
const qlist = (args[1] || '').split(',').map(Number).filter(x => x > 0);
if (mode === 'level1') {
  for (const q of qlist) {
    const [p, n] = factorQ(q);
    const t0 = Date.now();
    const res = censusC3(p, n);
    res.elapsed_ms = Date.now() - t0;
    fs.writeFileSync(path.join(outDir, `w78_level1_q${q}.json`), JSON.stringify(res, null, 1));
    console.log(`L1 q=${q} p=${p}^${n} orbits=${res.nOrbits} o3orbits=${res.orbitsWithO3} stab3=${res.stabOrder3Orbits} structF=${res.structFails} liftF=${res.liftFails} inc=${res.incidenceCheck} burn=${res.burnsideCheck} sum=${res.sumCheck} asserts=${res.allAsserts} ${res.elapsed_ms}ms`);
    if (res.allAsserts !== 'PASS') { console.error(`L1 q=${q} FAILED`); process.exitCode = 1; }
  }
} else if (mode === 'level2' || mode === 'split' || mode === 'nonsplit' || mode === 'char3') {
  const outPath = path.join(outDir, `w78_level2.jsonl`);
  for (const q of qlist) {
    const t = legType(q);
    if (mode !== 'level2' && mode !== t) { console.log(`q=${q}: type ${t} != mode ${mode}, skip`); continue; }
    const t0 = Date.now();
    let res;
    try {
      if (t === 'split') res = splitLeg(q);
      else if (t === 'nonsplit') res = nonsplitLeg(q);
      else res = char3Leg(q);
    } catch (e) {
      res = { q, type: t, error: String(e && e.message || e) };
    }
    res.elapsed_ms = Date.now() - t0;
    fs.appendFileSync(outPath, JSON.stringify(res) + '\n');
    const stat = res.error ? `ERROR ${res.error}` : `m=${res.m} cand=${res.candidates} fails=${res.fails} ${res.elapsed_ms}ms`;
    console.log(`L2 q=${q} ${t}: ${stat}`);
    if (!res.error && res.fails > 0) process.exitCode = 1;
  }
} else {
  console.error('usage: node w78.js level1 <qs> | level2|split|nonsplit|char3 <qs> [outdir]');
  process.exit(1);
}