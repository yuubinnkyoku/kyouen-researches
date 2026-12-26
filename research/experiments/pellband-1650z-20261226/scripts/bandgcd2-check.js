// bandgcd2-check.js — BAND-GCD-REDUCE machine verification for the Q=p^2
// band (Family A, j=1, h===3 mod 4, p prime members).
//
// THEOREM (hand proof in K3472 addendum, BAND-GCD-REDUCE):
//   In a p-prime band member, let (c,m) be a famBand candidate
//   (F = cp, G = mp, k = cm, 2 <= c < m, gcd(cp-1,h) = 1) and let
//   q be ANY prime with q | q0 and q | q1, where
//     q0 = c^2(p-2m)+p,  q1 = m^2(p-2c)+p   (so q | g = gcd(u,v),
//     q != p by BAND-NOP). Then:
//   (a) q | m-c                       [SHARED-SOURCE + EXACT-ONE-OF:
//        q | t+b => q | Q = p^2 => q = p excluded, so q | t-b = p(c-m)]
//   (b) q | 2c^4+2c^2+1               [combine p(c^2+1) = 2c^3 (mod q)
//        (from q | q0 and m = c mod q) with the Pell identity
//        p^2 = 2c^2m^2-2cm+1 => p^2 = 2c^4-2c^2+1 (mod q):
//        2c^8-2c^6-c^4+1 = (c^2-1)^2(2c^4+2c^2+1) = 0 (mod q),
//        and q | c^2-1 is excluded below]
//   (c) q does NOT divide c(c^2+1)(c^2-1):
//        q | c or q | m-c => q | k (excluded by SHARED-SOURCE);
//        q | c^2+1 => p(c^2+1) = 2c^3 => q | c (excluded);
//        q | c^2-1 => p = c^3 = c (mod q) => q | F-1 = cp-1 and
//        q | h = cm-1 (k = c^2 = 1 mod q) => contradicts gcd(F-1,h)=1.
//   (d) q = 1 (mod 4)                 [(2c^2+1)^2 = -1 (mod q)]
//   (e) p(c^2+1) = 2c^3 (mod q),  q <= m-c < p < q0 < q1.
//   COROLLARY (BAND-GCD-COMPOSITE): gcd(q0,q1) > 1 => q0 AND q1 are both
//   composite (any common prime q is a proper divisor: q <= m-c < p < q0).
//   In particular the remaining danger form {q,q'} (q0,q1 distinct primes)
//   automatically has gcd(q0,q1) = 1, and every candidate with
//   gcd(q0,q1) > 1 is safe (X >= (1+1)^2 = 4 from q alone... actually
//   X >= 4 needs care: q^2 | q0*q1 gives X >= 4 only if no other primes,
//   but R = 3X and X = (vq(q0)+vq(q1)+1)*(...) >= 4 when q | both).
//
// This script re-enumerates EVERY candidate of the given p-prime band
// member (independent of the 50-candidate JSON cap) and checks:
//   (1) q0 > p, q1 > q0 (structural);
//   (2) g = gcd(q0,q1): full census; for g > 1, factor g (factorBig) and
//       verify EVERY prime factor q satisfies (a)-(e);
//   (3) gcd(q0, q1, c^2-1) = 1 (part (c) at the gcd level);
//   (4) rad(g) | rad(gcd(m-c, 2c^4+2c^2+1)) for g > 1;
//   (5) danger census {q,q'}, {q,q^2}, {q,q^3} (as in bandgcd-check.js);
//   (6) BAND-GCD-COMPOSITE: if g > 1 then q0, q1 both composite
//       (verified via the proper-divisor witness q).
//
// Usage: node bandgcd2-check.js H P OUT.json
'use strict';
const { factorBig, gcdBig, millerRabin } = require('./lib-extra.js');
const fs = require('fs');

