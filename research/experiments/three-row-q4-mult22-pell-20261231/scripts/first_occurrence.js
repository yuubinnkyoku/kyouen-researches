// first_occurrence.js — exhaustive first-occurrence search for "forced" mult values
// (mult values not achievable with all split exponents f <= 5).
//
// Kit: three-row-q4-mult-first-occurrence-20261231 (fast lane, declared in commit 9bbcc7d4).
//
// Math background (K8268, K8269):
//   For a span s (a losing position of the 3-row q=4 game on width s), the number of
//   winning moves mult(s) satisfies the closed form
//       mult(s) = (D - S) / 2,   D = prod_{p | s^2+8, p = 1 mod 8} (f_p + 1),
//       S = 1 if all split exponents are even, else 0.
//   (Primes 5,7 mod 8 must divide s^2+8 to an even power for a span to exist.)
//   mult is a product of (f_i + 1) over split primes (minus the self-conjugate count S),
//   i.e. mult corresponds to a multiset {f_i} of split exponents.
//   A value m is achievable with all f <= 5 iff (2m is 5-smooth) or (2m+1 = 3^a * 5^b).
//   A "forced" m (not achievable with f <= 5) requires some split exponent f >= 6,
//   hence some split prime p with p^6 | s^2 + 8 (or p^10 for mult=11's patterns).
//
// Modes:
//   classify  — list forced mult values up to a bound with their K_min (min possible max f)
//   search6   — exhaustive scan of ALL candidates s <= Smax having some split p <= 10^4
//               with p^6 | s^2+8. Exhaustive for every forced mult whose first occurrence
//               is <= Smax (since any forced mult's winner has p^6 | s^2+8 with
//               p^6 <= s^2+8 <= Smax^2+8, p <= 10^4).
//   search11  — exhaustive scan of ALL candidates s <= Smax having some split p <= 10^3
//               with p^10 | s^2+8. Exhaustive for mult=11 first occurrence <= Smax
//               (patterns {1,10},{21},{22} all contain f >= 10).
//   validate  — cross-validation gates (Hensel progressions vs direct scan)
//
// All arithmetic on s^2+8 uses BigInt; s itself is a Number (exact for s <= 2^53).

'use strict';

// ---------------- small Number utilities ----------------
function powmod(b, e, m) {
  b %= m; let r = 1;
  while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e = Math.floor(e / 2); }
  return r;
}
function isPrimeNum(n) {
  if (n < 2) return false;
  for (const p of [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]) {
    if (n % p === 0) return n === p;
  }
  let d = n - 1, r = 0;
  while (d % 2 === 0) { d /= 2; r++; }
  for (const a of [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]) {
    let x = powmod(a, d, n);
    if (x === 1 || x === n - 1) continue;
    let ok = false;
    for (let i = 0; i < r - 1; i++) { x = (x * x) % n; if (x === n - 1) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
// Tonelli-Shanks: sqrt of a mod odd prime p (a is a QR mod p)
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  if (p === 2) return a;
  if (powmod(a, (p - 1) / 2, p) !== 1) throw new Error('not a QR: ' + a + ' mod ' + p);
  if (p % 4 === 3) return powmod(a, (p + 1) / 4, p);
  let q = p - 1, e = 0;
  while (q % 2 === 0) { q /= 2; e++; }
  let z = 2;
  while (powmod(z, (p - 1) / 2, p) !== p - 1) z++;
  let y = powmod(z, q, p), x = powmod(a, (q + 1) / 2, p), w = powmod(a, q, p);
  let m = e;
  while (w !== 1) {
    let i = 0, t = w;
    while (t !== 1) { t = (t * t) % p; i++; }
    let yy = y;
    for (let j = 0; j < m - i - 1; j++) yy = (yy * yy) % p;
    x = (x * yy) % p; y = (yy * yy) % p; w = (w * y) % p; m = i;
  }
  return x;
}
function sievePrimes(B) {
  const comp = new Uint8Array(B + 1);
  const primes = [];
  for (let i = 2; i <= B; i++) {
    if (!comp[i]) { primes.push(i); for (let j = i * i; j <= B && j >= 0; j += i) comp[j] = 1; }
  }
  return primes;
}

// ---------------- BigInt utilities ----------------
function bigPowmod(b, e, m) {
  b = ((b % m) + m) % m; let r = 1n;
  while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; }
  return r;
}
function bigInv(a, p) { return bigPowmod(a, p - 2n, p); } // p odd prime
function isqrtBig(n) {
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n))));
  if (x < 1n) x = 1n;
  while (true) {
    const y = (x + n / x) >> 1n;
    if (y >= x) break;
    x = y;
  }
  while (x * x > n) x -= 1n;
  while ((x + 1n) * (x + 1n) <= n) x += 1n;
  return x;
}
function isSquareBig(n) { if (n < 0n) return false; const r = isqrtBig(n); return r * r === n; }
function bigGcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; }

