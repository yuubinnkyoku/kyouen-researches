// k63class.js - q0=6 k=3 M-form classification (K63-ITYPE-PARITY + K63-K3-CLASS) + K63-XMOD3 shape lemma
// Lane: K63 EQ-LOW fastlane (after K3332 goodness, K3333 P56-DEATH, K3335 R-PQ2-DX3-DEATH, K3337 K63-I-EULER).
// Target: close K3332's OPEN "I-type-containing k=3 M-form classification".
//
// Theory (universal, hand-proved in README):
//   For M odd, 3 not dividing M, all prime factors = 1 mod 4, M = 1 mod 3 (=> sum of I-type exponents even):
//   goodness of a conjugate pair {w, w-bar} depends ONLY on A_I mod 2, where A_I = sum of I-type
//   pi-exponents taken on the "pi side" in the split w = prod pi^a * pi-bar^(e-a).
//     good(a) <=> A_I = gamma (mod 2),   gamma = F xor (C/2 mod 2),
//     F = sum_p e_p * [Re(pi_p) even] (mod 2)                      (split-independent)
//     C = sum_R 2*e_p*[pi_p = +-i mod 3] + sum_I e_p*ell(pi_p) (mod 4)   (ell = dlog in GF(9)*)
//   Counting (sq = [all e even], A = prod_R(e+1), I0 = prod_I(e+1), E_I = sum_I e):
//     Case 0 (no I prime):    k(gamma=0) = (A - sq)/2, k(gamma=1) = 0
//     Case 1 (some I e odd):  k = A*I0/4  (gamma-independent; sum_I e even => >=2 odd I exponents => 4 | A*I0)
//     Case 2 (all I e even):  k(g) = (A*D_g - sq*[E_I/2 = g mod 2]) / 2,  D_0 = (I0+1)/2, D_1 = (I0-1)/2
//   K63-K3-CLASS: k=3 <=> (pattern, gamma) in the 17-entry table, of which 3 are void by gamma-forcing
//   K63-XMOD3 (universal): every class point has A = a0 mod 18 (a0 = unique odd root of a0^2=M mod 9 with
//     a0 = kx mod 3), so x = (A+w0x)/6 = const mod 3 across the whole class; k=3 => X = 0 mod 3, Dx = 0 mod 3.
//   => 14 realized forms (3 R-type + 11 I-type-containing).
//
// Modes:
//   control                      known examples (K3332 mixed forms, 12325 kernel shape, w0x-independence)
//   patterns                     exhaustive pattern-level enumeration (prod(e+1) <= 64): all k3 (pattern,gamma)
//   scan1 PMAX EMAX              single prime p <= PMAX (1 mod 4), e in 1..EMAX: k_direct vs k_theory
//   scan2                        two primes (RR/RI/II), e in 1..8: k_direct vs k_theory + k3-form check
//   scan3                        3-4 primes, patterns {111},{112},{122},{1111}: k_direct vs k_theory + k3 check
//   dx3                         shape scan over the 14 classified k=3 forms: Dx tally + all Dx=3 dumps + kernel watch
//   xmod3                       K63-XMOD3 closed-form check: x mod 3 constant per class = ((a0+w0x)/6) mod 3, Dx,X = 0 mod 3 for k=3
//   parity                      K63-ITYPE-PARITY per-split check: pair good iff A_I(f) = gamma (mod 2), vs ground-truth point count
// Node.js stdlib only. Deterministic. M guard 2^50 (coordinate products stay < 2^53).
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, '..', 'outputs');
const MGUARD = Math.pow(2, 50);

const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];

function isPrime(n) { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }

// canonical rep p = a^2 + b^2, a,b >= 1 (same convention as k63pq2.js repOf)
function repOf(p) {
  for (let a = 1; a * a < p; a++) {
    const b2 = p - a * a, b = Math.sqrt(b2);
    if (Number.isInteger(b) && b > 0) return [a, b];
  }
  throw new Error('no rep ' + p);
}

// discrete log in GF(9)* = Z[i]/(3), generator g = 1+i (order 8):
//   1->0, 1+i->1, -i->2, 1-i->3, -1->4, -1-i->5, i->6, -1+i->7
// conj(g^k) = g^(3k mod 8). u(w) = [w = +-i mod 3] = [ell = 2 mod 4].
const DLOG = { '1,0': 0, '1,1': 1, '0,2': 2, '1,2': 3, '2,0': 4, '2,2': 5, '0,1': 6, '2,1': 7 };
function dlog(pi) {
  const a = ((pi[0] % 3) + 3) % 3, b = ((pi[1] % 3) + 3) % 3;
  const l = DLOG[a + ',' + b];
  if (l === undefined) throw new Error('dlog of ' + pi);
  return l;
}