const H = BigInt(process.argv[2]);
const P = BigInt(process.argv[3]);
const OUT = process.argv[4];
if (!OUT) { console.error('usage: node bandgcd2-check.js H P OUT.json'); process.exit(1); }
const k = H + 1n, Q = P * P, N = k * Q;
const t0 = Date.now();

function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function icbrt(n) { if (n < 8n) return 1n; let x = 1n << (BigInt(n.toString(2).length) / 3n + 1n); for (;;) { const y = (2n * x + n / (x * x)) / 3n; if (y >= x) break; x = y; } return x; }
function isPrime(n) {
  if (n < 2n) return false;
  for (let q = 2n; q * q <= n && q < 100000n; q++) if (n % q === 0n) return false;
  if (n < 10000000000n) return true;
  return millerRabin(n); // 12-base deterministic below 3.3e24
}
function isSqOfPrime(n) { if (n < 4n) return false; const s = isqrt(n); return s * s === n && isPrime(s); }
function isCubeOfPrime(n) { if (n < 8n) return false; const r = icbrt(n); return r * r * r === n && isPrime(r); }
// factor with a size guard: returns Map(prime -> exp) or null if unfactored
function tryFactor(n) {
  if (n === 1n) return new Map();
  try { return factorBig(n); } catch (e) { return null; }
}

const facK = factorBig(k);
let divs = [1n];
for (const [pr, e] of facK) { const nd = []; for (const d of divs) { let v = d; for (let j = 0n; j <= e; j++) { nd.push(v); v *= pr; } } divs = nd; }
divs.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
let v2k = 0n, kk = k; while (kk % 2n === 0n) { kk /= 2n; v2k++; }

const out = {
  h: H.toString(), p: P.toString(),
  kFactors: [...facK.entries()].map(([pr, e]) => pr.toString() + '^' + e).join('*'),
  candidates: 0, q0gtP: 0, q1gtQ0: 0,
  gcdGt1: 0, gcdCases: [], gcdUnfactored: 0,
  gcdC2m1: 0,          // gcd(q0,q1,c^2-1) > 1 count (must be 0)
  radSupportOk: 0, radSupportFail: 0,
  compositeCorOk: 0, compositeCorFail: 0,
  condViolations: [],  // any violation of (a)-(e)
  dangerQSQ: 0, dangerQCU: 0, dangerQQprime: 0, qqprimeCases: [],
  q0prime: 0, q1prime: 0, nearMiss: [],
  ms: 0
};

