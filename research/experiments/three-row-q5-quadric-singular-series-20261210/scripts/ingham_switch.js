// ingham_switch.js — Ingham-route derivation of the chi4 correlation constant
// (K2056 amendment 3). Two independent evaluations of
//   S(X) = sum_{(d,e)=1, d,e<=X, odd} chi4(d) chi4(e) / (de)
// must agree and converge to S(inf) = 1/2:
//   (A) direct rectangular double sum (gcd by Euclid)
//   (B) Mobius route: S(X) = sum_{k<=X, odd} mu(k)/k^2 * A(X/k)^2,
//       A(Y) = sum_{d<=Y, odd} chi4(d)/d   (A(inf) = L(1,chi4) = pi/4)
// Closed form (paper proof): S(inf) = (pi/4)^2 * prod_{p>2}(1-1/p^2)
//   = (pi^2/16) * (8/pi^2) = 1/2  exactly.
// NOTE: the Euler-product ordering of the same conditionally convergent
// double sum gives 128/pi^4 ~= 1.314 — ordering matters; the rectangular
// order is the one relevant to the divisor-problem switching.
// The parity recursion then generates the full kappa(v2(h)) factor:
//   kappa(0) = S(inf) = 1/2, kappa(1) = kappa(0)/2 (termwise vanishing
//   h=2 mod 4, K2049), kappa(v) = kappa(v-1)/2 + 1/2 for v>=2
//   (2-adic class identity = Theorem B, 2x naive CRT),
//   whose closed form is exactly kappa(v) = 1 - 3/2^{v+1} (v>=1).
'use strict';
function chi4(d) { return d % 2 === 0 ? 0 : (d % 4 === 1 ? 1 : -1); }
function S_direct(X) {
  let total = 0;
  for (let d = 1; d <= X; d += 2)
    for (let e = 1; e <= X; e += 2) {
      let g = d, r = e;
      while (r) { const t = g % r; g = r; r = t; }
      if (g === 1) total += chi4(d) * chi4(e) / (d * e);
    }
  return total;
}
function S_mobius(X) {
  // A(Y) table for all needed Y = floor(X/k)
  const A = new Float64Array(X + 1);
  let acc = 0;
  for (let d = 1; d <= X; d += 2) { acc += chi4(d) / d; A[d] = acc; }
  // fill A[y] for even y with A[y-1]
  for (let y = 2; y <= X; y += 2) A[y] = A[y - 1];
  // mu via sieve
  const mu = new Int8Array(X + 1); mu[1] = 1;
  const primes = [];
  const comp = new Uint8Array(X + 1);
  for (let p = 2; p <= X; p++) {
    if (!comp[p]) { primes.push(p); mu[p] = -1; }
    for (const q of primes) {
      if (p * q > X) break;
      comp[p * q] = 1;
      if (p % q === 0) { mu[p * q] = 0; break; }
      mu[p * q] = -mu[p];
    }
  }
  let total = 0;
  for (let k = 1; k <= X; k += 2) {
    if (mu[k] === 0) continue;
    const y = Math.floor(X / k);
    total += mu[k] / (k * k) * A[y] * A[y];
  }
  return total;
}
const out = { points: [], closedForm: 0.5 };
let worst = 0;
for (const X of [100, 200, 400, 800, 1600]) {
  const a = S_direct(X), b = S_mobius(X);
  const d = Math.abs(a - b);
  if (d > worst) worst = d;
  out.points.push({ X, direct: a, mobius: b, absDiff: d });
}
out.worstRouteDiff = worst;
out.closedFormCheck = Math.abs(out.points[out.points.length - 1].direct - 0.5);
console.log(JSON.stringify(out));