function pf(p, e) {
  const pi = repOf(p);
  if (p % 4 !== 1) throw new Error('non-split prime ' + p);
  return { p, e, type: (p % 12 === 1 ? 'R' : 'I'), pi, ell: dlog(pi), fval: pi[0] % 2 === 0 ? 1 : 0 };
}
function factorize(M) {
  const fact = [];
  let m = M;
  for (let p = 5; p * p <= m; p += 2) {
    if (m % p === 0) { let e = 0; while (m % p === 0) { m /= p; e++; } fact.push(pf(p, e)); }
  }
  if (m > 1) fact.push(pf(m, 1));
  return fact;
}

// ---- theory ----
function theoryInfo(fact) {
  let F = 0, C = 0, E_I = 0, A = 1, I0 = 1, sq = 1, someIodd = false, hasI = false;
  for (const q of fact) {
    F = (F + q.e * q.fval) % 2;
    if (q.type === 'R') { if (q.ell % 4 === 2) C = (C + 2 * q.e) % 4; A *= (q.e + 1); }
    else { C = (C + q.ell * q.e) % 4; E_I += q.e; I0 *= (q.e + 1); if (q.e % 2 === 1) someIodd = true; hasI = true; }
    if (q.e % 2 === 1) sq = 0;
  }
  if (E_I % 2 === 1) {
    // M = 2 (mod 3): every split is D-type mod 3 (Re,Im both nonzero mod 3), so no split can
    // satisfy the class-point congruences (one coordinate must be 0 mod 6). All pairs bad: k=0.
    return { k: 0, gamma: -1, kase: -1, F, C, E_I, A, I0, sq };
  }
  if (C % 2 !== 0) throw new Error('C odd (sum_I e must be even)');
  const gamma = F ^ ((C / 2) % 2);
  let k, kase;
  if (!hasI) { kase = 0; k = gamma === 0 ? (A - sq) / 2 : 0; }
  else if (someIodd) { kase = 1; k = A * I0 / 4; }
  else {
    kase = 2;
    const Dg = gamma === 0 ? (I0 + 1) / 2 : (I0 - 1) / 2;
    const sqg = sq * (((Math.floor(E_I / 2)) % 2) === gamma % 2 ? 1 : 0);
    k = (A * Dg - sqg) / 2;
  }
  if (!Number.isInteger(k)) throw new Error('non-integer k');
  return { k, gamma, kase, F, C, E_I, A, I0, sq };
}

// pattern-level counting: k for BOTH gammas given only (type, e) multiset. Returns null if sum_I e odd.
function patternK(types, exps) {
  const E_I = types.reduce((a, t, i) => a + (t === 'I' ? exps[i] : 0), 0);
  if (E_I % 2 !== 0) return null;
  const A = types.reduce((a, t, i) => a * (t === 'R' ? exps[i] + 1 : 1), 1);
  const I0 = types.reduce((a, t, i) => a * (t === 'I' ? exps[i] + 1 : 1), 1);
  const sq = exps.every(e => e % 2 === 0) ? 1 : 0;
  const someIodd = types.some((t, i) => t === 'I' && exps[i] % 2 === 1);
  const hasI = types.includes('I');
  if (!hasI) return { k0: (A - sq) / 2, k1: 0 };
  if (someIodd) { if ((A * I0) % 4 !== 0) return null; return { k0: A * I0 / 4, k1: A * I0 / 4 }; }
  const sq0 = sq * ((Math.floor(E_I / 2)) % 2 === 0 ? 1 : 0);
  const sq1 = sq * ((Math.floor(E_I / 2)) % 2 === 1 ? 1 : 0);
  const r0 = (A * (I0 + 1) / 2 - sq0) / 2, r1 = (A * (I0 - 1) / 2 - sq1) / 2;
  if (!Number.isInteger(r0) || !Number.isInteger(r1)) throw new Error('non-integer pattern k ' + types + exps);
  return { k0: r0, k1: r1 };
}