// Miller-Rabin, BigInt, strong bases (deterministic < 3.3e24 with first 13)
const MR_BASES = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n];
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n]) {
    if (n % p === 0n) return n === p;
  }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of MR_BASES) {
    let x = bigPowmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r - 1n; i++) { x = (x * x) % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
// Pollard-Brent rho
function pollardRho(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 100n; c++) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => ((v * v) % n + c) % n;
    // batched gcd
    let prod = 1n, count = 0;
    while (d === 1n) {
      for (let i = 0; i < 128; i++) {
        x = f(x); y = f(f(y));
        const diff = x > y ? x - y : y - x;
        if (diff === 0n) { d = bigGcd(prod, n); if (d === 1n) { c++; x = 2n; y = 2n; prod = 1n; count = 0; } break; }
        prod = (prod * diff) % n;
        if (++count === 64) { d = bigGcd(prod, n); prod = 1n; count = 0; }
      }
      if (d === 1n && count !== 0) { d = bigGcd(prod, n); prod = 1n; count = 0; }
    }
    if (d !== n) return d;
  }
  throw new Error('rho failed on ' + n.toString());
}
function factorBig(m) { // -> array of prime factors with multiplicity (sorted)
  const out = [];
  const stack = [m];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isPrimeBig(v)) { out.push(v); continue; }
    if (isSquareBig(v)) { const r = isqrtBig(v); stack.push(r, r); continue; }
    let d = pollardRho(v);
    stack.push(d, v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}

// ---------------- factorization of n = s^2 + 8 ----------------
const TRIAL_BOUND = 100000;
const ALL_SMALL = sievePrimes(TRIAL_BOUND);
const SPLIT_SMALL = ALL_SMALL.filter(p => p % 8 === 1);   // 1 mod 8
const INERT_SMALL = ALL_SMALL.filter(p => p % 8 === 3);   // 3 mod 8 (must appear to even power)

function factorS(s) {
  // full factorization of s^2+8 for Number s (s <= 2^53). Throws if a 5,7(8) prime divides.
  const n = BigInt(s) * BigInt(s) + 8n;
  const fac = [];
  let rem = n;
  // 2-part
  let a = 0;
  while (rem % 2n === 0n) { rem /= 2n; a++; }
  if (a) fac.push([2n, a]);
  // trial division by small primes, using Number residue check (exact for s <= 2^53)
  for (const p of ALL_SMALL) {
    if (p === 2) continue;
    const r = s % p;
    if ((r * r + 8) % p !== 0) continue;
    let e = 0; const pb = BigInt(p);
    while (rem % pb === 0n) { rem /= pb; e++; }
    if (e) fac.push([pb, e]);
    if (rem === 1n) break;
  }
  // leftover: all prime factors > 1e5
  if (rem > 1n) {
    for (const p of factorBig(rem)) {
      let e = 0;
      while (rem % p === 0n) { rem /= p; e++; }
      fac.push([p, e]);
    }
  }
  // verify product
  let prod = 1n;
  for (const [p, e] of fac) { let t = 1n; for (let i = 0; i < e; i++) t *= p; prod *= t; }
  if (prod !== n) throw new Error('factorization product mismatch for s=' + s);
  // residue sanity: only 2 and primes 1,3 mod 8 may divide s^2+8
  for (const [p] of fac) {
    if (p === 2n) continue;
    const m8 = p % 8n;
    if (m8 !== 1n && m8 !== 3n) throw new Error('impossible prime ' + p.toString() + ' divides s^2+8 for s=' + s);
  }
  fac.sort((A, B) => (A[0] < B[0] ? -1 : A[0] > B[0] ? 1 : 0));
  return { n, fac };
}