for (const c of divs) {
  if (c < 2n) continue;
  const m = k / c;
  if (c >= m) continue;
  let v2c = 0n, cc = c; while (cc % 2n === 0n) { cc /= 2n; v2c++; }
  if (v2c < 1n || v2c > v2k - 1n) continue;
  if (gcdBig(c * P - 1n, H) !== 1n) continue;
  const q0 = c * c * (P - 2n * m) + P, q1 = m * m * (P - 2n * c) + P;
  out.candidates++;
  if (q0 > P) out.q0gtP++; else out.condViolations.push({ c: c.toString(), tag: 'q0<=p' });
  if (q1 > q0) out.q1gtQ0++; else out.condViolations.push({ c: c.toString(), tag: 'q1<=q0' });

  // (3) gcd(q0,q1,c^2-1) must be 1
  const gC2 = gcdBig(gcdBig(q0, q1), c * c - 1n);
  if (gC2 > 1n) { out.gcdC2m1++; out.condViolations.push({ c: c.toString(), tag: 'gcd(q0,q1,c2-1)>1', g: gC2.toString() }); }

  const g = gcdBig(q0, q1);
  if (g > 1n) {
    out.gcdGt1++;
    const rec = { c: c.toString(), m: m.toString(), g: g.toString() };
    // (4) rad support: every prime of g must divide gcd(m-c, 2c^4+2c^2+1)
    const support = gcdBig(m - c, 2n * c * c * c * c + 2n * c * c + 1n);
    rec.support = support.toString();
    const fg = tryFactor(g);
    if (!fg) { out.gcdUnfactored++; rec.factored = false; }
    else {
      rec.factored = true; rec.primes = [];
      let allOk = true, compOk = true;
      for (const [q, e] of fg) {
        const chk = {
          q: q.toString(), e: e.toString(),
          neP: q !== P, nDivK: (k % q) !== 0n, nDivH: (H % q) !== 0n,
          divMC: (m - c) % q === 0n,
          divQuartic: (2n * c * c * c * c + 2n * c * c + 1n) % q === 0n,
          nDivC: (c % q) !== 0n, nDivC2p1: (c * c + 1n) % q !== 0n, nDivC2m1: (c * c - 1n) % q !== 0n,
          q1mod4: (q % 4n) === 1n,
          pellCong: (P * (c * c + 1n) - 2n * c * c * c) % q === 0n,
          leMC: q <= m - c, ltP: q < P, ltQ0: q < q0
        };
        const ok = chk.neP && chk.nDivK && chk.nDivH && chk.divMC && chk.divQuartic &&
          chk.nDivC && chk.nDivC2p1 && chk.nDivC2m1 && chk.q1mod4 && chk.pellCong && chk.leMC && chk.ltP && chk.ltQ0;
        if (!ok) { allOk = false; out.condViolations.push({ c: c.toString(), tag: 'cond-violation', chk }); }
        // (6) BAND-GCD-COMPOSITE: q proper divisor => q0, q1 composite
        if (q < q0 && q > 1n && !isPrime(q0)) { /* consistent */ } else compOk = false;
        if (!(q < q1) || isPrime(q1)) compOk = false;
        rec.primes.push(chk);
      }
      if (allOk) out.radSupportOk++; else out.radSupportFail++;
      if (compOk) out.compositeCorOk++; else out.compositeCorFail++;
    }
    if (out.gcdCases.length < 20) out.gcdCases.push(rec);
  } else if (g === 1n) {
    // rad support vacuous
  }

  const P0 = isPrime(q0), P1 = isPrime(q1);
  if (P0) out.q0prime++;
  if (P1) out.q1prime++;
  if (P0 && isSqOfPrime(q1) && isqrt(q1) === q0) { out.dangerQSQ++; out.condViolations.push({ c: c.toString(), tag: 'DANGER {q,q2}' }); }
  if (P0 && isCubeOfPrime(q1) && icbrt(q1) === q0) { out.dangerQCU++; out.condViolations.push({ c: c.toString(), tag: 'DANGER {q,q3}' }); }
  if (P1 && isSqOfPrime(q0) && isqrt(q0) === q1) { out.dangerQSQ++; out.condViolations.push({ c: c.toString(), tag: 'DANGER {q,q2} rev' }); }
  if (P1 && isCubeOfPrime(q0) && icbrt(q0) === q1) { out.dangerQCU++; out.condViolations.push({ c: c.toString(), tag: 'DANGER {q,q3} rev' }); }
  if (P0 && P1) { out.dangerQQprime++; out.qqprimeCases.push({ c: c.toString(), q0: q0.toString(), q1: q1.toString() }); }
  if ((P0 || P1) && out.nearMiss.length < 20) out.nearMiss.push({ c: c.toString(), m: m.toString(), q0: q0.toString(), q1: q1.toString(), q0prime: P0, q1prime: P1, gcd: g.toString() });
}
out.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(out, null, 1));
console.log('h=' + H + ' cands=' + out.candidates + ' q0>p=' + out.q0gtP + ' gcd>1=' + out.gcdGt1 +
  ' gcdC2m1=' + out.gcdC2m1 + ' radOK=' + out.radSupportOk + ' radFAIL=' + out.radSupportFail +
  ' compOK=' + out.compositeCorOk + ' compFAIL=' + out.compositeCorFail +
  ' {q,q prime}=' + out.dangerQQprime + ' q0prime=' + out.q0prime + ' q1prime=' + out.q1prime +
  ' violations=' + out.condViolations.length + ' (' + out.ms + 'ms)');