// ---- direct enumeration (ground truth; same structure as k63pq2.js control mode) ----
function classPointsRaw(fact, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  const t = fact.length, f = new Array(t).fill(0);
  for (;;) {
    let w = [1, 0];
    for (let i = 0; i < t; i++) {
      const pi = fact[i].pi, pib = [pi[0], -pi[1]];
      for (let k = 0; k < f[i]; k++) w = gmul(w, pi);
      for (let k = 0; k < fact[i].e - f[i]; k++) w = gmul(w, pib);
    }
    for (const base of [w, [w[0], -w[1]]]) {
      let z = base;
      for (let u = 0; u < 4; u++) {
        const A = z[0], S = z[1];
        if (S > 0 && S % q0 === 0 && ((A % q0) + q0) % q0 === kx) {
          const key = A + ',' + S;
          if (!seen.has(key)) { seen.add(key); pts.push([(A + w0x) / q0, S / q0, A, S]); }
        }
        z = [-z[1], z[0]];
      }
    }
    let i = t - 1; while (i >= 0 && f[i] === fact[i].e) i--;
    if (i < 0) break; f[i]++; for (let j = i + 1; j < t; j++) f[j] = 0;
  }
  pts.sort((a, b) => a[0] - b[0]);
  return pts;
}
function kDirect(fact, w0x) { return classPointsRaw(fact, 6, w0x || 1).length; }

// shape analysis (same as k63pq2.js analyze)
function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const bb = xs.map((x, i) => x + ys[i]);
  const aa = xs.map((x, i) => x - ys[i]);
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi], pi, qi };
}

// ---- K63-K3-CLASS table (14 realized forms; signature = sorted (type,e) strings, I before R) ----
// gammas = the pattern-level gamma values with k(gamma)=3 per the counting formulas.
// 'both' entries: Case-1 forms (gamma-independent) and I12 (k(0)=k(1)=3).
const K3TABLE = [
  ['R5', [0]],
  ['R6', [0]],
  ['R1|R2', [0]],
  ['I1|I5', [0, 1]],
  ['I1|I1|I2', [0, 1]],
  ['I1|I1|R2', [0, 1]],
  ['I4|R1', [0]],
  ['I6|R1', [1]],
  ['I2|R1|R2', [1]],
  ['I2|R5', [1]],
  ['I12', [0, 1]],
  ['I14', [1]],
  ['I2|R6', [1]],
  ['I2|I4', [1]],
];
// pattern-level k3 (pattern,gamma) combos INCLUDING the 3 gamma-void entries
// (k3-gamma satisfies the counting formula but is never realized by any prime instance:
//  I10 gamma forced 1, I2|R2 gamma forced 1, I4|R2 gamma forced 0)
const K3PATTERNS_VOID = [['I10', [0]], ['I2|R2', [0]], ['I4|R2', [1]]];

function signature(fact) {
  return fact.map(f => f.type + f.e).sort().join('|');
}
function classifyK3(fact, gamma) {
  const sig = signature(fact);
  for (const [s, gs] of K3TABLE) if (s === sig && gs.includes(gamma)) return true;
  return false;
}

function primesMod12(m, bound) { const out = []; for (let p = m; p <= bound; p += 12) if (isPrime(p)) out.push(p); return out; }

// ---- K63-XMOD3: closed form for x mod 3 of class points (universal lemma) ----
// Every class point (x,y) = ((A+w0x)/q0, S/q0) with q0=6 satisfies A^2+S^2 = M, S = 0 mod 3,
// so A^2 = M mod 9; M = 1 mod 3 gives exactly two roots +-r mod 9 (distinct mod 3), and
// A = kx mod 3 picks one; A is odd (kx in {1,5}), so A mod 18 is the constant a0 below.
// Hence x mod 3 = ((a0 + w0x)/6) mod 3 is the same for ALL class points of the class
// (any k >= 1), and X = 0 mod 3, Dx = 0 mod 3 for k = 3.
function a0of(M, w0x) {
  const kx = ((6 - w0x) % 6 + 6) % 6;
  for (let a = 1; a < 18; a += 2) {
    if ((a * a) % 9 === M % 9 && a % 3 === kx % 3) return a;
  }
  throw new Error('no a0 for M=' + M + ' w0x=' + w0x);
}

// ---- K63-ITYPE-PARITY per-split criterion (Theorem A) ----
// gamma = F xor (C/2 mod 2), F = sum_p e_p*f_p mod 2 (f_p = [Re(pi_p) even]),
// C = sum_R 2*e_p*[pi_p = +-i mod 3] + sum_I e_p*ell(pi_p) mod 4 (ell = dlog, odd for I-type).
// Theorem A: pair {w, w(conj)} is good (contributes exactly one class point) iff
//   A_I(f) = sum_{I} f_p = gamma (mod 2), where f is the I-part of the exponent split.
// Rep-consistency: pi -> pi(conj) flips A_I by e_p and C/2 by e_p (ell(conj) = ell + 2 mod 4 for odd ell),
// so goodness is independent of the rep choice; f -> e-f complement flips A_I by E_I (even).
function gammaOf(fact) {
  let F = 0, C = 0;
  for (const q of fact) {
    F = (F + q.e * q.fval) % 2;
    if (q.type === 'R') { if (q.ell % 4 === 2) C = (C + 2 * q.e) % 4; }
    else C = (C + q.ell * q.e) % 4;
  }
  return { gamma: F ^ ((C / 2) % 2), F, C };
}