function multFromFac(fac) {
  // closed form mult = (D - S)/2 ; returns {mult, D, S, inertOdd}
  let D = 1, allEven = true, inertOdd = false;
  for (const [p, e] of fac) {
    if (p === 2n) continue;
    const m8 = p % 8n;
    if (m8 === 1n) { D *= (e + 1); if (e & 1) allEven = false; }
    else { if (e & 1) inertOdd = true; }
  }
  if (inertOdd) return { mult: 0, D, S: 0, inertOdd: true };
  const S = allEven ? 1 : 0;
  const d2 = D - S;
  if (d2 % 2 !== 0) throw new Error('D-S odd, fac=' + JSON.stringify(fac.map(x => [x[0].toString(), x[1]])));
  return { mult: d2 / 2, D, S, inertOdd: false };
}

// ---------------- achievability classification ----------------
function is5Smooth(m) { let v = m; for (const p of [2, 3, 5]) while (v % p === 0) v /= p; return v === 1; }
function is35Power(m) { // m = 3^a * 5^b, m >= 3
  let v = m; while (v % 3 === 0) v /= 3; while (v % 5 === 0) v /= 5; return v === 1;
}
function isAchievableF5(m) {
  return is5Smooth(2 * m) || is35Power(2 * m + 1);
}
// enumerate all patterns (multisets {f_i}) of a forced mult m, and K_min = min max f.
// patterns come from: D = 2m (S=0) as product of (f+1), f >= 1; or D = 2m+1 (S=1) all f even.
function patternsOf(m) {
  const pats = [];
  // factorizations of D into factors >= 2 (order-free, with repetition): each factor = f+1
  const enumFactorizations = (D, minFactor, acc) => {
    if (D === 1) { pats.push({ S: null, fs: acc.slice() }); return; }
    for (let f = minFactor; f <= D; f++) {
      if (D % f !== 0) continue;
      acc.push(f - 1);
      enumFactorizations(D / f, f, acc);
      acc.pop();
    }
  };
  // S=0 side: D = 2m, factors >= 2 (f >= 1)
  enumFactorizations(2 * m, 2, []);
  const p0 = pats.splice(0);
  // S=1 side: D = 2m+1 odd, factors odd >= 3 (f even >= 2)
  const enumOdd = (D, minFactor, acc) => {
    if (D === 1) { pats.push({ S: 1, fs: acc.slice() }); return; }
    for (let f = minFactor; f <= D; f += 2) {
      if (D % f !== 0) continue;
      acc.push(f - 1);
      enumOdd(D / f, f, acc);
      acc.pop();
    }
  };
  if (2 * m + 1 > 1) enumOdd(2 * m + 1, 3, []);
  return p0.concat(pats);
}
function forcedInfo(m) {
  const achievable = isAchievableF5(m);
  if (achievable) return { m, achievable: true };
  const pats = patternsOf(m);
  if (pats.length === 0) throw new Error('mult=' + m + ' has no pattern at all?! (should not happen)');
  let kmin = Infinity, best = null;
  for (const pat of pats) {
    const mx = Math.max(...pat.fs);
    if (mx < kmin) { kmin = mx; best = pat; }
  }
  return { m, achievable: false, kmin, bestPattern: best.fs.slice().sort((a, b) => a - b), nPatterns: pats.length };
}

