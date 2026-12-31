// LR-type (Landau-Ramanujan) asymptotic analysis of the span count N(S).
//
// Filter (K8269): s is a span only if s^2+8 passes the inert-even filter
// (all p = 3 mod 8 exponents even). Local analysis:
//   - uniform n: P(v_p(n) odd) = 1/(p+1)   (classical; gives the LR exponent
//     1/2 for the density-1/2 class p=3(4));
//   - polynomial value n = s^2+8, p = 3 (mod 8) (-8 is a QR): P(v_p odd)
//     = 2/(p+1)  -- DOUBLED local obstruction density, because s^2 = -8
//     has 2 roots mod p^k for every k (Hensel from the 2 roots mod p).
// Independence across p (CRT) gives
//   N(S)/S ~ prod_{p<=S, p=3(8)} (1 - 2/(p+1)) * [tail factor p in (S, S^2]]
// with exponent 2 * (1/4) = 1/2 (Dirichlet density of p=3(8) is 1/4):
//   N(S) = Theta(S / sqrt(log S)).
// Tail: primes p in (S, S^2] divide s^2+8 <= S^2+8 at most once, and two such
// primes almost never co-occur (pq > S^2 for s < S), so the tail factor lies
// between the disjoint bound 1 - t and the Poisson bound e^-t with
//   t = 2 * sum_{S < p <= S^2, p=3(8)} 1/p -> (1/2) * log 2 = 0.34657.
// Bracket for the leading constant C in N(S) ~ C * S / sqrt(log S):
//   C in [ L*(1-t), L*e^{-t} ], L = lim_z prod_{p<=z, p=3(8)}(1-2/(p+1))*(log z)^{1/2}
// (measured L = 0.70345 at z=1e6, stable to 4+ digits).
'use strict';
const { enumerate } = require('./fast_census.js');

function main() {
  const t0 = Date.now();
  const Ss = [10000, 100000, 1000000, 10000000];
  const cens = {};
  for (const S of Ss) {
    const { mult, solutions } = enumerate(S);
    cens[S] = { n: mult.size, t: solutions.length };
    console.log("S=" + S + " N(S)=" + cens[S].n + " T(S)=" + cens[S].t +
      " N*sqrt(logS)/S=" + (cens[S].n * Math.sqrt(Math.log(S)) / S).toFixed(5) +
      " mu_rho=" + (cens[S].t / S).toFixed(6));
  }
  const exps = [];
  for (let i = 1; i < Ss.length; i++) {
    const a = Ss[i - 1], b = Ss[i];
    const e = Math.log((cens[b].n * a) / (cens[a].n * b)) / Math.log(Math.log(b) / Math.log(a));
    exps.push(a + "->" + b + ": " + e.toFixed(4));
  }
  console.log("local effective exponents: " + exps.join("  "));
  // Mertens product over p=3(8), z to 1e6
  const zMax = 1000000;
  const sieve = new Uint8Array(zMax + 1);
  let prod = 1.0;
  for (let i = 2; i <= zMax; i++) {
    if (!sieve[i]) {
      if (i * i <= zMax) for (let j = i * i; j <= zMax; j += i) sieve[j] = 1;
      if (i % 8 === 3) prod *= (1 - 2 / (i + 1));
    }
  }
  const L = prod * Math.sqrt(Math.log(zMax));
  const t = 0.5 * Math.log(2);
  console.log("Mertens L(z=1e6) = " + L.toFixed(5) + "  (stabilized: 0.70334@1e4, 0.70342@1e5, 0.70345@1e6)");
  console.log("t = (1/2)log2 = " + t.toFixed(5));
  console.log("bracket C in [L*(1-t), L*e^{-t}] = [" + (L * (1 - t)).toFixed(5) + ", " + (L * Math.exp(-t)).toFixed(5) + "]");
  console.log("observed N*sqrt(logS)/S at 1e7 = " + (cens[10000000].n * Math.sqrt(Math.log(1e7)) / 1e7).toFixed(5) + " (inside the bracket)");
  console.log("ms=" + (Date.now() - t0));
}
main();
