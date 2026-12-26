// bandgcd3-census.js — W-SUPPORT census over Q=p^2 band members (d=p slice),
// searching for NON-VACUOUS instances of the BAND-GCD-REDUCE algebra
// (K3472 addendum).
//
// THEOREM (BAND-GCD-REDUCE, hand proof in K3472): for a band member
// (h = 3 mod 4, Q = p^2, any p) and a d=p candidate (F = cp, G = mp,
// k = cm, 2 <= c < m, gcd(cp-1,h) = 1), every prime q with
// q | q0, q | q1, q !| p satisfies:
//   q | m-c,  q | 2c^4+2c^2+1 (= W localized at c),  q = 1 (mod 4),
//   q !| c(c^2+1)(c^2-1),  p(c^2+1) = 2c^3 (mod q),  q <= m-c < p < q0.
// (The p-prime assumption of the band theorems is only needed to force
//  d = p; the gcd algebra itself only needs q !| p.)
//
// EXACT-PAIR lemma (recorded here, machine-verified below): given
// q | m-c and q !| c(c^2+1)(c^2-1):
//     q | q0  <=>  q | q1  <=>  p(c^2+1) = 2c^3 (mod q),
// and the necessary condition for either is q | 2c^4+2c^2+1
// (from p^2 = 2c^4-2c^2+1 mod q; two sign branches p = ±2c^3/(c^2+1),
//  only "+" gives q | q0).
// So: gcd(q0,q1) > 1 (with q !| p) => support G := gcd(m-c, 2c^4+2c^2+1)
// > 1. This census computes G for EVERY d=p candidate of every band
// member h <= HMAX (cheap: one gcd), factors G where > 1, and checks the
// p-congruence branch for each prime q | G, q !| p — finding
// non-vacuous witnesses of the quartic algebra (G > 1) and, if any,
// genuine gcd(q0,q1) > 1 instances (q | q0 branch).
//
// The v2 window (1 <= v2(c) <= v2(k)-1) is NOT used by the theorem; the
// census records both windowed (famBand proper) and relaxed (v2-free)
// candidate counts, and checks all instances in both slices.
//
// Usage: node bandgcd3-census.js HMAX OUT.json
'use strict';
const { factorBig, gcdBig, millerRabin } = require('./lib-extra.js');
const fs = require('fs');

const HMAX = BigInt(process.argv[2]);
const OUT = process.argv[3];
if (!OUT) { console.error('usage: node bandgcd3-census.js HMAX OUT.json'); process.exit(1); }
const t0 = Date.now();

function isPrime(n) {
  if (n < 2n) return false;
  for (let q = 2n; q * q <= n && q < 100000n; q++) if (n % q === 0n) return false;
  if (n < 10000000000n) return true;
  return millerRabin(n);
}
function tryFactor(n) {
  if (n === 1n) return new Map();
  try { return factorBig(n); } catch (e) { return null; }
}
function divisors(fac) {
  let divs = [1n];
  for (const [pr, e] of fac) { const nd = []; for (const d of divs) { let v = d; for (let j = 0n; j <= e; j++) { nd.push(v); v *= pr; } } divs = nd; }
  divs.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  return divs;
}

// band members: negative Pell x^2-2y^2=-1, x = 7 (mod 8), from (7,5),
// (x,y) -> (17x+24y, 12x+17y)
const members = [];
{
  let x = 7n, y = 5n;
  while (true) {
    const h = (x - 1n) / 2n;
    if (h > HMAX) break;
    members.push({ h, p: y });
    const nx = 17n * x + 24n * y, ny = 12n * x + 17n * y;
    x = nx; y = ny;
  }
}

const report = { hmax: HMAX.toString(), members: [], totals: { members: 0, candWindowed: 0, candRelaxed: 0, supportGt1: 0, supportGt1Windowed: 0, gcdGt1: 0, gcdGt1QnotP: 0, gcdGt1QdivP: 0, gcdGt1Windowed: 0, congruencePlus: 0, congruenceMinus: 0, condViolations: 0, compositeCorOk: 0, compositeCorFail: 0 }, instances: [], ms: 0 };

