'use strict';
// w87.js — k=8, k=9 subset-orbit counts of PGL(2,q) / PSL(2,q) on P^1(F_q).
//
// New results over w81-w86 (k=5,6,7): Burnside / twisted-Burnside closed forms for
// N_k^PGL, N_k^PSL, G_split(k,q) for k=8 and k=9 WITHOUT any stabilizer
// classification (the class analysis of PGL(2,q) + Fix_k combinatorics closes),
// the full-split criterion for k=9 (16 | q-1) and the no-full-split theorem for
// k=8 / all even k, plus quasipolynomial fits on primes.
//
// Modes (call run(mode, arg1, arg2)):
//   sweep <limit>        all prime powers q <= limit: integrality, non-negativity,
//                        twisted identity, full-split criteria (k=8,9)
//   direct <qmax>        all prime powers q <= qmax: full element enumeration
//                        (class-analysis-free): cycle-structure Fix_k, det-square
//                        PSL membership, exact numerator agreement
//   census <qmax>        full k-subset orbit BFS (combinadic ranking) for all
//                        prime powers q <= qmax with q+1 >= k (k=8 and 9):
//                        NPGL / NPSL / Gsplit vs closed forms
//   fits <limit>         primes q <= limit: per-residue-class degree-(k-3) rational
//                        fits for NPGL/NPSL/Gsplit + full held-out verification
//                        + minimal period detection
// All arithmetic in BigInt. No I/O; run() returns a log string.

const PHI = { 2: 1n, 3: 2n, 4: 2n, 5: 4n, 6: 2n, 7: 6n, 8: 4n, 9: 6n };

function binomB(n, r) { // n BigInt, r BigInt
  if (r < 0n || r > n) return 0n;
  if (r === 0n) return 1n;
  let num = 1n, den = 1n;
  for (let i = 0n; i < r; i++) { num *= (n - i); den *= (i + 1n); }
  return num / den;
}

// ---------------- closed forms (class analysis) ----------------
// char p, q = p^f, k >= 2. Cycle structures on P^1(F_q):
//   identity: one (q+1)-cycle
//   parabolic (q^2-1 elements): 1 fixed point + q/p cycles of length p
//   split semisimple order d (d | q-1): 2 fixed + (q-1)/d d-cycles
//   nonsplit semisimple order d (d | q+1): (q+1)/d d-cycles
// Element counts: split d=2: q(q+1)/2; d>=3: (phi(d)/2) q(q+1);
//                 ns    d=2: q(q-1)/2; d>=3: (phi(d)/2) q(q-1).
// PSL membership (q odd): unipotents always; split d iff d | (q-1)/2;
//                        ns d iff d | (q+1)/2 (w80 L1). q even: PSL = PGL.

function closedNumerators(q, k, p) {
  const Q = BigInt(q), K = BigInt(k), qm1 = Q - 1n, qp1 = Q + 1n;
  // parabolic Fix_k
  let fixPar = 0n;
  const qp = Q / BigInt(p);
  for (let b = 0n; b <= 1n; b++) {
    const rem = K - b;
    if (rem >= 0n && rem % BigInt(p) === 0n) fixPar += binomB(1n, b) * binomB(qp, rem / BigInt(p));
  }
  const fixSplit = (d) => {
    const D = BigInt(d), m = qm1 / D; let s = 0n;
    for (let b = 0n; b <= 2n; b++) {
      const rem = K - b;
      if (rem >= 0n && rem % D === 0n) s += binomB(2n, b) * binomB(m, rem / D);
    }
    return s;
  };
  const fixNs = (d) => (K % BigInt(d) === 0n) ? binomB(qp1 / BigInt(d), K / BigInt(d)) : 0n;
  const cntSplit = (d) => d === 2 ? Q * qp1 / 2n : (PHI[d] / 2n) * Q * qp1;
  const cntNs = (d) => d === 2 ? Q * qm1 / 2n : (PHI[d] / 2n) * Q * qm1;
  let pgl = binomB(qp1, K) + (Q * Q - 1n) * fixPar; // identity + parabolics
  let pslPart = pgl; // identity + all unipotents are in PSL
  for (let d = 2; d <= k; d++) {
    if ((q - 1) % d === 0) {
      const t = cntSplit(d) * fixSplit(d);
      pgl += t;
      if (q % 2 === 1) { if (((q - 1) / 2) % d === 0) pslPart += t; }
    }
    if ((q + 1) % d === 0) {
      const t = cntNs(d) * fixNs(d);
      pgl += t;
      if (q % 2 === 1) { if (((q + 1) / 2) % d === 0) pslPart += t; }
    }
  }
  if (q % 2 === 0) pslPart = pgl; // PSL = PGL
  return { pgl, pslPart };
}

