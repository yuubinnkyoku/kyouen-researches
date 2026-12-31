// gap6_check_1e15.js — direct (c,p) enumeration of the search6 gap class at Smax=1e15.
//
// Same method and output format as the published gap6_check_1e14.js (whale kit,
// three-row-q4-whale-1e14-20261231): the gap class at Smax is EXACTLY
//   { s : s^2 + 8 = c * p^6, p split (1 mod 8) in (1e4, pbound], 1 <= c <= cmax,
//     3 <= s <= Smax },  pbound = floor((Smax^2+8)^(1/6)), cmax = (Smax^2+8)/p^6.
// At Smax=1e15: pbound = 100000 (1e5^6 = 1e30 <= 1e30+8), ~2000 gap primes,
// ~5.4e7 (c,p) pairs. The only change vs the 1e14 script is the square test:
// binary-search BigInt isqrt (~4us/pair, ~220s at 1e15) is replaced by a
// float prefilter + exact BigInt confirmation (~1-2us/pair):
//   s = sqrt(c*p^6 - 8) satisfies |s - sqrt(c)*p^3| <= 1 + 3*2^-53*s
//   (sqrt correctly rounded, one product rounding, -8 correction < 1e-14),
//   so s in {floor(sf)-2 .. floor(sf)+2}, sf = Math.sqrt(c)*p^3 (p^3 <= 1e15
//   exact in double). Each candidate is confirmed by an exact BigInt
//   squaring, so the fast path can never produce a false positive or negative.
// Validation: at Smax=1e14 the output must reproduce the published
// gap6_check_1e14.txt field-for-field (878 primes, 495043 pairs, 0 spans).
//
// Mode: node gap6_check_1e15.js [Smax]   (default 1e15)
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
// ---- self-test: known span s=146335776, s^2+8 = 2^3 * 17^6 * 73 * 1519129 (mult=14) ----
(function selftest() {
  const p = 17n, c = 8n * 73n * 1519129n;
  const n = c * p ** 6n;
  const s = isqrtPublished(n - 8n);
  if (s * s !== n - 8n || s !== 146335776n) { console.error('SELFTEST FAIL: square reconstruction'); process.exit(1); }
  const { fac } = factorS(146335776);
  const info = multFromFac(fac);
  if (info.mult !== 14 || info.D !== 28 || info.S !== 0) { console.error('SELFTEST FAIL: mult recompute ' + JSON.stringify(info)); process.exit(1); }
  console.log('selftest: s=146335776 reconstructed from c*p^6, mult=14 PASS');
})();
function isqrtPublished(n) { // binary search (reference, used by the selftest only)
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

const SmaxArg = process.argv[2] || '1000000000000000';
const Smax = BigInt(SmaxArg);
const nMax = Smax * Smax + 8n;
const pbound = (() => { let p = Math.floor(Math.pow(10, (2 * Math.log10(Number(Smax))) / 6)) + 2; while (BigInt(p) ** 6n > nMax) p--; while (BigInt(p + 1) ** 6n <= nMax) p++; return p; })();
const split = sievePrimes(pbound).filter(p => p % 8 === 1 && p > 10000);
console.log(`gap6 check: Smax=${Smax} pbound=${pbound} split primes in (1e4, ${pbound}]: ${split.length}`);

const SMALL_PRIMES = sievePrimes(1000);
const found = [];
let tested = 0;
const t0 = Date.now();
for (const p of split) {
  const p6 = BigInt(p) ** 6n;
  if (p6 > nMax) break;
  const cmax = nMax / p6; // >= 1 here
  const p3 = p * p * p;   // exact in double (p <= 1e5 -> p^3 <= 1e15 < 2^53)
  for (let c = 1n; c <= cmax; c++) {
    tested++;
    const m = c * p6 - 8n;
    if (m < 9n) continue;
    // float prefilter: true s (if any) is within 2 of sf = sqrt(c)*p^3
    const sf = Math.sqrt(Number(c)) * p3;
    let base = Math.floor(sf);
    let hit = false, s = 0n;
    for (let d = -2; d <= 2; d++) {
      const cand = base + d;
      if (cand < 3) continue;
      const cb = BigInt(cand);
      if (cb * cb === m) { hit = true; s = cb; break; }
    }
    if (!hit) continue;
    if (s > Smax) continue;
    // full structure check: s^2+8 = c * p^6, factorization known
    const fac = []; // [prime, exponent] with primes as BigInt
    let rest = c;
    for (const q of SMALL_PRIMES) { let e = 0; while (rest % BigInt(q) === 0n) { rest /= BigInt(q); e++; } if (e) fac.push([BigInt(q), e]); }
    if (rest !== 1n) {
      if (rest > 1n && rest <= 1000000n) { fac.push([rest, 1]); } // c <= ~1e6: residue is 1 or a single prime > 1000
      else { console.error(`cofactor residue c=${c} p=${p}: ${rest}`); process.exit(1); }
    }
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
console.log(`(timing: ${((Date.now() - t0) / 1000).toFixed(1)} s; deterministic; fast square test = float prefilter + exact BigInt confirm)`);
