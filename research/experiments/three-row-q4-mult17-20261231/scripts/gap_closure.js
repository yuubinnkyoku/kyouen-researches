// gap_closure.js — close the search6 coverage gap at Smax=1e13 (K8270 erratum).
//
// The published search6 at Smax=1e13 enumerated split primes p <= 1e4 (hard cap
// pmax=1e4 in first_occurrence.js), but exhaustiveness of "some split p with
// p^6 | s^2+8" at Smax requires p <= (Smax^2+8)^(1/6) = 21544 at 1e13.
// This script enumerates ALL split primes p in (1e4, 21544], lifts the Hensel
// roots of r^2 = -8 to p^6, and lists every candidate s <= 1e13 on those
// progressions (at most 2 per prime, since p^6 > 1e24 > Smax).
// Any hit is fully factored and its mult computed.
// Expected: 0 candidates (probability argument), but this makes the
// absence claims at 1e13 rigorous instead of heuristic.

'use strict';
const { factorS, multFromFac, henselRoot } = require('./first_occurrence.js');

const Smax = 1e13;
const pbound = Math.floor(Math.pow(Smax * Smax + 8, 1 / 6));
console.log(`Smax=${Smax.toExponential(2)}  pbound=(Smax^2+8)^(1/6)=${pbound}  published cap was 10000`);

// sieve to pbound
function sievePrimes(B) {
  const comp = new Uint8Array(B + 1);
  const primes = [];
  for (let i = 2; i <= B; i++) {
    if (!comp[i]) { primes.push(i); for (let j = i * i; j <= B && j >= 0; j += i) comp[j] = 1; }
  }
  return primes;
}
const gapPrimes = sievePrimes(pbound).filter(p => p % 8 === 1 && p > 10000);
console.log(`split primes in (10000, ${pbound}]: ${gapPrimes.length}`);

const hits = [];
let checked = 0;
for (const p of gapPrimes) {
  const r = henselRoot(p, 6);           // BigInt in [0, p^6)
  const pk = BigInt(p) ** 6n;
  for (const cand of [r, pk - r]) {
    if (cand >= 3n && cand <= BigInt(Smax)) {
      checked++;
      const s = Number(cand);
      const { n, fac } = factorS(s);
      const { mult, D, S, inertOdd } = multFromFac(fac);
      const fmt = fac.map(([q, e]) => q.toString() + (e > 1 ? '^' + e : '')).join(' * ');
      console.log(`HIT p=${p} s=${s}  s^2+8=${fmt}  mult=${mult} D=${D} S=${S} inertOdd=${inertOdd}`);
      hits.push({ p, s, mult, fac: fmt });
    }
  }
}
console.log(`gap candidates <= ${Smax.toExponential(2)}: ${checked} (expected ~0; probability ~2e13/p^6 per prime)`);
console.log(checked === 0
  ? 'GAP CLOSED: no candidate s <= 1e13 exists on any split-prime p^6 progression with p in (1e4, 21544].'
  : `GAP CLOSED with ${hits.length} hit(s) — see above; absence claims at 1e13 must be re-examined.`);