function closedCounts(q, k, p) {
  const Q = BigInt(q), G = Q * Q * Q - Q;
  const { pgl, pslPart } = closedNumerators(q, k, p);
  if (pgl % G !== 0n) return { fail: 'PGL numerator not divisible', pgl, G };
  const nPGL = pgl / G;
  if (q % 2 === 0) return { nPGL, nPSL: nPGL, gsplit: 0n, pgl, pslPart, G };
  if ((2n * pslPart) % G !== 0n) return { fail: 'PSL numerator not divisible', pslPart, G };
  const nPSL = (2n * pslPart) / G;
  const tw = 2n * pslPart - pgl;
  if (tw % G !== 0n) return { fail: 'twisted numerator not divisible', tw, G };
  return { nPGL, nPSL, gsplit: tw / G, pgl, pslPart, G };
}

// ---------------- prime powers ----------------
function sieve(limit) {
  const composite = new Uint8Array(limit + 1);
  const primes = [];
  for (let i = 2; i <= limit; i++) {
    if (!composite[i]) { primes.push(i); for (let j = i * i; j <= limit; j += i) composite[j] = 1; }
  }
  return primes;
}

function primePowers(limit) {
  const primes = sieve(limit);
  const out = [];
  for (const p of primes) {
    let q = p, f = 1;
    while (q <= limit) { out.push({ q, p, f }); q *= p; f++; }
  }
  out.sort((a, b) => a.q - b.q);
  return out;
}

// ---------------- GF(p^f) arithmetic (direct mode) ----------------
// Elements are packed polynomial coefficients in base p (integer 0..q-1).
const IRRED = { '4_2': [1, 1, 1], '8_3': [1, 1, 0, 1], '9_2': [1, 0, 1], '16_4': [1, 1, 0, 0, 1], '25_2': [3, 0, 1], '27_3': [1, 2, 0, 1], '32_5': [1, 0, 1, 0, 0, 1], '49_2': [1, 0, 1], '64_6': [1, 1, 0, 0, 0, 0, 1], '81_4': [2, 1, 0, 0, 1], '121_2': [1, 0, 1], '125_3': [1, 2, 0, 1] };
// monic irreducible polys c0 + c1 x + ... + x^deg (leading 1 implied by array length):
// GF(4): x^2+x+1, GF(8): x^3+x+1, GF(9): x^2+1, GF(16): x^4+x+1, GF(25): x^2+3 (3=-2 nonsquare mod 5),
// GF(27): x^3+2x+1, GF(32): x^5+x^2+1, GF(49): x^2+1, GF(64): x^6+x+1,
// GF(81): x^4+x+2, GF(121): x^2+1 (-1=10 nonsquare mod 11), GF(125): x^3+2x+1.

