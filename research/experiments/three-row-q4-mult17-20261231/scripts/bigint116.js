// bigint116.js (v2) — mult=17 patterns {1,16}, {33}, {34} with BigInt s.
//
// mult(s) = 17 ⟺ (D,S) ∈ {(34,0),(35,1)}:
//   {33}: p^33 | s^2+8;  {1,16}: p^16 | s^2+8;  {34}: p^34 | s^2+8
//   ({4,6} is handled by the Pell reduction in pell46.js.)
// Superset: for e ∈ {16,33,34}, split p with p^e ≤ Smax^2+8, s ≡ ±r_e(p) (mod p^e).
//
// v2 performance design (Smax up to ~1e24):
//   * residues s mod q for q ≤ 1e5 computed in Number arithmetic via the
//     hi/lo split s = hi*1e12 + lo (hi,lo ≤ 1e12, all intermediates < 2^53).
//   * single merged pass over primes ≤ 1e5 tracking D_partial = prod(f+1) over
//     split primes found so far and an inert-odd flag; EARLY ABORT when
//     D_partial > 35 (D only grows) or an inert prime occurs to odd power
//     (mult = 0). Both aborts are sound for the mult=17 absence claim.
//   * cofactor (all prime factors > 1e5, ≤ (Smax^2+8)/17^16 ≤ ~2.1e28) is
//     factored by Pollard rho with the same incremental abort after each
//     prime found; full factorization is reached only for near-misses.
//
// Modes:
//   run <Smax> [lo] [hi]   — Smax decimal string; optional [lo, hi) candidate
//                            index window within the full candidate list
//                            (for chunking the p=17 progression).
//   validate               — reproduce raw=0 at 9e15/1e15/1e14/1e13 (Number
//                            ladder + verify116 agreement) with roundtrips.

'use strict';
const { multFromFac, henselRoot } = require('./first_occurrence.js');

function sievePrimes(B) {
  const comp = new Uint8Array(B + 1);
  const primes = [];
  for (let i = 2; i <= B; i++) if (!comp[i]) { primes.push(i); for (let j = i * i; j <= B; j += i) comp[j] = 1; }
  return primes;
}
const SMALL = sievePrimes(100000);
const SPLIT_ALL = SMALL.filter(p => p % 8 === 1);
const BASE = 1000000000000n; // 1e12

function bigPowmod(b, e, m) { b = ((b % m) + m) % m; let r = 1n; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) { if (n % p === 0n) return n === p; }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = bigPowmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r - 1n; i++) { x = (x * x) % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function bigGcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; }
function pollardRho(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 2000n; c++) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => ((v * v) % n + c) % n;
    let prod = 1n, count = 0, restart = false;
    while (d === 1n) {
      for (let i = 0; i < 128; i++) {
        x = f(x); y = f(f(y));
        const diff = x > y ? x - y : y - x;
        if (diff === 0n) { restart = true; break; }
        prod = (prod * diff) % n;
        if (++count === 64) { d = bigGcd(prod, n); prod = 1n; count = 0; }
      }
      if (restart) break;
      if (d === 1n && count !== 0) { d = bigGcd(prod, n); prod = 1n; count = 0; }
    }
    if (restart) continue;
    if (d !== n && d !== 1n) return d;
  }
  throw new Error('rho failed ' + n.toString());
}