// ================= modes =================

function modeControl() {
  const cases = [
    { M: 25, expect: 0, note: 'I-type q^2 (K3332: k=0)' },
    { M: 625, expect: 1, note: 'I-type q^4 (K3332: k=1)' },
    { M: 15625, expect: 1, note: 'I-type q^6 (K3332: k=1)' },
    { M: 9765625, expect: 2, note: 'I-type q^10 (gamma forced 1 => k=2; void entry)' },
    { M: 244140625, expect: 3, note: 'I-type q^12 (NEW: always k=3)' },
    { M: 6103515625, expect: 3, note: 'I-type q^14 (NEW: always k=3)' },
    { M: 25 * 1369, expect: 1, note: '5^2*37^2 (K3332: k=1)' },
    { M: 625 * 1369, expect: 4, note: '5^4*37^2 (K3332: k=4)' },
    { M: 25 * 289 * 1369, expect: 7, note: '5^2*17^2*37^2 (K3332: k=7)' },
    { M: 125 * 4913, expect: 4, note: '5^3*17^3 (K3332: k=4)' },
    { M: 116365, expect: 3, note: '5*17*37^2 (K3332: k=3, I-containing example)' },
    { M: 12325, expect: 3, note: '5^2*17*29 kernel (-4,3,0)' },
    { M: 371293, expect: 0, note: '13^5 R p^5, eps(13)=1 => k=0 (K63-FORM)' },
    { M: 69343957, expect: 3, note: '37^5 R p^5, eps(37)=0 => k=3 (K63-FORM)' },
    { M: 4826809, expect: 3, note: '13^6 R p^6 always k=3 (K3332 K63-FORM)' },
    { M: 37 * 17 * 17 * 17 * 17, expect: 3, note: '37*17^4 = R1I4 form, eps(37)=0 => k=3' },
    { M: 13 * 17 * 17 * 17 * 17, expect: 2, note: '13*17^4 = R1I4, eps(13)=1 => k=2' },
  ];
  const res = { mode: 'control', cases: [], pass: true };
  for (const c of cases) {
    const fact = factorize(c.M);
    const th = theoryInfo(fact);
    const d1 = kDirect(fact, 1), d5 = kDirect(fact, 5);
    const ok = th.k === c.expect && d1 === c.expect && d5 === c.expect && d1 === d5;
    if (!ok) res.pass = false;
    res.cases.push({ M: c.M, note: c.note, expect: c.expect, kTheory: th.k, kDirect_w0x1: d1, kDirect_w0x5: d5, gamma: th.gamma, case: th.kase, ok });
  }
  const fact = factorize(12325);
  let shapeOk = true;
  for (const w0x of [1, 5]) {
    const pts = classPointsRaw(fact, 6, w0x);
    const an = analyze(pts);
    const ok = an.X === 27 && an.T === 28 && an.Dx === 3 && an.Dy === 0 && an.z === -4;
    if (!ok) shapeOk = false;
    res['shape12325_w0x' + w0x] = { k: pts.length, X: an.X, T: an.T, Dx: an.Dx, Dy: an.Dy, z: an.z, ok };
  }
  res.pass = res.pass && shapeOk;
  return res;
}

function modePatterns() {
  // exhaustive: all multisets of (type,e) pairs, <=4 primes, e<=14, prod(e+1)<=64, sum_I e even
  const res = { mode: 'patterns', patterns: 0, k3combos: [] };
  const found = [];
  const pairs = [];
  for (const t of ['R', 'I']) for (let e = 1; e <= 14; e++) pairs.push([t, e]);
  function rec(cur, minIdx) {
    const types = cur.map(x => x[0]), exps = cur.map(x => x[1]);
    const prod = exps.reduce((a, e) => a * (e + 1), 1);
    if (cur.length > 0) {
      if (prod <= 64) {
        const kk = patternK(types, exps);
        if (kk) {
          res.patterns++;
          const sig = cur.map(x => x[0] + x[1]).sort().join('|');
          if (kk.k0 === 3) found.push(sig + ':0');
          if (kk.k1 === 3) found.push(sig + ':1');
        }
      }
    }
    if (cur.length >= 4) return;
    for (let idx = minIdx; idx < pairs.length; idx++) {
      const np = prod * (pairs[idx][1] + 1);
      if (np > 64) continue;
      rec(cur.concat([pairs[idx]]), idx);
    }
  }
  rec([], 0);
  // expected set: the 14 realized forms (gamma value(s) with k(gamma)=3 per the counting formulas)
  // + the 3 gamma-void pattern entries (k3-gamma never realized by any prime instance)
  const expSet = new Set();
  for (const [s, gs] of K3TABLE) for (const g of gs) expSet.add(s + ':' + g);
  for (const [s, gs] of K3PATTERNS_VOID) for (const g of gs) expSet.add(s + ':' + g);
  const foundSet = new Set(found);
  res.k3combos = [...foundSet].sort();
  res.expected = [...expSet].sort();
  res.missing = res.expected.filter(x => !foundSet.has(x));
  res.extra = res.k3combos.filter(x => !expSet.has(x));
  res.pass = res.missing.length === 0 && res.extra.length === 0;
  return res;
}

