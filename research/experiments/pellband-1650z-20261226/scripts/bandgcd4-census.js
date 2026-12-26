// bandgcd4-census.js — 1820Z addendum: full danger/gcd census for Q=p^2 band
// members (Family A, j=1, h===3 mod 4) with a FAST path for huge members
// (100k+ candidates), plus Bateman-Horn-style naive expectations.
//
// Supersedes the census SCOPE of bandgcd-check.js (1755Z, 3 small members,
// 59 candidates) and extends it to member 42 (h ~= 2.1e63, 102,878
// candidates). bandgcd-check.js itself is kept unchanged as the
// contemporaneous record of the 1755Z addendum.
//
// Theorem context (K3472): BAND-KILL excludes {q,q^2}/{q,q^3} universally;
// BAND-DANGER: R(M) < 16 <=> danger form; the single remaining form is
// {q,q'} (q0, q1 distinct primes, R = 12 = 4R(Q)); BAND-GCD-COMPOSITE
// (1740Z, cor. 15): {q,q'} instances necessarily have gcd(q0,q1) = 1.
//
// Soundness of the fast path:
//   - {q,q^2}/{q,q^3} decided by exact equality + primality of the base;
//   - {q,q'}: every candidate is sieved by primes < 1000 (early exit);
//     every sieve survivor gets Miller-Rabin (12 fixed bases:
//     deterministic < 3.3e24, strong PRP beyond). Composite verdicts are
//     always certain, so a "no danger" conclusion can never be wrong
//     (a wrong PRP verdict could only create a false danger flag, which
//     verify-qq-m42.py then investigates with BPSW independently).
//   - gcd census via the sound pre-filter gcd(m-c, q0): every common prime
//     of (q0,q1) divides m-c (BAND-GCD-REDUCE (ii)), so
//     gcd(q0,q1) > 1 => gcd(m-c, q0) > 1.
//   - exp* fields: naive prime-density expectations sum 1/ln q0, 1/ln q1,
//     1/(ln q0 ln q1) over all candidates (independence + no local
//     structure), for comparison against the observed counts.
//
// Usage: node bandgcd4-census.js H P OUT.json
'use strict';
const { factorBig, gcdBig, millerRabin } = require('./lib-extra.js');
const fs = require('fs');

const H = BigInt(process.argv[2]);
const P = BigInt(process.argv[3]);
const OUT = process.argv[4];
if (!OUT) { console.error('usage: node bandgcd4-census.js H P OUT.json'); process.exit(1); }
const k = H + 1n, Q = P * P, N = k * Q;
const t0 = Date.now();

function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
// primes < 1e5 for fast trial division (same survivor set as all-integer trial division)
const TRIALP = (() => { const sv = new Uint8Array(100000); const ps = []; for (let i = 2; i < 100000; i++) { if (!sv[i]) { ps.push(BigInt(i)); for (let j = 2 * i; j < 100000; j += i) sv[j] = 1; } } return ps; })();
function isPrime(n) {
  if (n < 2n) return false;
  for (const q of TRIALP) { if (q * q > n) return true; if (n % q === 0n) return false; }
  return millerRabin(n); // 12-base deterministic below 3.3e24, strong PRP beyond
}
// sieve by primes < 1000 with early exit; true = survivor (needs MR)
const SMALLP = (() => { const ps = []; const sieve = new Uint8Array(1000); for (let i = 2; i < 1000; i++) { if (!sieve[i]) { ps.push(BigInt(i)); for (let j = 2 * i; j < 1000; j += i) sieve[j] = 1; } } return ps; })();
function sieveSurvivor(n) { for (const q of SMALLP) { if (n % q === 0n) return false; } return true; }
function primeCensus(n) { return sieveSurvivor(n) ? isPrime(n) : false; }

const facK = factorBig(k);
let divs = [1n];
for (const [pr, e] of facK) { const nd = []; for (const d of divs) { let v = d; for (let j = 0n; j <= e; j++) { nd.push(v); v *= pr; } } divs = nd; }
divs.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
let v2k = 0n, kk = k; while (kk % 2n === 0n) { kk /= 2n; v2k++; }

