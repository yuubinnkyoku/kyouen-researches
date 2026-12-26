// k63good.js - q0=6 goodness theory verification (K63 lane)
// Modes:
//   test      run the prediction table (theory vs direct enumeration)
//   scan PMAX scan p^5/p^6/p^2/p^4 classes at q0=6 for all p <= PMAX (p = 1 mod 4)
// Direct enumeration is ground truth; theory predictions computed independently.
const fs = require('fs');
const path = require('path');

const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];

// find (a,b) with a^2+b^2 = p, a >= 1, b >= 0 (any)
function repOf(p) {
  for (let a = 1; a * a < p; a++) {
    const b2 = p - a * a, b = Math.sqrt(b2);
    if (Number.isInteger(b) && b > 0) return [a, b];
  }
  throw new Error('no rep for ' + p);
}

// all exponent-split Gaussian integers of norm M (up to units), M = prod p_i^e_i
// returns array of { f: [f_i], w: [A,S] } with w = prod pi_i^f_i pibar_i^(e_i - f_i)
function allSplits(primes) {
  const out = [];
  const n = primes.length;
  const f = new Array(n).fill(0);
  for (;;) {
    let w = [1, 0];
    for (let i = 0; i < n; i++) {
      const pi = [primes[i].a, primes[i].b];
      const pib = gconj(pi);
      for (let k = 0; k < f[i]; k++) w = gmul(w, pi);
      for (let k = 0; k < primes[i].e - f[i]; k++) w = gmul(w, pib);
    }
    out.push({ f: f.slice(), w });
    // increment
    let i = n - 1;
    while (i >= 0 && f[i] === primes[i].e) { i--; }
    if (i < 0) break;
    f[i]++;
    for (let j = i + 1; j < n; j++) f[j] = 0;
  }
  return out;
}

// class points at q0=6, w0x in {1,5}: A = kx mod 6, S = 0 mod 6, S > 0
function classPoints(splits, w0x) {
  const kx = ((6 - w0x) % 6 + 6) % 6;
  const seen = new Set(), pts = [];
  for (const { w } of splits) {
    for (const base of [w, gconj(w)]) {
      let z = base;
      for (let u = 0; u < 4; u++) {
        const A = z[0], S = z[1];
        if (S > 0 && S % 6 === 0 && ((A % 6) + 6) % 6 === kx) {
          const key = A + ',' + S;
          if (!seen.has(key)) { seen.add(key); pts.push([A, S]); }
        }
        z = [-z[1], z[0]];
      }
    }
  }
  pts.sort((x, y) => x[0] - y[0]);
  return pts;
}

// pair count (non-real conjugation orbits of splits)
function pairCount(primes) {
  const T = primes.reduce((acc, p) => acc * (p.e + 1), 1);
  const sq = primes.every(p => p.e % 2 === 0) ? 1 : 0;
  return (T - sq) / 2;
}

// theory: goodness character
// u(w) = [w = +-i mod 3] (for U-type; D-type -> null)
// f(w) = [A even] (Im-flavor = 1)
function uOf(w) {
  const a = ((w[0] % 3) + 3) % 3, b = ((w[1] % 3) + 3) % 3;
  if (a === 0 && b === 0) return null; // 0 - impossible for N not div by 3
  if (a !== 0 && b !== 0) return null;  // D-type
  if (a === 0) return 1;               // +-i
  return 0;                            // +-1
}
function fOf(w) { return w[0] % 2 === 0 ? 1 : 0; }

// per-prime eps for R-type: eps_p = u(pi) - f(pi) mod 2 (pi U-type)
// theory k for a given M (primes list with a,b,e):
//   all-R: uniform; k = pairs if eps(M)=0 else 0
//   single I-type prime q^{2m} alone or with R-part: k = #{f in 0..e, f orbit, good} * (R-pair multiplier)
// We implement a general theory calculator: for each non-real pair (orbit of f -> e-f),
//   good(f) = [u(w_I(f)) === flavorI + epsR (mod 2)] where w = wI * wR and u(w) = u(wI)+u(wR) (both U-type)
// For R-part: u(wR) = sum f_i*u(pi_i) + (e_i-f_i)*u(pibar_i) = sum e_i*u_i (u(pi)=u(pibar)) - split-independent
//   so epsR = sum_R e_i*(u_i - f_i); u(wR) = sum_R e_i*u_i; flavorR = sum_R e_i*f_i
// For I-part: u(wI(f)) computed directly from the product residue mod 3 (ground-truth-ish but formulaic)
//   good(f) = [u(wI) + u(wR) === flavorI + flavorR] where flavorI = sum_I e_i*f_i (split-indep)
function theoryK(primes) {
  const splits = allSplits(primes);
  // R/I split
  const isR = primes.map(p => (p.p % 3) === 1);
  const epsR = primes.reduce((acc, p, i) => acc + (isR[i] ? p.e * ((uOf([p.a, p.b]) - fOf([p.a, p.b] + 0)) & 1) : 0), 0) & 1;
  const uR = primes.reduce((acc, p, i) => acc + (isR[i] ? p.e * (uOf([p.a, p.b]) || 0) : 0), 0) & 1;
  const flavorR = primes.reduce((acc, p, i) => acc + (isR[i] ? p.e * fOf([p.a, p.b]) : 0), 0) & 1;
  const flavorI = primes.reduce((acc, p, i) => acc + (!isR[i] ? p.e * fOf([p.a, p.b]) : 0), 0) & 1;
  // I-part product residue for each split: compute wI directly
  let good = 0, bad = 0;
  const seen = new Set();
  for (const { f, w } of splits) {
    // skip real reps (S=0 handled by point enum; but pair orbit: use f <= e-f canonical)
    const key = f.join(',');
    const rkey = f.map((x, i) => primes[i].e - x).join(',');
    if (seen.has(key) || seen.has(rkey)) continue;
    seen.add(key); seen.add(rkey);
    // is this rep real? w real iff f = e-f componentwise (checked by S=0)
    const real = w[1] === 0;
    if (real) continue;
    // wI residue
    let wI = [1, 0];
    for (let i = 0; i < primes.length; i++) {
      if (isR[i]) continue;
      const pi = [primes[i].a, primes[i].b], pib = gconj(pi);
      for (let k = 0; k < f[i]; k++) wI = gmul(wI, pi);
      for (let k = 0; k < primes[i].e - f[i]; k++) wI = gmul(wI, pib);
    }
    const uI = uOf(wI);
    if (uI === null) { bad++; continue; } // D-type I-part (odd # I-factors) - impossible when sum e_I even
    const goodPair = ((uI + uR) & 1) === ((flavorI + flavorR) & 1);
    if (goodPair) good++; else bad++;
  }
  return { pairs: good + bad, kTheory: good };
}