function modeScan1(PMAX, EMAX) {
  const res = { mode: 'scan1', PMAX, EMAX, instances: 0, skipped: 0, mismatches: [], k3: 0, k3formMismatch: 0, kTally: {} };
  for (let p = 5; p <= PMAX; p += 4) {
    if (!isPrime(p)) continue;
    for (let e = 1; e <= EMAX; e++) {
      const M = Math.pow(p, e);
      if (M > MGUARD) { res.skipped++; continue; }
      const fact = [pf(p, e)];
      const th = theoryInfo(fact);
      const d = kDirect(fact, 1);
      res.instances++;
      res.kTally[d] = (res.kTally[d] || 0) + 1;
      if (th.k !== d) res.mismatches.push({ p, e, kTheory: th.k, kDirect: d });
      const isK3 = d === 3;
      if (isK3) res.k3++;
      if (isK3 !== classifyK3(fact, th.gamma)) res.k3formMismatch++;
    }
  }
  res.pass = res.mismatches.length === 0 && res.k3formMismatch === 0;
  return res;
}

function modeScan2() {
  const R = primesMod12(1, 250), I = primesMod12(5, 250);
  const res = { mode: 'scan2', Rcount: R.length, Icount: I.length, instances: 0, skipped: 0, mismatches: [], k3: 0, k3formMismatch: 0, kTally: {} };
  function check(f1, f2) {
    const fact = [f1, f2];
    const th = theoryInfo(fact);
    const d = kDirect(fact, 1);
    res.instances++;
    res.kTally[d] = (res.kTally[d] || 0) + 1;
    if (th.k !== d) res.mismatches.push({ fact: fact.map(f => [f.p, f.e]), kTheory: th.k, kDirect: d });
    const isK3 = d === 3;
    if (isK3) res.k3++;
    if (isK3 !== classifyK3(fact, th.gamma)) res.k3formMismatch++;
  }
  for (let i = 0; i < R.length; i++) for (let j = i + 1; j < R.length; j++)
    for (let e1 = 1; e1 <= 8; e1++) for (let e2 = 1; e2 <= 8; e2++) {
      if (Math.pow(R[i], e1) * Math.pow(R[j], e2) > MGUARD) { res.skipped++; continue; }
      check(pf(R[i], e1), pf(R[j], e2));
    }
  for (const p of R) for (const q of I)
    for (let e1 = 1; e1 <= 8; e1++) for (let e2 = 1; e2 <= 8; e2++) {
      if (Math.pow(p, e1) * Math.pow(q, e2) <= MGUARD) check(pf(p, e1), pf(q, e2));
      else res.skipped++;
      if (Math.pow(q, e1) * Math.pow(p, e2) <= MGUARD) check(pf(q, e1), pf(p, e2));
      else res.skipped++;
    }
  for (let i = 0; i < I.length; i++) for (let j = i + 1; j < I.length; j++)
    for (let e1 = 1; e1 <= 8; e1++) for (let e2 = 1; e2 <= 8; e2++) {
      if (Math.pow(I[i], e1) * Math.pow(I[j], e2) > MGUARD) { res.skipped++; continue; }
      check(pf(I[i], e1), pf(I[j], e2));
    }
  res.pass = res.mismatches.length === 0 && res.k3formMismatch === 0;
  return res;
}