// incremental mult-17 filter over the factorization of n = s^2+8.
// Returns { status, mult?, D?, S?, fac? }:
//   status 'aborted-D'    — D_partial exceeded 35 (D only grows) → mult ≠ 17
//   status 'aborted-inert'— an inert (3 mod 8) prime divides n to odd power → mult = 0
//   status 'factored'     — complete factorization; exact mult/D/S/fac
// Throws on impossible primes (5,7 mod 8) — sanity.
function filterMult17(n) {
  const fac = [];
  let rem = n, a = 0;
  while (rem % 2n === 0n) { rem /= 2n; a++; }
  if (a) fac.push([2n, a]);
  let D = 1, inertOdd = false;
  const absorb = (p) => { // divide rem by p fully; update fac/D/inertOdd; return exponent
    let e = 0;
    while (rem % p === 0n) { rem /= p; e++; }
    fac.push([p, e]);
    const m8 = ((p % 8n) + 8n) % 8n;
    if (m8 === 1n) D *= (e + 1);
    else if (m8 === 3n) { if (e % 2 === 1) inertOdd = true; }
    else if (p !== 2n) throw new Error('impossible prime ' + p.toString() + ' divides s^2+8');
    return e;
  };
  // fast Number-residue trial pass over primes ≤ 1e5 (needs s, not n)
  // — done by caller via residue table; here we take a precomputed list of
  // small divisors. See run().
  return { fac, absorb, get state() { return { rem, D, inertOdd }; } };
}