// ---------------- Hensel roots and candidate progressions ----------------
function henselRoot(p, k) {
  // BigInt r in [0, p^k) with r^2 = -8 (mod p^k), p a Number prime = 1 mod 8.
  let r = BigInt(sqrtModP(((-8) % p + p) % p, p));
  let pj = BigInt(p);
  for (let j = 1; j < k; j++) {
    const num = (BigInt(-8) - r * r) / pj; // divisible by p^j
    const t = ((num % BigInt(p)) * bigInv((2n * r) % BigInt(p), BigInt(p))) % BigInt(p);
    r = r + t * pj;
    pj *= BigInt(p);
  }
  r = ((r % pj) + pj) % pj;
  return r;
}
function addProgressions(set, p, k, Smax) {
  // all s in [3, Smax] with p^k | s^2+8: s = r + j p^k and s = p^k - r + j p^k
  const pk = BigInt(p) ** BigInt(k);
  const Sb = BigInt(Smax);
  const bases = [];
  const r = henselRoot(p, k);
  bases.push(r, pk - r);
  if (pk <= Sb) {
    const step = Number(pk); // exact since pk <= Smax <= 2^53
    for (const b of bases) {
      const b0 = Number(b);
      for (let s = b0; s <= Smax; s += step) if (s >= 3) set.add(s);
    }
  } else {
    for (const b of bases) if (b >= 3n && b <= Sb) set.add(Number(b));
  }
}

// ---------------- main search ----------------
function search(mode, Smax) {
  // mode 'search6': split p <= 1e4 with p^6 | s^2+8  (exhaustive for forced mults at Smax)
  // mode 'search11': split p <= 1e3 with p^10 | s^2+8 (exhaustive for mult=11 at Smax)
  const k = mode === 'search11' ? 10 : 6;
  const pmax = mode === 'search11' ? 1000 : 10000;
  const pbound = Math.floor(Math.pow(Smax * Smax + 8, 1 / k)); // p^k <= Smax^2+8
  const plist = SPLIT_SMALL.filter(p => p <= Math.min(pmax, pbound));
  const set = new Set();
  for (const p of plist) addProgressions(set, p, k, Smax);
  const cands = [...set].sort((a, b) => a - b);
  console.log(`[${mode}] Smax=${Smax.toExponential(2)} split primes p<=${Math.min(pmax, pbound)} (k=${k}): ${plist.length} primes, ${cands.length} candidates`);

  const results = [];
  let survivors = 0;
  for (const s of cands) {
    // Phase A: fast inert reject using Number arithmetic (inert primes in increasing order)
    let reject = false;
    for (const q of INERT_SMALL) {
      const r = s % q;
      if ((r * r + 8) % q === 0) {
        // q divides n; check full parity with BigInt
        let v = 0; let nn = BigInt(s) * BigInt(s) + 8n; const qb = BigInt(q);
        while (nn % qb === 0n) { nn /= qb; v++; }
        if (v % 2 === 1) { reject = true; break; }
      }
    }
    if (reject) continue;
    survivors++;
    const { n, fac } = factorS(s);
    const { mult, D, S } = multFromFac(fac);
    results.push({ s, n, fac, mult, D, S });
  }
  console.log(`[${mode}] inert-filter survivors fully factored: ${survivors}`);
  return results;
}

// ---------------- reporting ----------------
function fmtFac(fac) {
  return fac.map(([p, e]) => p.toString() + (e > 1 ? '^' + e : '')).join(' * ');
}
function splitInert(fac) {
  const sp = [], inr = [];
  let a2 = 0;
  for (const [p, e] of fac) {
    if (p === 2n) { a2 = e; continue; }
    if (p % 8n === 1n) sp.push([p, e]); else inr.push([p, e]);
  }
  return { a2, sp, inr };
}