for (const mem of members) {
  const H = mem.h, P = mem.p, k = H + 1n;
  let facK;
  try { facK = factorBig(k); } catch (e) { report.members.push({ h: H.toString(), skipped: 'k-factor-fail' }); continue; }
  let v2k = 0n, kk = k; while (kk % 2n === 0n) { kk /= 2n; v2k++; }
  const pPrime = isPrime(P);
  const rm = { h: H.toString(), p: P.toString(), pPrime, candsW: 0, candsR: 0, supportGt1: 0, gcdGt1: 0, gcdGt1W: 0, gcdQdivP: 0, kFac: [...facK.entries()].map(([pr, e]) => pr.toString() + '^' + e).join('*') };
  for (const c of divisors(facK)) {
    if (c < 2n) continue;
    const m = k / c;
    if (c >= m) continue;
    if (gcdBig(c * P - 1n, H) !== 1n) continue;
    let v2c = 0n, cc = c; while (cc % 2n === 0n) { cc /= 2n; v2c++; }
    const windowed = v2c >= 1n && v2c <= v2k - 1n;
    rm.candsR++;
    if (windowed) rm.candsW++;
    const q0 = c * c * (P - 2n * m) + P, q1 = m * m * (P - 2n * c) + P;
    const quartic = 2n * c * c * c * c + 2n * c * c + 1n;
    const support = gcdBig(m - c, quartic);
    if (support > 1n) {
      rm.supportGt1++;
      report.totals.supportGt1++;
      if (windowed) report.totals.supportGt1Windowed++;
      const fS = tryFactor(support);
      const rec = { h: H.toString(), c: c.toString(), m: m.toString(), windowed, support: support.toString(), supportFactored: !!fS, primes: [] };
      if (fS) for (const [q, e] of fS) {
        const qDivP = (P % q) === 0n;
        const cong = (P * (c * c + 1n) - 2n * c * c * c) % q === 0n; // p(c^2+1)=2c^3 (mod q) => q|q0<=>q|q1
        const pr = { q: q.toString(), e: e.toString(), qDivP, q1mod4: (q % 4n) === 1n, nDivC: (c % q) !== 0n, nDivC2p1: (c * c + 1n) % q !== 0n, nDivC2m1: (c * c - 1n) % q !== 0n, congPlus: cong, divQ0: cong && !qDivP, divQ1: cong && !qDivP };
        pr.divQ0 = (q0 % q) === 0n; pr.divQ1 = (q1 % q) === 0n; // exact check
        if (cong) report.totals.congruencePlus++; else if (!qDivP) report.totals.congruenceMinus++;
        if (!pr.q1mod4 || !pr.nDivC || !pr.nDivC2p1 || !pr.nDivC2m1) report.totals.condViolations++;
        rec.primes.push(pr);
      }
      if (report.instances.length < 100) report.instances.push(rec);
    }
    const g = gcdBig(q0, q1);
    if (g > 1n) {
      rm.gcdGt1++;
      report.totals.gcdGt1++;
      if (windowed) { rm.gcdGt1W++; report.totals.gcdGt1Windowed++; }
      const fG = tryFactor(g);
      let qDivPCount = 0, checked = 0;
      const prList = [];
      if (fG) for (const [q, e] of fG) {
        if ((P % q) === 0n) { qDivPCount++; continue; }
        checked++;
        // verify ALL theorem conditions
        const ok = (k % q) !== 0n && (H % q) !== 0n && ((m - c) % q) === 0n &&
          (quartic % q) === 0n && (q % 4n) === 1n && (c % q) !== 0n &&
          (c * c + 1n) % q !== 0n && (c * c - 1n) % q !== 0n &&
          (P * (c * c + 1n) - 2n * c * c * c) % q === 0n && q <= m - c && q < P && q < q0;
        if (!ok) report.totals.condViolations++;
        prList.push(q.toString());
      }
      if (qDivPCount > 0) { rm.gcdQdivP++; report.totals.gcdGt1QdivP++; }
      if (checked > 0) report.totals.gcdGt1QnotP++;
      // BAND-GCD-COMPOSITE machine check: q0, q1 must both be composite
      const q0p = isPrime(q0), q1p = isPrime(q1);
      if (!q0p && !q1p) report.totals.compositeCorOk++; else report.totals.compositeCorFail++;
      if (report.instances.length < 250) report.instances.push({ h: H.toString(), c: c.toString(), windowed, g: g.toString(), primes: prList, q0prime: q0p, q1prime: q1p, tag: 'gcd(q0,q1)>1', qDivPCount });
    }
  }
  report.members.push(rm);
  report.totals.members++;
  report.totals.candWindowed += rm.candsW;
  report.totals.candRelaxed += rm.candsR;
  console.error('member h=' + H + ' pPrime=' + pPrime + ' candsW=' + rm.candsW + ' candsR=' + rm.candsR + ' supportGt1=' + rm.supportGt1 + ' gcdGt1=' + rm.gcdGt1);
}
report.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(report, null, 1));
console.error(JSON.stringify(report.totals));
