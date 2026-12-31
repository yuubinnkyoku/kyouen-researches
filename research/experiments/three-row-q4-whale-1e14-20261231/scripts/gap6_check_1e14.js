// gap6_check.js — closes the pmax=1e4 gap in the published search6@1e13 scan
// (first_occurrence.js, kit three-row-q4-mult-first-occurrence-20261231, K8270).
//
// THE GAP
//   search6 enumerates candidates via Hensel progressions on split primes p with
//   p^6 | s^2+8, but hardcodes pmax = 10^4 (plist = p <= min(10^4, pbound)).
//   At Smax = 1e13 the true pbound is floor((1e26+8)^(1/6)) = 21544, so split
//   primes p in (10^4, 21544] were never scanned. The published claim
//   "exhaustive for every forced mult whose first occurrence is <= Smax" is
//   therefore unproven at Smax = 1e13 for spans whose ONLY f>=6 split prime
//   lies in that range. (Valid for Smax <= 1e12, where pbound <= 10^4.)
//
// WHY THE GAP CLASS IS TINY (and exactly enumerable)
//   Take s <= 1e13 with a split prime p in (10^4, 21544], p^6 | s^2+8.
//   - v_p(s^2+8) = 6 exactly: p^7 > 1e28 > s^2+8.
//   - No other prime q has q^6 | s^2+8: q^6 * p^6 >= 17^6 * (10^4)^6 > 2.4e31 > 1e26.
//   - So s^2+8 = c * p^6 with cofactor c = (s^2+8)/p^6 <= (1e26+8)/(10009^6) < 100.
//   Conversely every solution of s^2+8 = c*p^6 (p split in (1e4,21544], 1<=c<=99,
//   s <= 1e13) is a gap element: it has p^6 | s^2+8 with p > 1e4, and it cannot
//   be in search6's candidate set (no q <= 1e4 with q^6 | s^2+8, as shown).
//   => the gap set is EXACTLY { s : s^2 + 8 = c * p^6, p split in (1e4,21544],
//      1 <= c <= 99, 3 <= s <= 1e13 }, enumerable in ~1900 * 99 square tests.
//
// Mode: node gap6_check.js [Smax]   (default 1e13; also self-test on a known span)
'use strict';
const { factorS, multFromFac } = require('./first_occurrence.js');

function sievePrimes(B) {
  const sieve = new Uint8Array(B + 1).fill(1);
  sieve[0] = sieve[1] = 0;
  for (let i = 2; i * i <= B; i++) if (sieve[i]) for (let j = i * i; j <= B; j += i) sieve[j] = 0;
  const out = [];
  for (let i = 2; i <= B; i++) if (sieve[i]) out.push(i);
  return out;
}
function isqrtBig(n) { // binary search, n >= 0
  if (n < 2n) return n;
  let lo = 0n, hi = 1n;
  while (hi * hi <= n) hi <<= 1n;
  lo = hi >> 1n;
  while (lo < hi) {
    const mid = (lo + hi + 1n) >> 1n;
    if (mid * mid <= n) lo = mid; else hi = mid - 1n;
  }
  return lo;
}

// ---- self-test: known span s=146335776, s^2+8 = 2^3 * 17^6 * 73 * 1519129 (mult=14) ----
(function selftest() {
  const p = 17n, c = 8n * 73n * 1519129n;
  const n = c * p ** 6n;
  const s = isqrtBig(n - 8n);
  if (s * s !== n - 8n || s !== 146335776n) { console.error('SELFTEST FAIL: square reconstruction'); process.exit(1); }
  const { fac } = factorS(146335776); // factors s^2+8 completely
  const info = multFromFac(fac);
  if (info.mult !== 14 || info.D !== 28 || info.S !== 0) { console.error('SELFTEST FAIL: mult recompute ' + JSON.stringify(info)); process.exit(1); }
  console.log('selftest: s=146335776 reconstructed from c*p^6, mult=14 PASS');
})();

const SmaxArg = process.argv[2] || '10000000000000';
const Smax = BigInt(SmaxArg);
const nMax = Smax * Smax + 8n;
const pbound = (() => { let p = Math.floor(Math.pow(10, (2 * Math.log10(Number(Smax))) / 6)) + 2; while (BigInt(p) ** 6n > nMax) p--; while (BigInt(p + 1) ** 6n <= nMax) p++; return p; })();
const split = sievePrimes(pbound).filter(p => p % 8 === 1 && p > 10000);
console.log(`gap6 check: Smax=${Smax} pbound=${pbound} split primes in (1e4, ${pbound}]: ${split.length}`);

const found = [];
let tested = 0;
for (const p of split) {
  const p6 = BigInt(p) ** 6n;
  if (p6 > nMax) break;
  const cmax = nMax / p6; // >= 1 here
  for (let c = 1n; c <= cmax; c++) {
    tested++;
    const n = c * p6;
    const m = n - 8n;
    if (m < 9n) continue;
    const s = isqrtBig(m);
    if (s * s !== m) continue;
    if (s < 3n || s > Smax) continue;
    // full structure check: s^2+8 = c * p^6, factorization known
    const fac = []; // [prime, exponent] with primes as BigInt strings
    let rest = c;
    for (const q of sievePrimes(1000)) { let e = 0; while (rest % BigInt(q) === 0n) { rest /= BigInt(q); e++; } if (e) fac.push([BigInt(q), e]); }
    if (rest !== 1n) { console.error(`cofactor residue c=${c} p=${p}: ${rest}`); process.exit(1); }
    fac.push([BigInt(p), 6]);
    fac.sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0));
    // span criterion: every 3 mod 8 prime at even exponent
    let isSpan = true;
    for (const [q, e] of fac) if (q % 8n === 3n && e % 2 === 1) { isSpan = false; break; }
    const v2 = fac.filter(([q]) => q === 2n)[0]?.[1] ?? 0;
    // D/S/mult
    let D = 1n, allEven = true;
    for (const [q, e] of fac) {
      if (q === 2n || q % 8n === 3n) continue;
      D *= BigInt(e + 1);
      if (e % 2 === 1) allEven = false;
    }
    const S = allEven ? 1 : 0;
    const mult = (D - BigInt(S)) / 2n;
    found.push({ s, p, c: Number(c), isSpan, v2, D, S, mult: Number(mult), fac });
    console.log(`FOUND s=${s} p=${p} c=${c} span=${isSpan} v2=${v2} D=${D} S=${S} mult=${mult} fac=${fac.map(([q, e]) => `${q}^${e}`).join(' * ')}`);
  }
}
console.log(`tested ${tested} (c,p) pairs; spans found: ${found.length}`);
const spans = found.filter(f => f.isSpan);
if (spans.length === 0) {
  console.log(`RESULT: gap class EMPTY at Smax=${Smax}. search6@${Smax}'s pmax=1e4 cap causes no missed spans;`);
  console.log(`the F=6 ladder mults' absence bound <= ${Smax} is now certified exhaustive (with the published scan + this check).`);
} else {
  console.log(`RESULT: ${spans.length} gap spans exist! These were MISSED by search6@${Smax}:`);
  for (const f of spans) console.log(`  s=${f.s} mult=${f.mult} (s<=Smax: ${f.s <= Smax})`);
}
