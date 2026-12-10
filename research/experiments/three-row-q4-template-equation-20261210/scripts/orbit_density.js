// orbit_density.js (K2085 amend 3): compute A(n) = #<eps^2>-classes of solutions
// of s^2 - 2u^2 = -(n^2+8) for all n <= XMAX by sieving the factorization of n^2+8,
// and test the conjecture  Sum_{n<=X} A(n) ~ 4c X  with 4c = 5*asinh(1)/(sqrt2*pi)
// = 0.9918938... (c = 0.2479734... = the K2073 constant).
//
// Structure used (proved in K2085 amend 3, machine-verified at n<=3000):
//  - n^2+8 is never divisible by a prime q = 5 or 7 mod 8  ((-8/q) = -1).
//  - v2(n^2+8) in {0,2,3}: n odd -> 0, n=2 mod 4 -> 2 (odd part = 3 mod 8, never eligible),
//    n=0 mod 4 -> 3. The 2-part contributes no class factor.
//  - A(n) = 2 * prod_{q^f || n^2+8, q = 1 mod 8}(f+1)  if every q = 3 mod 8 has even f,
//    else A(n) = 0 (the equation has no solutions at all).
//  - leftover after removing all primes <= X is 1 or a single prime (n^2+8 <= X^2+8).
//
// Method: for each prime p = 1 or 3 mod 8, solve n^2 = -8 (mod p) by Tonelli-Shanks,
// sieve-mark n = r, p-r (mod p), strip exponents. Sanity: cross-check against
// scripts/orbit_structure.js class totals at XMAX=1000 (996) and 3000 (2954).
'use strict';
const X = parseInt(process.env.XMAX || '1000000', 10);

function powMod(a, e, m) { a %= m; let r = 1; while (e > 0) { if (e & 1) r = r * a % m; a = a * a % m; e = Math.floor(e / 2); } return r; }
function sqrtMod(a, p) { // r^2 = a mod p, a assumed QR (returns -1 if not)
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  if (p === 2) return a;
  if (powMod(a, (p - 1) / 2, p) !== 1) return -1;
  if (p % 4 === 3) return powMod(a, (p + 1) / 4, p);
  let q = p - 1, s = 0; while (q % 2 === 0) { q /= 2; s++; }
  let z = 2; while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t; while (t2 !== 1) { t2 = t2 * t2 % p; i++; if (i >= m) return -2; }
    let b = c; for (let j = 0; j < m - i - 1; j++) b = b * b % p;
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r;
}

// sieve primes up to X
const comp = new Uint8Array(X + 1);
const primes = [];
for (let i = 2; i <= X; i++) {
  if (!comp[i]) { primes.push(i); if (i <= Math.floor(X / i)) for (let j = i * i; j <= X; j += i) comp[j] = 1; }
}

// state arrays
const M = new Float64Array(X + 1);      // remaining unfactored 2-stripped part of n^2+8
const prod = new Float64Array(X + 1);   // prod (f+1) over split primes so far
const bad = new Uint8Array(X + 1);      // 1 -> A(n)=0
for (let n = 1; n <= X; n++) {
  if (n % 4 === 2) { bad[n] = 1; continue; }         // v2=2, odd part = 3 mod 8: never eligible
  let N = n * n + 8;
  if (n % 4 === 0) N /= 8;                            // v2=3, 2-part gives no class factor
  M[n] = N; prod[n] = 1;
}

let sanityFails = 0;
for (const p of primes) {
  if (p === 2 || (p % 8 !== 1 && p % 8 !== 3)) continue; // q = 5,7 mod 8 never divide n^2+8
  const r = sqrtMod(p - 8 % p, p);                     // sqrt(-8) mod p ; p>8 -> p-8, p=3 -> 1
  if (r < 0) { sanityFails++; continue; }
  const split = (p % 8 === 1);
  for (const r0 of [r, p - r]) {
    if (r0 === 0) continue;
    for (let n = r0; n <= X; n += p) {
      if (bad[n]) continue;
      let f = 0; while (M[n] % p === 0) { M[n] /= p; f++; }
      if (split) prod[n] *= (f + 1);
      else if (f % 2 === 1) bad[n] = 1;
    }
  }
}

// finalize
const A = new Float64Array(X + 1);
let sumA = 0, elig = 0, maxA = 0, badLeftover = 0;
for (let n = 1; n <= X; n++) {
  if (bad[n]) { A[n] = 0; continue; }
  const m = M[n];
  if (m > 1) {
    if (m % 8 === 1) prod[n] *= 2;        // single leftover prime = 1 mod 8: split, f=1
    else if (m % 8 === 3) { bad[n] = 1; A[n] = 0; badLeftover++; continue; } // inert odd
    else { sanityFails++; bad[n] = 1; A[n] = 0; continue; } // 5,7 mod 8: impossible
  }
  A[n] = 2 * prod[n];
  sumA += A[n]; if (A[n] > 0) elig++; if (A[n] > maxA) maxA = A[n];
}

// ladder
const C4 = 5 * Math.asinh(1) / (Math.SQRT2 * Math.PI); // 4c = 0.9918938...
console.log('# 4c = ' + C4.toFixed(10) + '   (c = ' + (C4 / 4).toFixed(10) + ')');
console.log('# X, sumA, sumA/X, 4c, ratio, eligible, elig/X, maxA');
for (const Xi of [1000, 3000, 10000, 30000, 100000, 300000, X]) {
  if (Xi > X) continue;
  let s = 0, e = 0; for (let n = 1; n <= Xi; n++) { s += A[n]; if (A[n] > 0) e++; }
  console.log([Xi, s, (s / Xi).toFixed(6), (s / Xi / C4).toFixed(5), e, (e / Xi).toFixed(6)].join(' '));
}
console.log('# maxA = ' + maxA + ', sanityFails = ' + sanityFails + ', inertOddLeftover = ' + badLeftover);
// A-histogram (small values)
const h = {};
for (let n = 1; n <= X; n++) if (A[n] > 0 && A[n] <= 64) h[A[n]] = (h[A[n]] || 0) + 1;
console.log('# A-histogram: ' + JSON.stringify(h));
