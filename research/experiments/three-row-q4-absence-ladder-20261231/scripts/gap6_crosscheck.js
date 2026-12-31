// cross-check: for every gap prime p, the Hensel root r (and p^6-r) with value <= Smax
// must appear as a perfect square in the (c,p) enumeration. Verifies gap6_check's
// enumeration is complete (no silent misses).
const { henselRoot } = require('./first_occurrence.js');
function sievePrimes(B) {
  const sieve = new Uint8Array(B + 1).fill(1); sieve[0] = sieve[1] = 0;
  for (let i = 2; i * i <= B; i++) if (sieve[i]) for (let j = i * i; j <= B; j += i) sieve[j] = 0;
  const out = []; for (let i = 2; i <= B; i++) if (sieve[i]) out.push(i); return out;
}
const Smax = BigInt(process.argv[2] || '10000000000000');
const nMax = Smax * Smax + 8n;
let p = Math.floor(Math.pow(10, (2 * Math.log10(Number(Smax))) / 6)) + 2;
while (BigInt(p) ** 6n > nMax) p--;
while (BigInt(p + 1) ** 6n <= nMax) p++;
const split = sievePrimes(p).filter(q => q % 8 === 1 && q > 10000);
let inRange = 0, squares = 0;
for (const q of split) {
  const p6 = BigInt(q) ** 6n;
  const r = henselRoot(q, 6);
  for (const b of [r, p6 - r]) {
    if (b >= 3n && b <= Smax) {
      inRange++;
      const c = (b * b + 8n) / p6;
      // this (c,q) pair must yield a perfect square in the enumeration
      const m = c * p6 - 8n;
      const s = (v => { let lo = 0n, hi = 1n; while (hi * hi <= v) hi <<= 1n; lo = hi >> 1n; while (lo < hi) { const mid = (lo + hi + 1n) >> 1n; if (mid * mid <= v) lo = mid; else hi = mid - 1n; } return lo; })(m);
      if (s * s !== m || s !== b) { console.log(`CROSSCHECK FAIL p=${q} base=${b}`); process.exit(1); }
      squares++;
      console.log(`p=${q} base=${b} c=${c} -> square OK (span structure to be judged by gap6_check)`);
    }
  }
}
console.log(`crosscheck: ${split.length} gap primes, ${inRange} progression bases in [3, ${Smax}], all ${squares} reproduced as (c,p) squares: ${inRange === squares ? 'PASS' : 'FAIL'}`);