function makeGF(p, f) {
  if (f === 1) {
    const powm = (b, e) => { let r = 1n; let bb = BigInt(b), ee = BigInt(e); while (ee > 0n) { if (ee & 1n) r = r * bb % BigInt(p); bb = bb * bb % BigInt(p); ee >>= 1n; } return Number(r); };
    return {
      q: p,
      add: (a, b) => (a + b) % p,
      sub: (a, b) => (a - b + p) % p,
      mul: (a, b) => (a * b) % p,
      inv: (a) => powm(a, p - 2),
      pow: powm,
    };
  }
  const q = Math.pow(p, f);
  const irr = IRRED[q + '_' + f];
  if (!irr) throw new Error('no irreducible poly registered for q=' + q);
  const dig = (x, i) => Math.floor(x / Math.pow(p, i)) % p;
  const red = (c) => { // c: array of coeff integers, reduce mod monic irr
    let a = c.slice();
    const deg = irr.length - 1;
    for (let i = a.length - 1; i >= deg; i--) {
      const t = ((a[i] % p) + p) % p; a[i] = 0;
      if (t !== 0) for (let j = 0; j < deg; j++) a[i - deg + j] = (a[i - deg + j] - t * irr[j]) % p;
    }
    let v = 0;
    for (let i = Math.min(a.length, deg) - 1; i >= 0; i--) { const t = ((a[i] % p) + p) % p; v = v * p + t; }
    return v;
  };
  const mulP = (x, y) => {
    const c = new Array(2 * f - 1).fill(0);
    for (let i = 0; i < f; i++) { const xi = dig(x, i); if (xi) for (let j = 0; j < f; j++) c[i + j] += xi * dig(y, j); }
    return red(c);
  };
  const add = (x, y) => { let v = 0, pp = 1; for (let i = 0; i < f; i++) { v += ((dig(x, i) + dig(y, i)) % p) * pp; pp *= p; } return v; };
  const sub = (x, y) => { let v = 0, pp = 1; for (let i = 0; i < f; i++) { v += ((dig(x, i) - dig(y, i) + p) % p) * pp; pp *= p; } return v; };
  // log/exp tables over a primitive element (O(1) mul/inv afterwards)
  const facs = []; let mm = q - 1; for (let d = 2; d * d <= mm; d++) if (mm % d === 0) { facs.push(d); while (mm % d === 0) mm /= d; } if (mm > 1) facs.push(mm);
  const powP = (b, e) => { let r = 1, bb = b, ee = e; while (ee > 0) { if (ee & 1) r = mulP(r, bb); bb = mulP(bb, bb); ee >>= 1; } return r; };
  let g = -1;
  outer: for (let x = 2; x < q; x++) { for (const d of facs) if (powP(x, (q - 1) / d) === 1) continue outer; g = x; break; }
  if (g < 0) throw new Error('no primitive element for q=' + q);
  const exp = new Int32Array(q - 1), log = new Int32Array(q).fill(-1);
  let v = 1;
  for (let i = 0; i < q - 1; i++) { exp[i] = v; log[v] = i; v = mulP(v, g); }
  const mul = (x, y) => (x === 0 || y === 0) ? 0 : exp[(log[x] + log[y]) % (q - 1)];
  const inv = (x) => (x === 0) ? 0 : exp[(q - 1 - log[x]) % (q - 1)];
  // fail-fast field self-test: every nonzero element must be in the log table
  for (let x = 1; x < q; x++) if (log[x] < 0 || mul(x, inv(x)) !== 1) throw new Error('GF(' + q + ') table broken at ' + x);
  const pow = (b, e) => { if (b === 0) return 0; let ee = ((e % (q - 1)) + (q - 1)) % (q - 1); return exp[(log[b] * ee) % (q - 1)]; };
  return { q, add, sub, mul, inv, pow };
}