function modeScan3() {
  const R = primesMod12(1, 250), I = primesMod12(5, 250);
  const res = { mode: 'scan3', Rcount: R.length, Icount: I.length, instances: 0, skipped: 0, mismatches: [], k3: 0, k3formMismatch: 0 };
  const expPatterns = [[1, 1, 1], [1, 1, 2], [1, 2, 2], [1, 1, 1, 1]];
  function typeAssign(n, types) {
    if (types.length === n) return [types];
    return typeAssign(n, types.concat('R')).concat(typeAssign(n, types.concat('I')));
  }
  function perms(arr) {
    const out = [], seen = new Set();
    (function rec(cur, used) {
      if (cur.length === arr.length) { const s = JSON.stringify(cur); if (!seen.has(s)) { seen.add(s); out.push(cur); } return; }
      for (let i = 0; i < arr.length; i++) if (!used.includes(i)) rec(cur.concat(arr[i]), used.concat(i));
    })([], []);
    return out;
  }
  function primeSets(rCount, iCount) {
    const out = [];
    (function rec(cr, ci) {
      if (cr.length === rCount && ci.length === iCount) { out.push({ R: cr, I: ci }); return; }
      if (ci.length < iCount) for (const q of I) if (!ci.includes(q)) rec(cr, ci.concat(q));
      if (cr.length < rCount) for (const p of R) if (!cr.includes(p)) rec(cr.concat(p), ci);
    })([], []);
    return out;
  }
  for (const exps of expPatterns) {
    for (const types of typeAssign(exps.length, [])) {
      const rCount = types.filter(t => t === 'R').length, iCount = types.length - rCount;
      for (const ep of perms(exps)) {
        const E_I = types.reduce((a, t, i) => a + (t === 'I' ? ep[i] : 0), 0);
        if (E_I % 2 !== 0) continue;
        for (const { R: rp, I: ip } of primeSets(rCount, iCount)) {
          let ri = 0, ii = 0, M = 1;
          const fact = types.map((t, i) => {
            const pr = t === 'R' ? rp[ri++] : ip[ii++];
            M *= Math.pow(pr, ep[i]);
            return pf(pr, ep[i]);
          });
          if (M > MGUARD) { res.skipped++; continue; }
          const th = theoryInfo(fact);
          const d = kDirect(fact, 1);
          res.instances++;
          if (th.k !== d) res.mismatches.push({ fact: fact.map(f => [f.p, f.e]), kTheory: th.k, kDirect: d });
          const isK3 = d === 3;
          if (isK3) res.k3++;
          if (isK3 !== classifyK3(fact, th.gamma)) res.k3formMismatch++;
        }
      }
    }
  }
  res.pass = res.mismatches.length === 0 && res.k3formMismatch === 0;
  return res;
}

function modeDx3() {
  const R = primesMod12(1, 250), I = primesMod12(5, 250);
  const res = { mode: 'dx3', forms: {}, dx3all: [], kernelHit: 0, k3classes: 0, instances: 0, skipped: 0, kMismatch: 0 };
  function scanForm(name, build) {
    const f = { instances: 0, k3: 0, skipped: 0, dxTally: {}, dx3: 0 };
    for (const inst of build()) {
      let M = 1;
      for (const x of inst) M *= Math.pow(x.p, x.e);
      if (M > MGUARD) { f.skipped++; res.skipped++; continue; }
      const fact = inst.map(x => pf(x.p, x.e));
      const th = theoryInfo(fact);
      const d = kDirect(fact, 1);
      f.instances++; res.instances++;
      if (th.k !== d) res.kMismatch++;
      if (d !== 3) continue;
      f.k3++; res.k3classes++;
      for (const w0x of [1, 5]) {
        const pts = classPointsRaw(fact, 6, w0x);
        const an = analyze(pts);
        f.dxTally[an.Dx] = (f.dxTally[an.Dx] || 0) + 1;
        if (an.Dx === 3) {
          f.dx3++;
          res.dx3all.push({ form: name, M, w0x, z: an.z, Dy: an.Dy, X: an.X, T: an.T, fact: inst.map(x => [x.p, x.e]) });
          if (an.z === -3 && an.Dy === 0) res.kernelHit++;
        }
      }
    }
    res.forms[name] = { instances: f.instances, k3: f.k3, skipped: f.skipped, dxTally: f.dxTally, dx3: f.dx3 };
  }
  scanForm('R5', function* () { for (const p of R) yield [{ p, e: 5 }]; });
  scanForm('R6', function* () { for (const p of R) yield [{ p, e: 6 }]; });
  scanForm('R1R2', function* () { for (const p of R) for (const q of R) if (p !== q) yield [{ p, e: 1 }, { p: q, e: 2 }]; });
  scanForm('I1I5', function* () { for (const q1 of I) for (const q2 of I) if (q1 !== q2) yield [{ p: q1, e: 1 }, { p: q2, e: 5 }]; });
  scanForm('I1I1I2', function* () { for (const q of I) for (let i = 0; i < I.length; i++) for (let j = i + 1; j < I.length; j++) if (q !== I[i] && q !== I[j]) yield [{ p: I[i], e: 1 }, { p: I[j], e: 1 }, { p: q, e: 2 }]; });
  scanForm('R2I1I1', function* () { for (const p of R) for (let i = 0; i < I.length; i++) for (let j = i + 1; j < I.length; j++) yield [{ p, e: 2 }, { p: I[i], e: 1 }, { p: I[j], e: 1 }]; });
  scanForm('R1I4', function* () { for (const p of R) for (const q of I) yield [{ p, e: 1 }, { p: q, e: 4 }]; });
  scanForm('R1I6', function* () { for (const p of R) for (const q of I) yield [{ p, e: 1 }, { p: q, e: 6 }]; });
  scanForm('R1R2I2', function* () { for (const p1 of R) for (const p2 of R) for (const q of I) if (p1 !== p2) yield [{ p: p1, e: 1 }, { p: p2, e: 2 }, { p: q, e: 2 }]; });
  scanForm('R5I2', function* () { for (const p of R) for (const q of I) yield [{ p, e: 5 }, { p: q, e: 2 }]; });
  scanForm('I12', function* () { for (const q of I) yield [{ p: q, e: 12 }]; });
  scanForm('I14', function* () { for (const q of I) yield [{ p: q, e: 14 }]; });
  scanForm('R6I2', function* () { for (const p of R) for (const q of I) yield [{ p, e: 6 }, { p: q, e: 2 }]; });
  scanForm('I2I4', function* () { for (const q1 of I) for (const q2 of I) if (q1 !== q2) yield [{ p: q1, e: 2 }, { p: q2, e: 4 }]; });
  res.dx3summary = {};
  for (const r of res.dx3all) {
    const key = r.form + ':z=' + r.z + ',Dy=' + r.Dy;
    res.dx3summary[key] = (res.dx3summary[key] || 0) + 1;
  }
  res.pass = res.kMismatch === 0;
  return res;
}

