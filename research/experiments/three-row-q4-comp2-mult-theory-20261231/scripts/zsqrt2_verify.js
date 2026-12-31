// V3: Z[sqrt2] divisor-law verification for spans s <= Smax.
// Theory: mult(s) = number of window hits (X,W) over all "base combos"
//   alpha = (sqrt2)^a * prod_{inert q} q^{f_q/2} * prod_{split p} pi_p^j * pibar_p^{f-j}
// where s^2+8 = N = alpha*conj(alpha), unit orbits scanned for window hits:
//   X^2-2W^2 = N, s < X < 2s, X = s mod 2, X-s <= W < X/2, W even.
// Each solution (a1,a2) <-> (X,W) = (2u+s, a2+u) bijectively (V1, K8268).
// Compare against the root-class census (independent third system).
'use strict';
const { enumerate } = require('./fast_census.js');

function isqrtBig(n) { // n BigInt >= 0
  if (n < 2n) return n;
  let x = n, y = (x + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}

// primes to lim via sieve
function primesTo(lim) {
  const c = new Uint8Array(lim + 1);
  const ps = [];
  for (let i = 2; i <= lim; i++) {
    if (!c[i]) { ps.push(i); for (let j = i * i; j <= lim; j += i) c[j] = 1; }
  }
  return ps;
}

// factor N (<= ~1e10, but use BigInt-safe Number since < 2^53) -> [[p,f],...] or null if residual
function factorizeN(N, primes) {
  const fs = [];
  let m = N;
  for (const p of primes) {
    if (p * p > m) break;
    if (m % p === 0) { let f = 0; while (m % p === 0) { m /= p; f++; } fs.push([p, f]); }
  }
  if (m > 1) {
    if (m > 1e12) return null; // shouldn't happen for N <= 1e10 with primes to 1e5
    fs.push([m, 1]);
  }
  return fs;
}

// find pi = a+b*sqrt2 with a^2-2b^2 = p (p = 1 mod 8), brute b
function splitPrime(p) {
  for (let b = 1; ; b++) {
    const t = p + 2 * b * b;
    const a = Math.floor(Math.sqrt(t));
    if (a * a === t) {
      // a^2 = p + 2b^2 -> a^2-2b^2 = p
      return [BigInt(a), BigInt(b)];
    }
    if (2 * b * b > p * 2) break;
  }
  return null;
}

// multiply (a1+b1 r)(a2+b2 r)
function mul(x, y) { return [x[0] * y[0] + 2n * x[1] * y[1], x[0] * y[1] + x[1] * y[0]]; }
function conj(x) { return [x[0], -x[1]]; }

function windowHits(N, s, combos, unit) {
  // combos: array of (A,B) BigInt with A^2-2B^2 = N (norm +1 assumption holds)
  const hits = new Map(); // key X,W -> true
  const Nbig = BigInt(N);
  for (const base of combos) {
    // scan unit orbit: alpha * unit^k, k in [klo..khi]
    // X_k ~ |A| * 5.828^k: target (s, 2s)
    const A0 = (base[0] < 0n ? -base[0] : base[0]);
    if (A0 === 0n) continue;
    const logA = Number(A0) > 1e15 ? Math.log(Number(A0 / 1000000n)) + Math.log(1000000) : Math.log(Number(A0));
    const klo = Math.ceil((Math.log(s) - logA) / Math.log(5.8284271)) - 2;
    const khi = Math.floor((Math.log(2 * s) - logA) / Math.log(5.8284271)) + 2;
    let alpha = base;
    // walk k from klo: need unit^klo. Compute by repeated multiplication from klo (can be negative: use inverse unit 3-2sqrt2)
    // simpler: start from base, step k in [klo..khi] by multiplying unit each step from a computed unit^klo
    let cur;
    let k = klo;
    if (k >= 0) {
      cur = alpha;
      for (let i = 0; i < k; i++) cur = mul(cur, unit);
    } else {
      const inv = [unit[0], -unit[1]]; // 3-2sqrt2
      cur = alpha;
      for (let i = 0; i < -k; i++) cur = mul(cur, inv);
    }
    for (; k <= khi; k++) {
      const A = cur[0] < 0n ? -cur[0] : cur[0];
      const B = cur[1] < 0n ? -cur[1] : cur[1];
      if (A > BigInt(s) && A < BigInt(2 * s)) {
        // check window exactly
        if ((A - BigInt(s)) % 2n === 0n && B % 2n === 0n) {
          const X = A, W = B;
          if (X * X - 2n * W * W === Nbig && W >= X - BigInt(s) && W * 2n < X) {
            hits.set(X.toString() + "," + W.toString(), true);
          }
        }
      }
      cur = mul(cur, unit);
    }
  }
  return hits.size;
}

function verify(Smax) {
  const t0 = Date.now();
  const primes = primesTo(100000);
  const splitCache = new Map();
  const { solutions, mult } = enumerate(Smax);
  let checked = 0, mismatch = 0, boundViol = 0, primeLawViol = 0, filterExplains = 0, nonSpansChecked = 0;
  const mismatches = [];
  // split prime helper
  const getSplit = (p) => {
    if (!splitCache.has(p)) splitCache.set(p, splitPrime(p));
    return splitCache.get(p);
  };
  // verify over spans
  for (const [s, mCensus] of mult) {
    const N = s * s + 8;
    const fs = factorizeN(N, primes);
    if (!fs) { mismatches.push("s=" + s + " factor fail"); mismatch++; continue; }
    // Z[sqrt2] laws: (2/p)=+1 iff p = 1,7 mod 8 (split); p = 3,5 mod 8 inert -> even f required.
    let ok = true, splitBound = 1;
    for (const [p, f] of fs) {
      if (p === 2) continue;
      if (p % 8 === 3 || p % 8 === 5) {
        if (f % 2 === 1) { ok = false; break; }
      } else { // 1 or 7 mod 8: split
        splitBound *= (f + 1);
      }
    }
    if (!ok) { primeLawViol++; mismatches.push("s=" + s + " prime law viol N=" + N + " fs=" + JSON.stringify(fs)); continue; }
    // build combos
    const v2 = (() => { for (const [p, f] of fs) if (p === 2) return f; return 0; })();
    let combos = [[1n, 0n]];
    // alpha must contain (sqrt2)^{v2}: v_sqrt2(alpha)=v_sqrt2(abar)=v2 since N=2^v2*M
    // So multiply base by (sqrt2)^a:
    for (let i = 0; i < v2; i++) combos = combos.map(c => mul(c, [0n, 1n]));
    // norm sign fix: N(sqrt2)=-2, so combo norm = (-1)^v2 * N. For odd v2 multiply
    // by the norm -1 unit (1+sqrt2) to land on norm +N; orbits then under (3+2sqrt2)^k.
    if (v2 % 2 === 1) combos = combos.map(c => mul(c, [1n, 1n]));
    for (const [p, f] of fs) {
      if (p === 2) continue;
      if (p % 8 === 3 || p % 8 === 5) {
        // inert: p^{f/2} forced
        const pw = BigInt(Math.round(Math.pow(p, f / 2)));
        combos = combos.map(c => mul(c, [pw, 0n]));
      } else {
        // split p = 1 mod 8: pi^j * pibar^{f-j}
        const pi = getSplit(p);
        if (!pi) { mismatches.push("s=" + s + " split fail p=" + p); mismatch++; ok = false; break; }
        const pib = conj(pi);
        const next = [];
        // precompute powers pi^0..f, pib^0..f
        const piPow = [[1n, 0n]], pibPow = [[1n, 0n]];
        for (let e = 1; e <= f; e++) { piPow.push(mul(piPow[e - 1], pi)); pibPow.push(mul(pibPow[e - 1], pib)); }
        for (const c of combos) for (let j = 0; j <= f; j++) next.push(mul(mul(c, piPow[j]), pibPow[f - j]));
        combos = next;
      }
    }
    if (!ok) continue;
    if (combos.length !== splitBound) { boundViol++; mismatches.push("s=" + s + " combo count " + combos.length + " != bound " + splitBound); continue; }
    if (mCensus > splitBound) { boundViol++; mismatches.push("s=" + s + " census mult " + mCensus + " > bound " + splitBound); continue; }
    const mLaw = windowHits(N, s, combos, [3n, 2n]);
    checked++;
    if (mLaw !== mCensus) {
      mismatch++;
      if (mismatches.length < 30) mismatches.push("s=" + s + " mult_census=" + mCensus + " mult_zsqrt2=" + mLaw);
    }
  }
  // also: membership filter on non-spans (s <= Smax with no solution): does the prime law hold?
  const spanSet = mult;
  for (let s = 3; s <= Smax; s++) {
    if (spanSet.has(s)) continue;
    nonSpansChecked++;
    const N = s * s + 8;
    const fs = factorizeN(N, primes);
    if (!fs) continue;
    let passes = true;
    for (const [p, f] of fs) {
      if (p === 2) continue;
      if ((p % 8 === 3 || p % 8 === 5) && f % 2 === 1) { passes = false; break; }
    }
    if (passes) filterExplains++; // filter passes but still no solution (window empty)
  }
  console.log("Smax=" + Smax + " spans=" + spanSet.size + " checked=" + checked +
    " mismatches=" + mismatch + " primeLawViol=" + primeLawViol + " boundViol=" + boundViol);
  console.log("non-spans checked=" + nonSpansChecked + " pass-filter-but-no-solution=" + filterExplains +
    " (" + (100 * filterExplains / nonSpansChecked).toFixed(2) + "% of non-spans pass the filter)");
  if (mismatches.length) console.log("SAMPLE ISSUES:\n" + mismatches.slice(0, 30).join("\n"));
  else console.log("ALL SPANS: mult(s) == Z[sqrt2] window-hit count. PASS.");
  console.log("ms=" + (Date.now() - t0));
}

verify(Number(process.argv[2] || 100000));