// ---------------- direct mode: full element enumeration ----------------
// One pass over all q^3-q elements; Fix_k computed from the cycle structure
// (class-analysis-free); PSL membership by det-square. DP uses float64
// integers (exact below 2^53; asserted).
function directOne(q, ks, log) {
  let p = 0, f = 0;
  for (const b of primePowers(q)) if (b.q === q) { p = b.p; f = b.f; }
  const gf = makeGF(p, f);
  const n = q + 1; // points: 0..q-1 finite, q = infinity
  const kmax = Math.max(...ks);
  const invT = new Array(q).fill(0);
  for (let x = 1; x < q; x++) invT[x] = gf.inv(x);
  const sqSet = new Set();
  if (q % 2 === 1) { for (let x = 1; x < q; x++) sqSet.add(gf.mul(x, x)); }
  const sums = {};
  for (const k of ks) sums[k] = { fix: 0, fixPSL: 0 };
  let count = 0, pslCount = 0;
  const perm = new Int32Array(n);
  const onStack = new Uint8Array(n);
  const ways = new Float64Array(kmax + 1);

  const handle = (a, b, c, d) => {
    for (let x = 0; x < q; x++) {
      const den = gf.add(gf.mul(c, x), d);
      if (den === 0) perm[x] = q;
      else perm[x] = gf.mul(gf.add(gf.mul(a, x), b), invT[den]);
    }
    perm[q] = (c === 0) ? q : gf.mul(a, invT[c]);
    onStack.fill(0);
    ways.fill(0); ways[0] = 1;
    for (let x = 0; x < n; x++) {
      if (onStack[x]) continue;
      let len = 0, y = x;
      do { onStack[y] = 1; y = perm[y]; len++; if (len > n) throw new Error('perm not a permutation (GF broken?)'); } while (y !== x);
      for (let s = kmax; s >= len; s--) ways[s] += ways[s - len];
    }
    const det = gf.sub(gf.mul(a, d), gf.mul(b, c));
    const inP = (q % 2 === 0) ? true : sqSet.has(det);
    count++;
    if (inP) pslCount++;
    for (const k of ks) { const fv = ways[k]; sums[k].fix += fv; if (inP) sums[k].fixPSL += fv; }
  };

  for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    if (gf.sub(d, gf.mul(b, c)) !== 0) handle(1, b, c, d);
  }
  for (let c = 1; c < q; c++) for (let d = 0; d < q; d++) handle(0, 1, c, d);

  const G = BigInt(q) * BigInt(q) * BigInt(q) - BigInt(q);
  const baseIssues = [];
  if (count !== q * q * q - q) baseIssues.push('element count ' + count);
  if (q % 2 === 1 && pslCount !== (q * q * q - q) / 2) baseIssues.push('PSL element count ' + pslCount);
  let allOk = true;
  for (const k of ks) {
    const issues = baseIssues.slice();
    const s = sums[k];
    if (!Number.isInteger(s.fix) || !Number.isInteger(s.fixPSL) || Math.abs(s.fix) >= 2 ** 53 || Math.abs(s.fixPSL) >= 2 ** 53) issues.push('float64 exactness');
    const { pgl, pslPart } = closedNumerators(q, k, p);
    if (BigInt(s.fix) !== pgl) issues.push('PGL numerator ' + s.fix + ' vs ' + pgl);
    const expectPSL = (q % 2 === 0) ? pgl : pslPart;
    if (BigInt(s.fixPSL) !== expectPSL) issues.push('PSL numerator ' + s.fixPSL + ' vs ' + expectPSL);
    let dNPGL, dNPSL, dGsplit;
    if (BigInt(s.fix) % G !== 0n) issues.push('PGL sum not divisible');
    else {
      dNPGL = BigInt(s.fix) / G;
      if (q % 2 === 0) { dNPSL = dNPGL; dGsplit = 0n; }
      else {
        const twopsl = 2n * BigInt(s.fixPSL);
        if (twopsl % G !== 0n) issues.push('PSL sum not divisible');
        else {
          dNPSL = twopsl / G;
          const tw = twopsl - BigInt(s.fix);
          if (tw % G !== 0n) issues.push('twisted not divisible');
          else dGsplit = tw / G;
        }
      }
      const cc = closedCounts(q, k, p);
      if (cc.fail) issues.push('closed fail ' + cc.fail);
      else {
        if (cc.nPGL !== dNPGL) issues.push('NPGL mismatch');
        if (dNPSL !== undefined && cc.nPSL !== dNPSL) issues.push('NPSL mismatch');
        if (dGsplit !== undefined && cc.gsplit !== dGsplit) issues.push('Gsplit mismatch');
      }
    }
    if (issues.length) allOk = false;
    log.push('q=' + q + ' (p=' + p + ',f=' + f + ') k=' + k + ' elems=' + count + (q % 2 ? ' pslElems=' + pslCount : '') +
      ' NPGL=' + (dNPGL !== undefined ? dNPGL : '?') + ' NPSL=' + (dNPSL !== undefined ? dNPSL : '?') + ' Gsplit=' + (dGsplit !== undefined ? dGsplit : '?') +
      (issues.length ? ' ISSUES: ' + issues.join('; ') : ' OK'));
  }
  return allOk;
}