function modeXmod3() {
  const R = primesMod12(1, 250), I = primesMod12(5, 250);
  const res = { mode: 'xmod3', classes: 0, kTally: {}, constFail: 0, formulaFail: 0, dx3Fail: 0, k3checked: 0, skipped: 0 };
  function chk(inst) {
    let M = 1;
    for (const x of inst) M *= Math.pow(x.p, x.e);
    if (M > MGUARD) { res.skipped++; return; }
    const fact = inst.map(x => pf(x.p, x.e));
    if (theoryInfo(fact).kase === -1) return; // M = 2 mod 3: no class points
    for (const w0x of [1, 5]) {
      const pts = classPointsRaw(fact, 6, w0x);
      if (pts.length === 0) continue;
      res.classes++;
      res.kTally[pts.length] = (res.kTally[pts.length] || 0) + 1;
      const mods = pts.map(p => ((p[0] % 3) + 3) % 3);
      if (new Set(mods).size !== 1) res.constFail++;
      const a0 = a0of(M, w0x);
      const xp = ((a0 + w0x) / 6) % 3;
      if (mods.some(m => m !== xp)) res.formulaFail++;
      if (pts.length === 3) {
        res.k3checked++;
        const an = analyze(pts);
        if (an.Dx % 3 !== 0 || an.X % 3 !== 0) res.dx3Fail++;
      }
    }
  }
  for (const p of R) for (let e = 1; e <= 8; e++) chk([{ p, e }]);
  for (const q of I) for (let e = 1; e <= 8; e++) chk([{ p: q, e }]);
  for (const p1 of R) for (const p2 of R) if (p1 !== p2) for (let e1 = 1; e1 <= 4; e1++) for (let e2 = 1; e2 <= 4; e2++) chk([{ p: p1, e: e1 }, { p: p2, e: e2 }]);
  for (const q of I) for (const p of R) for (let e1 = 1; e1 <= 4; e1++) for (let e2 = 1; e2 <= 4; e2++) chk([{ p: q, e: e1 }, { p, e: e2 }]);
  for (const q1 of I) for (const q2 of I) if (q1 !== q2) for (let e1 = 1; e1 <= 4; e1++) for (let e2 = 1; e2 <= 4; e2++) chk([{ p: q1, e: e1 }, { p: q2, e: e2 }]);
  res.pass = res.constFail === 0 && res.formulaFail === 0 && res.dx3Fail === 0;
  return res;
}

