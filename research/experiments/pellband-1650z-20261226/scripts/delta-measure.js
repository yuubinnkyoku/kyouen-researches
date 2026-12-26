// delta-measure.js — 1820Z addendum: small-prime divisibility rates of q0, q1
// over all famBand candidates of a p-prime band member, with the exact
// identities q0 = p(c^2+1) - 2ck, q1 = p(m^2+1) - 2mk (engine of the
// QR structure and of BAND-GCD-REDUCE) verified on every candidate.
//
// Context: K3469 NO-INERT (all prime factors of u, v are 1 mod 4) implies
// every prime factor of q0*q1 coprime to hp is 1 mod 4; equivalently the
// quadratic q0 = p(c^2+1) - 2ck has roots mod l iff -1 is a QR mod l
// (discriminant 4((k/p)^2 - 1) = -4h^2/p^2, using p^2 - k^2 = h^2).
// This predicts delta_l = 0 for l = 3 (mod 4), l !| h, and explains the
// family's prime-richness: the naive expectation sum 1/ln q0 underestimates
// by the local correction C0 = prod_l (1 - delta_l)/(1 - 1/l).
// Usage: node delta-measure.js H P LMAX OUT.json
'use strict';
const { factorBig, gcdBig } = require('./lib-extra.js');
const fs = require('fs');
const H = BigInt(process.argv[2]);
const P = BigInt(process.argv[3]);
const LMAX = parseInt(process.argv[4] || '97');
const OUT = process.argv[5];
if (!OUT) { console.error('usage: node delta-measure.js H P LMAX OUT.json'); process.exit(1); }
const k = H + 1n;
const facK = factorBig(k);
let divs = [1n];
for (const [pr, e] of facK) { const nd = []; for (const d of divs) { let v = d; for (let j = 0n; j <= e; j++) { nd.push(v); v *= pr; } } divs = nd; }
divs.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
let v2k = 0n, kk = k; while (kk % 2n === 0n) { kk /= 2n; v2k++; }
const sv = new Uint8Array(LMAX + 1); const primes = [];
for (let i = 2; i <= LMAX; i++) { if (!sv[i]) { primes.push(BigInt(i)); for (let j = 2 * i; j <= LMAX; j += i) sv[j] = 1; } }
const d0 = {}, d1 = {}, dj = {};
let n = 0, identityViol = 0, gcdQ0h = 0, gcdQ1h = 0;
for (const c of divs) {
  if (c < 2n) continue;
  const m = k / c;
  if (c >= m) continue;
  let v2c = 0n, cc = c; while (cc % 2n === 0n) { cc /= 2n; v2c++; }
  if (v2c < 1n || v2c > v2k - 1n) continue;
  if (gcdBig(c * P - 1n, H) !== 1n) continue;
  const q0 = c * c * (P - 2n * m) + P, q1 = m * m * (P - 2n * c) + P;
  n++;
  if (q0 !== P * (c * c + 1n) - 2n * c * k || q1 !== P * (m * m + 1n) - 2n * m * k) identityViol++;
  if (gcdBig(q0, H) > 1n) gcdQ0h++;
  if (gcdBig(q1, H) > 1n) gcdQ1h++;
  for (const l of primes) {
    const h0 = q0 % l === 0n, h1 = q1 % l === 0n;
    if (h0) d0[l.toString()] = (d0[l.toString()] || 0) + 1;
    if (h1) d1[l.toString()] = (d1[l.toString()] || 0) + 1;
    if (h0 && h1) dj[l.toString()] = (dj[l.toString()] || 0) + 1;
  }
}
let C0 = 1, C1 = 1, Cj = 1;
const rows = [];
for (const l of primes) {
  const ls = l.toString();
  const lf = parseFloat(ls);
  const delta0 = (d0[ls] || 0) / n, delta1 = (d1[ls] || 0) / n, deltaj = (dj[ls] || 0) / n;
  C0 *= (1 - delta0) / (1 - 1 / lf);
  C1 *= (1 - delta1) / (1 - 1 / lf);
  Cj *= (1 - deltaj) / (1 - 1 / (lf * lf));
  rows.push({ l: ls, lMod4: lf % 4, divH: H % l === 0n, delta0, delta1, deltaJoint: deltaj });
}
const out = { h: H.toString(), candidates: n, lmax: LMAX, identityViol, gcdQ0h, gcdQ1h, rows, C0local: C0, C1local: C1, CjointLocal: Cj };
fs.writeFileSync(OUT, JSON.stringify(out, null, 1));
console.log('candidates', n, 'identityViol', identityViol, 'gcd(q0,h)', gcdQ0h, 'gcd(q1,h)', gcdQ1h, 'C0local', C0.toFixed(3), 'C1local', C1.toFixed(3), 'CjointLocal', Cj.toFixed(3));
for (const r of rows.slice(0, 15)) console.log('l=' + r.l, 'mod4=' + r.lMod4, 'divH=' + r.divH, 'd0=' + r.delta0.toFixed(4), 'd1=' + r.delta1.toFixed(4), 'dj=' + r.deltaJoint.toFixed(4));