// ---------------- census mode: full orbit BFS ----------------
function censusOne(q, k, log) {
  let p, f;
  for (const { q: qq, p: pp, f: ff } of primePowers(q)) if (qq === q) { p = pp; f = ff; }
  const gf = makeGF(p, f);
  const n = q + 1;
  if (n < k) { log.push('q=' + q + ' k=' + k + ' skipped (n<k)'); return true; }
  if (n > 32) { log.push('q=' + q + ' k=' + k + ' SKIPPED: n=' + n + ' exceeds the 32-bit mask census (covered by direct mode)'); return true; }
  // total number of k-subsets
  let N = 1; for (let i = 0; i < k; i++) N = N * (n - i) / (i + 1);
  // combinadic tables
  const C = [];
  for (let i = 0; i <= n; i++) { C.push(new Float64Array(k + 1)); C[i][0] = 1; for (let j = 1; j <= Math.min(i, k); j++) C[i][j] = C[i - 1][j - 1] + (i - 1 >= j ? C[i - 1][j] : 0); }
  const rankOf = (mask) => {
    let r = 0, idx = 0, m = mask;
    while (m) { const b = m & -m; const pos = 31 - Math.clz32(b); idx++; r += C[pos][idx]; m ^= b; }
    return r;
  };
  const maskOf = (r0) => {
    let r = r0, mask = 0;
    for (let i = k; i >= 1; i--) {
      let a = n - 1;
      while (C[a][i] > r) a--;
      r -= C[a][i]; mask |= (1 << a);
    }
    return mask;
  };
  // primitive element of GF(q)^*
  let g = 1;
  if (q > 3) {
    const facs = []; let m = q - 1; for (let d = 2; d * d <= m; d++) if (m % d === 0) { facs.push(d); while (m % d === 0) m /= d; } if (m > 1) facs.push(m);
    outer: for (let x = 2; x < q; x++) { for (const d of facs) if (gf.pow(x, (q - 1) / d) === 1) continue outer; g = x; break; }
  } else g = 1;
  // generator permutations: point q = infinity
  const permOf = (kind) => {
    const P = new Int32Array(n);
    if (kind === 'S') { for (let x = 0; x < q; x++) P[x] = gf.add(x, 1); P[q] = q; }
    else if (kind === 'T') { for (let x = 0; x < q; x++) P[x] = gf.mul(g, x); P[q] = q; }
    else if (kind === 'T2') { const g2 = gf.mul(g, g); for (let x = 0; x < q; x++) P[x] = gf.mul(g2, x); P[q] = q; }
    else if (kind === 'W') { for (let x = 1; x < q; x++) P[x] = gf.inv(x); P[0] = q; P[q] = 0; } // x->1/x
    else if (kind === 'Wn') { for (let x = 1; x < q; x++) P[x] = gf.sub(0, gf.inv(x)); P[0] = q; P[q] = 0; } // x->-1/x
    return P;
  };
  const pglGens = [permOf('S'), permOf('T'), permOf('W')];
  const pslGens = (q % 2 === 0) ? pglGens : [permOf('S'), permOf('T2'), permOf('Wn')];
  const orbitCount = (gens) => {
    const visited = new Uint8Array(N);
    const stack = new Int32Array(N);
    let orbits = 0;
    for (let i = 0; i < N; i++) {
      if (visited[i]) continue;
      orbits++;
      let sp = 0; stack[sp++] = i; visited[i] = 1;
      while (sp > 0) {
        const cur = stack[--sp];
        const mask = maskOf(cur);
        for (const P of gens) {
          let nm = 0, m = mask;
          while (m) { const b = m & -m; const pos = 31 - Math.clz32(b); nm |= 1 << P[pos]; m ^= b; }
          const j = rankOf(nm);
          if (!visited[j]) { visited[j] = 1; stack[sp++] = j; }
        }
      }
    }
    return orbits;
  };
  const nPGL = orbitCount(pglGens);
  const nPSL = orbitCount(pslGens);
  const gsplit = nPSL - nPGL;
  const cc = closedCounts(q, k, p);
  const issues = [];
  if (cc.fail) issues.push('closed ' + cc.fail);
  else {
    if (cc.nPGL !== BigInt(nPGL)) issues.push('NPGL ' + nPGL + ' vs ' + cc.nPGL);
    if (cc.nPSL !== BigInt(nPSL)) issues.push('NPSL ' + nPSL + ' vs ' + cc.nPSL);
    if (cc.gsplit !== BigInt(gsplit)) issues.push('Gsplit ' + gsplit + ' vs ' + cc.gsplit);
  }
  if (gsplit < 0) issues.push('negative gsplit');
  log.push('q=' + q + ' k=' + k + ' subsets=' + N + ' PGLorbits=' + nPGL + ' PSLorbits=' + nPSL + ' Gsplit=' + gsplit + (issues.length ? ' ISSUES: ' + issues.join('; ') : ' OK'));
  return issues.length === 0;
}