function modeParity() {
  // per-split verification of Theorem A against the ground-truth point count per pair.
  const R = primesMod12(1, 250), I = primesMod12(5, 250);
  const res = { mode: "parity", instances: 0, splits: 0, pairs: 0, middles: 0, goodPairs: 0, criterionFail: 0, pointCountFail: 0, kFail: 0, skipped: 0 };
  function chk(inst) {
    let M = 1;
    for (const x of inst) M *= Math.pow(x.p, x.e);
    if (M > MGUARD) { res.skipped++; return; }
    const fact = inst.map(x => pf(x.p, x.e));
    const th = theoryInfo(fact);
    if (th.kase === -1) return; // M = 2 mod 3: all splits D-type, k = 0 (no class points)
    const { gamma } = gammaOf(fact);
    let good = 0, seen = 0;
    const t = fact.length, f = new Array(t).fill(0);
    for (;;) {
      // split f vs complement e-f: -1 = low (pair processed once), 0 = self-conjugate middle tuple, +1 = high
      let cmp = 0;
      for (let i = 0; i < t; i++) {
        const a = f[i], b = fact[i].e - f[i];
        if (a !== b) { cmp = a < b ? -1 : 1; break; }
      }
      if (cmp <= 0) {
        let w = [1, 0];
        for (let i = 0; i < t; i++) {
          const pi = fact[i].pi, pib = [pi[0], -pi[1]];
          for (let k = 0; k < f[i]; k++) w = gmul(w, pi);
          for (let k = 0; k < fact[i].e - f[i]; k++) w = gmul(w, pib);
        }
        // ground truth: count associates satisfying the class-point condition (w0x = 1, kx = 5)
        let pts = 0;
        for (const base of [w, [w[0], -w[1]]]) {
          let z = base;
          for (let u = 0; u < 4; u++) {
            const A = z[0], S = z[1];
            if (S > 0 && S % 6 === 0 && ((A % 6) + 6) % 6 === 5) pts++;
            z = [-z[1], z[0]];
          }
        }
        const A_I = fact.reduce((a, q, i) => a + (q.type === 'I' ? f[i] : 0), 0) % 2;
        const goodCrit = A_I === gamma;
        if (cmp < 0) {
          if (pts > 1) res.pointCountFail++;
          if (goodCrit !== (pts > 0)) res.criterionFail++;
          if (pts > 0) good++;
          res.pairs++;
        } else {
          // middle tuple (exists iff all e even): always good (gamma = E_I/2 mod 2 identically in
          // this regime) but yields no point (A = 0 =/= kx); K3336 sigma term.
          res.middles++;
          if (pts !== 0) res.pointCountFail++;
          if (!goodCrit) res.criterionFail++;
        }
      }
      res.splits++;
      let i = t - 1; while (i >= 0 && f[i] === fact[i].e) i--;
      if (i < 0) break; f[i]++; for (let j = i + 1; j < t; j++) f[j] = 0;
    }
    if (good !== th.k) res.kFail++;
    res.goodPairs += good;
    res.instances++;
  }
  for (const p of R) for (let e = 1; e <= 6; e++) chk([{ p, e }]);
  for (const q of I) for (let e = 2; e <= 8; e += 2) chk([{ p: q, e }]);
  for (const p of R) for (const q of I) for (let e1 = 1; e1 <= 4; e1++) for (let e2 = 2; e2 <= 4; e2 += 2) chk([{ p, e: e1 }, { p: q, e: e2 }]);
  for (const q1 of I) for (const q2 of I) if (q1 !== q2) for (let e1 = 1; e1 <= 3; e1++) for (let e2 = 1; e2 <= 3; e2++) chk([{ p: q1, e: e1 }, { p: q2, e: e2 }]);
  for (const p of R) for (const q of R) if (p !== q) for (const r of I) chk([{ p, e: 1 }, { p: q, e: 2 }, { p: r, e: 2 }]);
  for (const p of R) for (let i = 0; i < I.length; i++) for (let j = i + 1; j < I.length; j++) for (const e of [2]) chk([{ p, e }, { p: I[i], e: 1 }, { p: I[j], e: 1 }]);
  res.pass = res.criterionFail === 0 && res.pointCountFail === 0 && res.kFail === 0;
  return res;
}

function main() {
  const mode = process.argv[2] || 'control';
  const t0 = Date.now();
  let res;
  if (mode === 'control') res = modeControl();
  else if (mode === 'patterns') res = modePatterns();
  else if (mode === 'scan1') res = modeScan1(parseInt(process.argv[3] || '5000', 10), parseInt(process.argv[4] || '14', 10));
  else if (mode === 'scan2') res = modeScan2();
  else if (mode === 'scan3') res = modeScan3();
  else if (mode === 'dx3') res = modeDx3();
  else if (mode === 'xmod3') res = modeXmod3();
  else if (mode === 'parity') res = modeParity();
  else { console.error('unknown mode'); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 100) / 10;
  fs.mkdirSync(OUT, { recursive: true });
  const arg = [process.argv[3], process.argv[4]].filter(x => x !== undefined).join('-');
  const fname = `k63class-${mode}${arg ? '-' + arg : ''}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 2000 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