// ---------------- CLI ----------------
if (require.main === module) {
const mode = process.argv[2];
if (mode === 'classify') {
  const M = parseInt(process.argv[3] || '200');
  const forced = [], free = [];
  for (let m = 1; m <= M; m++) {
    const info = forcedInfo(m);
    if (info.achievable) free.push(m); else forced.push(info);
  }
  console.log('achievable with all f<=5 (up to ' + M + '): ' + free.join(', '));
  console.log('FORCED mult values (need some f>=6):');
  for (const f of forced) {
    console.log(`  m=${f.m}: K_min=${f.kmin} bestPattern={${f.bestPattern.join(',')}} (${f.nPatterns} patterns)`);
  }
  console.log(`forced count: ${forced.length}/${M}`);
} else if (mode === 'search6' || mode === 'search11') {
  const Smax = Number(process.argv[3]);
  const t0 = Date.now();
  const results = search(mode, Smax);
  // mult histogram
  const hist = new Map();
  for (const r of results) hist.set(r.mult, (hist.get(r.mult) || 0) + 1);
  const firstOcc = new Map();
  for (const r of results) if (!firstOcc.has(r.mult)) firstOcc.set(r.mult, r.s);
  console.log(`mult histogram over candidates: ` + [...hist.entries()].sort((a, b) => a[0] - b[0]).map(([m, c]) => m + ':' + c).join(' '));
  console.log(`first occurrence among candidates: ` + [...firstOcc.entries()].sort((a, b) => a[0] - b[0]).map(([m, s]) => m + '@' + s).join(' '));
  // forced mults up to some bound
  const forced = [];
  for (let m = 1; m <= 100; m++) { const info = forcedInfo(m); if (!info.achievable) forced.push(info); }
  console.log(`\nforced mults <= 100 and their status at Smax=${Smax.toExponential(2)}:`);
  for (const f of forced) {
    const fo = firstOcc.get(f.m);
    if (fo !== undefined) {
      const r = results.find(x => x.s === fo);
      console.log(`  m=${f.m}: FOUND at s=${fo}  (K_min=${f.kmin}, pattern={${f.bestPattern.join(',')}})`);
      console.log(`      s^2+8 = ${fmtFac(r.fac)}   D=${r.D} S=${r.S} mult=${r.mult}`);
      const { a2, sp, inr } = splitInert(r.fac);
      console.log(`      split: ${sp.map(([p, e]) => p.toString() + '^' + e).join(' * ') || '1'}   inert: ${inr.map(([p, e]) => p.toString() + '^' + e).join(' * ') || '1'}   v2=${a2}`);
    } else {
      console.log(`  m=${f.m}: NOT FOUND (K_min=${f.kmin})`);
    }
  }
  console.log(`elapsed: ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  // dump all results to output file
  const fs = require('fs');
  const out = process.argv[4] || 'output/' + mode + '_' + Smax + '.txt';
  const lines = results.map(r => `${r.s}\t${r.mult}\t${r.D}\t${r.S}\t${fmtFac(r.fac)}`);
  fs.writeFileSync(out, 's\tmult\tD\tS\tfactorization\n' + lines.join('\n') + '\n');
  console.log('wrote ' + out + ' (' + results.length + ' rows)');
} else if (mode === 'validate') {
  // G2: Hensel progression vs direct scan
  const cases = [[17, 3], [41, 3], [17, 4], [89, 2]];
  let allOk = true;
  for (const [p, k] of cases) {
    const Smax = 3000000;
    const set = new Set();
    addProgressions(set, p, k, Smax);
    const direct = [];
    const pk = BigInt(p) ** BigInt(k);
    for (let s = 3; s <= Smax; s++) {
      const n = BigInt(s) * BigInt(s) + 8n;
      if (n % pk === 0n) direct.push(s);
    }
    const mine = [...set].sort((a, b) => a - b);
    const ok = mine.length === direct.length && mine.every((v, i) => v === direct[i]);
    console.log(`G2 p=${p} k=${k}: progression=${mine.length} direct=${direct.length} ${ok ? 'MATCH' : 'MISMATCH'}`);
    if (!ok) { allOk = false; console.log('  prog:', mine.slice(0, 20).join(',')); console.log('  dir :', direct.slice(0, 20).join(',')); }
  }
  // Hensel root sanity: r^2 + 8 divisible by p^k
  for (const p of [17, 41, 73, 89, 97, 113, 577, 1009]) {
    if (p % 8 !== 1) continue;
    for (const k of [1, 2, 3, 6, 10]) {
      const r = henselRoot(p, k);
      const pk = BigInt(p) ** BigInt(k);
      if ((r * r + 8n) % pk !== 0n) { console.log(`G2hensel FAIL p=${p} k=${k}`); allOk = false; }
    }
  }
  console.log('G2hensel: roots verified for p in {17,41,73,89,97,113,577,1009}, k in {1,2,3,6,10}');
  console.log(allOk ? 'VALIDATE OK' : 'VALIDATE FAILED');
} else {
  console.log('usage: node first_occurrence.js classify [M] | search6 Smax [outfile] | search11 Smax [outfile] | validate');
}
}
module.exports = { factorS, multFromFac, forcedInfo, henselRoot, addProgressions, isAchievableF5, patternsOf, search };