// ---------------- rational fits ----------------
function gcdB(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
class Frac {
  constructor(n, d) { if (d === undefined) d = 1n; if (d < 0n) { n = -n; d = -d; } const g = gcdB(n, d) || 1n; this.n = n / g; this.d = d / g; }
  add(o) { return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Frac(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return new Frac(this.n * o.n, this.d * o.d); }
  isZero() { return this.n === 0n; }
  eq(o) { return this.n === o.n && this.d === o.d; }
  str() { return this.d === 1n ? this.n.toString() : this.n + '/' + this.d; }
}

function fitPoly(points, deg, values) { // points: numbers; values: BigInt; Lagrange interpolation
  const m = deg + 1;
  if (points.length < m) return null;
  const pts = points.slice(0, m), vals = values.slice(0, m);
  const coeffs = [];
  for (let c = 0; c < m; c++) coeffs.push(new Frac(0n));
  for (let i = 0; i < m; i++) {
    let num = [1n]; // ascending coefficients
    let den = 1n;
    for (let j = 0; j < m; j++) if (j !== i) {
      const a = BigInt(-pts[j]);
      const newNum = new Array(num.length + 1).fill(0n);
      for (let t = 0; t < num.length; t++) { newNum[t + 1] += num[t]; newNum[t] += num[t] * a; }
      num = newNum;
      den *= BigInt(pts[i] - pts[j]);
    }
    for (let c = 0; c < m; c++) coeffs[c] = coeffs[c].add(new Frac(vals[i] * num[c], den));
  }
  return coeffs;
}

function evalPoly(coeffs, x) { // Frac[] -> Frac at numeric x
  let acc = new Frac(0n), xp = new Frac(1n);
  for (const c of coeffs) { acc = acc.add(c.mul(xp)); xp = xp.mul(new Frac(BigInt(x))); }
  return acc;
}

// ---------------- modes ----------------
function run(mode, arg1, arg2) {
  const log = [];
  const t0 = Date.now();
  if (mode === 'sweep') {
    const limit = arg1 || 100000;
    const bodies = primePowers(limit);
    let bad = 0, checked = 0;
    for (const { q, p } of bodies) {
      for (const k of [8, 9]) {
        const cc = closedCounts(q, k, p);
        checked++;
        const issues = [];
        if (cc.fail) issues.push(cc.fail);
        else {
          if (cc.gsplit < 0n) issues.push('negative gsplit');
          if (cc.nPSL !== cc.nPGL + cc.gsplit) issues.push('NPSL != NPGL+Gsplit');
          if (k === 9 && q % 2 === 1) {
            if (q >= 9) { const fs = (cc.gsplit === cc.nPGL); const pred = ((q - 1) % 16 === 0); if (fs !== pred) issues.push('fullsplit criterion'); }
            else if (cc.nPGL !== 0n || cc.gsplit !== 0n) issues.push('vacuous nonzero');
          }
          if (k === 8 && q % 2 === 1) {
            if (q >= 7) { if (!(cc.gsplit < cc.nPGL)) issues.push('even-k strictness'); }
            else if (cc.nPGL !== 0n) issues.push('vacuous nonzero');
          }
          if (q % 2 === 0 && cc.gsplit !== 0n) issues.push('even q gsplit nonzero');
        }
        if (issues.length) { bad++; if (log.length < 40) log.push('q=' + q + ' k=' + k + ' ISSUES: ' + issues.join('; ')); }
      }
    }
    log.unshift('sweep: prime powers q <= ' + limit + ' (' + bodies.length + ' bodies), k in {8,9}, checks=' + checked + ', failures=' + bad + ', ' + (Date.now() - t0) + 'ms');
    return log.join('\n') + (bad ? '\nFAIL' : '\nALL OK');
  }
  if (mode === 'direct') {
    const qmax = arg1 || 81;
    const bodies = primePowers(qmax).filter(b => b.q <= qmax);
    let ok = 0, bad = 0;
    for (const { q } of bodies) {
      const good = directOne(q, [8, 9], log);
      good ? ok += 2 : bad += 2;
    }
    log.unshift('direct: all prime powers q <= ' + qmax + ' (' + bodies.length + ' bodies), k in {8,9}: full element enumeration, ok=' + ok + ' bad=' + bad + ', ' + (Date.now() - t0) + 'ms');
    return log.join('\n') + (bad ? '\nFAIL' : '\nALL OK');
  }
  if (mode === 'census') {
    const qmax = arg1 || 27;
    const ks = arg2 ? [arg2] : [8, 9];
    const bodies = primePowers(qmax);
    let ok = 0, bad = 0;
    for (const { q } of bodies) {
      if (q > qmax) continue;
      for (const k of ks) {
        if (q + 1 < k) continue;
        const good = censusOne(q, k, log);
        good ? ok++ : bad++;
      }
    }
    log.unshift('census: prime powers q <= ' + qmax + ', k in {' + ks.join(',') + '}: full subset orbit BFS, ok=' + ok + ' bad=' + bad + ', ' + (Date.now() - t0) + 'ms');
    return log.join('\n') + (bad ? '\nFAIL' : '\nALL OK');
  }
  if (mode === 'fits') {
    const limit = arg1 || 1000000;
    const primes = sieve(limit).filter(x => x >= 5);
    const out = [];
    for (const k of [8, 9]) {
      const M = k === 8 ? 1680 : 5040;
      const deg = k - 3;
      const classes = new Map(); // r -> {qs: [], pgl: [], psl: [], gs: []}
      for (const q of primes) {
        const cc = closedCounts(q, k, q);
        if (cc.fail) throw new Error('closed fail at q=' + q);
        const r = q % M;
        if (!classes.has(r)) classes.set(r, { qs: [], pgl: [], psl: [], gs: [] });
        const c = classes.get(r);
        c.qs.push(q); c.pgl.push(cc.nPGL); c.psl.push(cc.nPSL); c.gs.push(cc.gsplit);
      }
      let fitOk = 0, fitBad = 0, minPts = Infinity;
      const polys = { pgl: new Map(), psl: new Map(), gs: new Map() };
      for (const [r, c] of classes) {
        if (c.qs.length < deg + 1 + 2) { fitBad++; out.push('k=' + k + ' class ' + r + ' too few points: ' + c.qs.length); continue; }
        let allOk = true;
        for (const [name, vals, store] of [['pgl', c.pgl, polys.pgl], ['psl', c.psl, polys.psl], ['gs', c.gs, polys.gs]]) {
          const co = fitPoly(c.qs.slice(0, deg + 1), deg, vals.slice(0, deg + 1));
          if (!co) { allOk = false; out.push('k=' + k + ' r=' + r + ' ' + name + ' fit failed'); continue; }
          for (let i = deg + 1; i < c.qs.length; i++) {
            if (evalPoly(co, c.qs[i]).n !== vals[i]) { allOk = false; out.push('k=' + k + ' r=' + r + ' ' + name + ' verify fail at q=' + c.qs[i]); break; }
          }
          store.set(r, co);
        }
        allOk ? fitOk++ : fitBad++;
        minPts = Math.min(minPts, c.qs.length);
      }
      // minimal period detection for each series
      const periods = [];
      for (const [name, store] of [['NPGL', polys.pgl], ['NPSL', polys.psl], ['Gsplit', polys.gs]]) {
        const samePoly = (a, b) => a.length === b.length && a.every((c, i) => c.eq(b[i]));
        const divs = [];
        for (let d = 1; d <= M; d++) if (M % d === 0) divs.push(d);
        divs.sort((a, b) => a - b);
        let minP = M;
        for (const P of divs) {
          let okAll = true;
          for (const [r, co] of store) {
            const r2 = r % P;
            if (!store.has(r2) || !samePoly(store.get(r2), co)) { okAll = false; break; }
          }
          if (okAll) { minP = P; break; }
        }
        periods.push(name + ': ' + minP + ' (divides M=' + M + ')');
      }
      out.push('k=' + k + ': classes=' + classes.size + ' fitOk=' + fitOk + ' fitBad=' + fitBad + ' minPts/class=' + minPts + ' | minimal periods: ' + periods.join(', '));
      // top-coefficient universality: how many leading coefficients are class-independent?
      for (const [name, store] of [['NPGL', polys.pgl], ['Nsplit', polys.gs]]) {
        let uni = 0;
        const degIdx = deg; // index of leading coefficient
        for (let c = degIdx; c >= 0; c--) {
          let same = true;
          const ref = store.get([...store.keys()][0])[c];
          for (const [, co] of store) if (!co[c].eq(ref)) { same = false; break; }
          if (same) uni++; else break;
        }
        out.push('  ' + name + '(q) for primes: top ' + uni + ' coefficient(s) (x^' + deg + ' .. x^' + (deg - uni + 1) + ') are class-independent; class-dependence starts at x^' + (deg - uni));
      }
      // representative polynomials
      const r0 = [...classes.keys()].sort((a, b) => a - b)[0];
      out.push('  sample class r=' + r0 + ': NPGL(q) = ' + polys.pgl.get(r0).map(c => c.str()).join(', '));
      out.push('  sample class r=' + r0 + ': Gsplit(q) = ' + polys.gs.get(r0).map(c => c.str()).join(', '));
    }
    out.unshift('fits: primes 5 <= q <= ' + limit + ' (' + primes.length + '), ' + (Date.now() - t0) + 'ms');
    return out.join('\n');
  }
  if (mode === 'values') { // small table of representative values
    const out = [];
    for (const k of [8, 9]) {
      const row = [];
      for (const q of [5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 43, 47, 49]) {
        let p = 0, f = 1;
        for (const b of primePowers(q)) if (b.q === q) { p = b.p; f = b.f; }
        if (!p) { // q prime
          p = q; f = 1;
        }
        const cc = closedCounts(q, k, p);
        row.push(q + ':' + (cc.fail ? 'FAIL' : cc.nPGL + '/' + cc.nPSL + '/' + cc.gsplit));
      }
      out.push('k=' + k + ' (q: NPGL/NPSL/Gsplit): ' + row.join('  '));
    }
    return out.join('\n');
  }
  return 'unknown mode';
}

if (typeof module !== 'undefined' && module.exports) module.exports = { run, closedCounts, closedNumerators, directOne, censusOne };
