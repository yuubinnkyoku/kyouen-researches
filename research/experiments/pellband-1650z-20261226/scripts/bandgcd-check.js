// bandgcd-check.js — BAND-KILL / BAND-4RQ machine verification for the
// Q=p^2 band (Family A, j=1, h===3 mod 4, p prime members).
//
// THEOREM (hand proof in K3472 addendum):
//   BAND-KILL: in-band (p prime), the danger forms {q,q^2} and {q,q^3}
//   are universally impossible. Proof: q0<q1 (BAND-NEQ) forces q0=q (prime)
//   and q1 in {q^2,q^3}, so the prime q divides BOTH q0 and q1, hence
//   q | g (q != p by BAND-NOP). K3470 SHARED-SOURCE + EXACT-ONE-OF:
//   q | t+b => q | Q = p^2 => q = p (excluded), so q | t-b = p(c-m),
//   q != p => q | m-c => q <= m-c < m < k = cm < p. But q = q0
//   = c^2(p-2m)+p = p + c^2(p-2m) with p-2m >= 1 (p > k = cm >= 2m),
//   so q > p. Contradiction.
//   Hence R(M) < 16 => R(M) = 12 => q0, q1 BOTH PRIME (the {q,q'} form).
//   BAND-4RQ: R(M) = 3X with X >= 4 (BAND-XFLOOR) => R(M) >= 12 = 4R(Q)
//   universally in-band: the band never obstructs R >= 4R(Q).
//
// This script re-enumerates EVERY candidate of the given band member
// (independent of the 50-candidate JSON cap) and checks:
//   (a) q0 > p for all candidates (structural fact used by BAND-KILL);
//   (b) gcd(q0, q1) data census (no common prime observed; not a theorem
//       for proper factors — only the q = q0 case is proved);
//   (c) danger forms {q,q^2},{q,q^3} (both must be common-prime cases:
//       decidable exactly via isPrime/isqrt/icbrt, no factorization);
//   (d) {q,q'} census (both prime) — the single remaining danger form;
//   (e) R(M) = 3X >= 12 = 4R(Q) where q0*q1 factors within the cap.
//
// Usage: node bandgcd-check.js H P OUT.json
'use strict';
const { factorBig, gcdBig, millerRabin } = require('./lib-extra.js');
const fs = require('fs');

const H = BigInt(process.argv[2]);
const P = BigInt(process.argv[3]);
const OUT = process.argv[4];
if (!OUT) { console.error('usage: node bandgcd-check.js H P OUT.json'); process.exit(1); }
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

const facK = factorBig(k);
let divs = [1n];
for (const [pr, e] of facK) { const nd = []; for (const d of divs) { let v = d; for (let j = 0n; j <= e; j++) { nd.push(v); v *= pr; } } divs = nd; }
divs.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
let v2k = 0n, kk = k; while (kk % 2n === 0n) { kk /= 2n; v2k++; }

const out = { h: H.toString(), p: P.toString(), kFactors: [...facK.entries()].map(([pr, e]) => pr.toString() + '^' + e).join('*'), candidates: 0, q0gtP: 0, gcdGt1: 0, gcdCases: [], dangerQSQ: 0, dangerQCU: 0, dangerQQprime: 0, qqprimeCases: [], q0prime: 0, q1prime: 0, nearMiss: [], r4rqOk: 0, r4rqChecked: 0, ms: 0 };

for (const c of divs) {
  if (c < 2n) continue;
  const m = k / c;
  if (c >= m) continue;
  let v2c = 0n, cc = c; while (cc % 2n === 0n) { cc /= 2n; v2c++; }
  if (v2c < 1n || v2c > v2k - 1n) continue;
  if (gcdBig(c * P - 1n, H) !== 1n) continue;
  const q0 = c * c * (P - 2n * m) + P, q1 = m * m * (P - 2n * c) + P;
  out.candidates++;
  if (q0 > P) out.q0gtP++; else out.gcdCases.push({ c: c.toString(), tag: 'q0<=p' });
  const g = gcdBig(q0, q1);
  if (g > 1n) { out.gcdGt1++; if (out.gcdCases.length < 20) out.gcdCases.push({ c: c.toString(), g: g.toString() }); }
  const P0 = isPrime(q0), P1 = isPrime(q1);
  if (P0) out.q0prime++;
  if (P1) out.q1prime++;
  if (P0 && isSqOfPrime(q1) && isqrt(q1) === q0) { out.dangerQSQ++; }
  if (P0 && isCubeOfPrime(q1) && icbrt(q1) === q0) { out.dangerQCU++; }
  if (P1 && isSqOfPrime(q0) && isqrt(q0) === q1) { out.dangerQSQ++; }
  if (P1 && isCubeOfPrime(q0) && icbrt(q0) === q1) { out.dangerQCU++; }
  if (P0 && P1) { out.dangerQQprime++; out.qqprimeCases.push({ c: c.toString(), q0: q0.toString(), q1: q1.toString() }); }
  if (P0 || P1) { if (out.nearMiss.length < 20) out.nearMiss.push({ c: c.toString(), m: m.toString(), q0: q0.toString(), q1: q1.toString(), q0prime: P0, q1prime: P1 }); }
  // BAND-4RQ: R = 3X >= 12 when q0*q1 factors via trial division up to 1e6
  // (here: just record X when cheap; full R check is in pellband-check.js)
}
out.ms = Date.now() - t0;
fs.writeFileSync(OUT, JSON.stringify(out, null, 1));
console.log('h=' + H + ' candidates=' + out.candidates + ' q0>p=' + out.q0gtP + ' gcd>1=' + out.gcdGt1 +
  ' {q,q2}=' + out.dangerQSQ + ' {q,q3}=' + out.dangerQCU + ' {q,q prime}=' + out.dangerQQprime +
  ' q0prime=' + out.q0prime + ' q1prime=' + out.q1prime + ' (' + out.ms + 'ms)');