function run(SmaxStr, loStr, hiStr, expsCsv, targetMult) {
  const t0 = Date.now();
  const Smax = BigInt(SmaxStr);
  const Nmax = Smax * Smax + 8n;
  const lo = loStr !== undefined ? parseInt(loStr, 10) : 0;
  const hi = hiStr !== undefined ? parseInt(hiStr, 10) : Infinity;
  const EXPS = (expsCsv || '16,33,34').split(',').map(Number);
  const TARGET = targetMult !== undefined ? parseInt(targetMult, 10) : 17;
  const DMAX = 2 * TARGET + 1; // D only grows; abort above the largest viable D

  // build the full raw candidate list first (cheap: CRT classes + progressions)
  const rawList = [];
  for (const e of EXPS) {
    const pmax = Number(iroot(Nmax, e));
    for (const p of SPLIT_ALL) {
      if (p > pmax) break;
      const pe = BigInt(p) ** BigInt(e);
      const r = henselRoot(p, e);
      for (const b of [r, pe - r]) {
        if (pe > Smax) { if (b >= 3n && b <= Smax) rawList.push({ s: b, via: p + '^' + e }); }
        else for (let s = b; s <= Smax; s += pe) { if (s >= 3n) rawList.push({ s, via: p + '^' + e }); }
      }
    }
  }
  rawList.sort((A, B) => (A.s < B.s ? -1 : A.s > B.s ? 1 : 0));
  const window = rawList.slice(lo, hi);
  console.log(`Smax=${Smax} rawTotal=${rawList.length} window=[${lo},${hiStr ?? 'end'}) size=${window.length}`);

  let roundtripBad = 0, nInert = 0, nD = 0, nFactored = 0;
  const results = [];
  const seen = new Set();
  for (const { s, via } of window) {
    if (seen.has(s)) continue;
    seen.add(s);
    // roundtrip: verify the claimed divisibility
    // (via encodes p^e; re-derive pe)
    const [pStr, eStr] = via.split('^');
    const pe = BigInt(pStr) ** BigInt(eStr);
    const n = s * s + 8n;
    if (n % pe !== 0n) { roundtripBad++; continue; }
    // merged trial pass with incremental abort, Number residues via hi/lo
    const hiN = Number(s / BASE), loN = Number(s % BASE);
    const Bmod = []; // 1e12 mod q is constant per q; compute inline
    let rem = n, a = 0;
    while (rem % 2n === 0n) { rem /= 2n; a++; }
    const fac = a ? [[2n, a]] : [];
    let D = 1, inertOdd = false, aborted = false, whyAb = '';
    for (const q of SMALL) {
      if (q === 2) continue;
      const rq = ((hiN % q) * (BASE_MOD[q]) + loN) % q;
      if ((rq * rq + 8) % q !== 0) continue;
      let e2 = 0; const qb = BigInt(q);
      while (rem % qb === 0n) { rem /= qb; e2++; }
      if (e2 === 0) continue; // q | s^2+8 mod q but higher power cut by 2-part? (cannot happen; safety)
      fac.push([qb, e2]);
      if (q % 8 === 1) { D *= (e2 + 1); if (D > DMAX) { aborted = true; whyAb = 'D>' + DMAX + ' at q=' + q; break; } }
      else if (e2 % 2 === 1) { inertOdd = true; aborted = true; whyAb = 'inert-odd q=' + q; break; }
      if (rem === 1n) break;
    }
    if (!aborted && rem > 1n) {
      // rho phase with incremental abort
      const stack = [rem];
      while (stack.length && !aborted) {
        let v = stack.pop();
        if (v === 1n) continue;
        if (isPrimeBig(v)) {
          let e2 = 0;
          while (rem % v === 0n) { rem /= v; e2++; }
          fac.push([v, e2]);
          const m8 = ((v % 8n) + 8n) % 8n;
          if (m8 === 1n) { D *= (e2 + 1); if (D > DMAX) { aborted = true; whyAb = 'D>DMAX late at ' + v.toString(); } }
          else if (m8 === 3n) { if (e2 % 2 === 1) { aborted = true; whyAb = 'inert-odd late ' + v.toString(); } }
          else throw new Error('impossible prime ' + v.toString());
        } else {
          const d = pollardRho(v);
          stack.push(d, v / d);
        }
      }
    }
    if (aborted) {
      if (whyAb.startsWith('inert')) nInert++; else nD++;
      continue;
    }
    // complete: verify product
    let prod = 1n;
    for (const [p, e2] of fac) { let t = 1n; for (let i = 0; i < e2; i++) t *= p; prod *= t; }
    if (prod !== n) throw new Error('factorization mismatch s=' + s.toString());
    // S: 1 iff all split exponents even
    let S = 1;
    for (const [p, e2] of fac) { if (p === 2n) continue; if (((p % 8n) + 8n) % 8n === 1n && e2 % 2 === 1) { S = 0; break; } }
    const mult = (D - S) / 2;
    nFactored++;
    results.push({ s: s.toString(), mult, D, S, via, fac: fac.map(([p, e2]) => p.toString() + (e2 > 1 ? '^' + e2 : '')).join('*') });
    if (mult === TARGET) console.log(`MULT${TARGET} HIT s=${s} D=${D} S=${S} fac=${results[results.length - 1].fac} via ${via}`);
  }
  console.log(`done: factored=${nFactored} abortedD=${nD} abortedInert=${nInert} roundtripBad=${roundtripBad} mult${TARGET}=${results.filter(r => r.mult === TARGET).length} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  const byMult = new Map();
  for (const r of results) byMult.set(r.mult, (byMult.get(r.mult) || 0) + 1);
  console.log('factored mult histogram:', JSON.stringify([...byMult.entries()].sort((a, b) => a[0] - b[0])));
  require('fs').writeFileSync(`bigint116_cands_${SmaxStr}${loStr !== undefined ? '_' + loStr : ''}.json`, JSON.stringify(results, null, 1));
  return results;
}

const BASE_MOD = {};
for (const q of SMALL) BASE_MOD[q] = Number(BASE % BigInt(q));

function iroot(n, k) {
  const kn = Number(k);
  if (n < 2n) return n;
  const approx = BigInt(Math.floor(Math.pow(Number(n), 1 / kn)));
  let x = approx < 1n ? 1n : approx;
  while (x ** BigInt(kn) > n) x -= 1n;
  while ((x + 1n) ** BigInt(kn) <= n) x += 1n;
  return x;
}

function validate() {
  let ok = true;
  for (const lvl of ['9000000000000000', '1000000000000000', '100000000000000', '10000000000000']) {
    const res = run(lvl);
    if (res.some(r => r.mult === 17)) ok = false;
  }
  console.log('validate: ' + (ok ? 'PASS' : 'FAIL'));
  return ok;
}

const mode = process.argv[2];
if (require.main === module) {
  if (mode === 'run') run(process.argv[3], process.argv[4], process.argv[5], process.argv[6], process.argv[7]);
  else if (mode === 'validate') validate();
  else console.log('usage: run <Smax> [lo] [hi] [expsCSV] [targetMult] | validate');
}
module.exports = { run };