function isPrime(n) { for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return n >= 2; }

function analyze(pts) {
  const xs = pts.map(p => p[0]);
  const X = Math.max(...xs) - Math.min(...xs);
  return { X, k: pts.length };
}

function runCase(primesSpec) {
  // primesSpec: [[p, e], ...]
  const primes = primesSpec.map(([p, e]) => { const [a, b] = repOf(p); return { p, e, a, b }; });
  const splits = allSplits(primes);
  const M = primesSpec.reduce((acc, [p, e]) => acc * Math.pow(p, e), 1);
  let kDirect = -1, ptsByW = {};
  for (const w0x of [1, 5]) {
    const pts = classPoints(splits, w0x);
    if (kDirect === -1) kDirect = pts.length;
    if (pts.length !== kDirect) kDirect = Math.max(kDirect, pts.length);
    ptsByW[w0x] = pts;
  }
  const t = theoryK(primes);
  return { M, spec: JSON.stringify(primesSpec), kDirect, kTheory: t.kTheory, pairs: t.pairs, pairsFormula: pairCount(primes), ptsByW };
}

function main() {
  const mode = process.argv[2] || 'test';
  const res = { mode, cases: [], mismatches: [] };
  if (mode === 'test') {
    // R-type predictions
    const cases = [
      [[13, 5]], [[37, 5]], [[61, 5]], [[73, 5]], [[109, 5]], [[97, 5]], [[193, 5]],
      [[13, 6]], [[37, 6]], [[73, 6]],
      [[37, 1], [13, 2]], [[13, 1], [37, 2]], [[61, 1], [37, 2]], [[37, 1], [61, 2]], [[13, 1], [61, 2]], [[61, 1], [13, 2]],
      [[37, 2], [13, 2]], [[37, 2], [61, 2]], [[13, 2], [61, 2]],
      [[37, 4]], [[13, 4]], [[37, 2]], [[13, 2]],
      // I-type
      [[5, 6]], [[5, 4]], [[5, 2]], [[17, 6]], [[17, 4]], [[29, 6]],
      [[5, 2], [37, 2]], [[5, 2], [13, 2]], [[5, 4], [37, 2]], [[5, 2], [37, 4]],
      [[5, 1], [17, 1], [37, 2]], [[5, 1], [17, 1]], [[5, 1], [13, 1], [37, 1]],
      [[5, 3], [17, 3]], [[5, 2], [17, 2], [37, 2]], [[5, 6], [37, 2]],
    ];
    for (const c of cases) {
      const r = runCase(c);
      res.cases.push(r);
      if (r.kDirect !== r.kTheory) res.mismatches.push({ spec: r.spec, kDirect: r.kDirect, kTheory: r.kTheory });
    }
  } else if (mode === 'scan') {
    const PMAX = parseInt(process.argv[3] || '2000', 10);
    for (let p = 5; p <= PMAX; p += 4) {
      if (!isPrime(p)) continue;
      for (const e of [2, 4, 5, 6]) {
        const r = runCase([[p, e]]);
        res.cases.push({ M: r.M, p, e, kDirect: r.kDirect, kTheory: r.kTheory, pairs: r.pairs });
        if (r.kDirect !== r.kTheory) res.mismatches.push({ p, e, kDirect: r.kDirect, kTheory: r.kTheory });
      }
    }
  }
  res.mismatchCount = res.mismatches.length;
  res.caseCount = res.cases.length;
  console.log(JSON.stringify(res, null, 1));
}
main();