const out = { h: H.toString(), p: P.toString(), kFactors: [...facK.entries()].map(([pr, e]) => pr.toString() + '^' + e).join('*'), kDivisors: divs.length, candidates: 0, q0gtP: 0, gcdGt1: 0, gcdCases: [], dangerQSQ: 0, dangerQCU: 0, dangerQQprime: 0, qqprimeCases: [], q0prime: 0, q1prime: 0, nearMiss: [], expQ0prime: 0, expQ1prime: 0, expQQprime: 0, q0digitsMin: 0, q0digitsMax: 0, q1digitsMin: 0, q1digitsMax: 0, ms: 0 };
const ln = (x) => Math.log(Number(x)); // relative error ~2e-16, ample for heuristics

for (const c of divs) {
  if (c < 2n) continue;
  const m = k / c;
  if (c >= m) continue;
  let v2c = 0n, cc = c; while (cc % 2n === 0n) { cc /= 2n; v2c++; }
  if (v2c < 1n || v2c > v2k - 1n) continue;
  if (gcdBig(c * P - 1n, H) !== 1n) continue;
  const q0 = c * c * (P - 2n * m) + P, q1 = m * m * (P - 2n * c) + P;
  out.candidates++;
  if (q0 > P) out.q0gtP++; else if (out.gcdCases.length < 20) out.gcdCases.push({ c: c.toString(), tag: 'q0<=p' });
  // gcd census via sound pre-filter: common prime => divides m-c (thm 13 (ii))
  if (gcdBig(m - c, q0) > 1n) {
    const g = gcdBig(q0, q1);
    if (g > 1n) { out.gcdGt1++; if (out.gcdCases.length < 20) out.gcdCases.push({ c: c.toString(), g: g.toString() }); }
  }
  // {q,q^2} / {q,q^3}: exact equality first (cheap), then primality of the base
  if (q1 === q0 * q0) { if (isPrime(q0)) out.dangerQSQ++; }
  else if (q1 === q0 * q0 * q0) { if (isPrime(q0)) out.dangerQCU++; }
  // {q,q'}: full census, sieve+MR both sides
  const P0 = primeCensus(q0), P1 = primeCensus(q1);
  if (P0) out.q0prime++;
  if (P1) out.q1prime++;
  const l0 = ln(q0), l1 = ln(q1);
  out.expQ0prime += 1 / l0; out.expQ1prime += 1 / l1; out.expQQprime += 1 / (l0 * l1);
  const d0 = q0.toString().length, d1 = q1.toString().length;
  if (!out.q0digitsMin || d0 < out.q0digitsMin) out.q0digitsMin = d0;
  if (d0 > out.q0digitsMax) out.q0digitsMax = d0;
  if (!out.q1digitsMin || d1 < out.q1digitsMin) out.q1digitsMin = d1;
  if (d1 > out.q1digitsMax) out.q1digitsMax = d1;
  if (P0 && P1) { out.dangerQQprime++; out.qqprimeCases.push({ c: c.toString(), q0: q0.toString(), q1: q1.toString() }); }
  if ((P0 || P1) && out.nearMiss.length < 30) out.nearMiss.push({ c: c.toString(), m: m.toString(), q0: q0.toString(), q1: q1.toString(), q0prime: P0, q1prime: P1 });
}
out.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(out, null, 1));
console.log('h=' + H.toString().slice(0, 12) + '... candidates=' + out.candidates + ' q0>p=' + out.q0gtP + ' gcd>1=' + out.gcdGt1 +
  ' {q,q2}=' + out.dangerQSQ + ' {q,q3}=' + out.dangerQCU + ' {q,q prime}=' + out.dangerQQprime +
  ' q0prime=' + out.q0prime + ' q1prime=' + out.q1prime + ' (' + out.ms + 'ms)');
