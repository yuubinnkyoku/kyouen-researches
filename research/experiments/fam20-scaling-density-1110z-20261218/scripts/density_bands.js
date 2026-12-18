'use strict';
// Density census for the size-20 family criterion (K2617):
//   fail(p) <=> b^2 >= 15 a^2, (a,b) = min/max legs of the p^2 Pythagorean pair.
// Bands up to 1e8 with exact BigInt comparison. Anchor: p <= 1e6 must
// reproduce the published counts (39,175 primes, 12,546 failures) and the
// published failList set exactly.
const L = require('./lib.js');
const fs = require('fs');

const PMAX = Number(process.argv[2] || 10000000);
const t0 = Date.now();
const isc = L.sieveOdd(PMAX);

let nPrimes = 0, nFail = 0;
const failList = [];
const bands = [];
const bandEdges = [1, 100000, 1000000, 10000000, 100000000].filter(x => x <= PMAX);
if (bandEdges[bandEdges.length - 1] < PMAX) bandEdges.push(PMAX);
const bandCount = bandEdges.slice(1).map(() => ({ primes: 0, fails: 0 }));
function bandOf(p) {
  for (let i = bandEdges.length - 2; i >= 0; i--) if (p > bandEdges[i]) return i;
  return 0;
}

for (let p = 5; p <= PMAX; p += 2) {
  if (isc[p]) continue;
  if (p % 4 !== 1) continue;
  nPrimes++;
  const [u, v] = L.cornacchia(p);
  const R = Math.abs(u * u - v * v), I = 2 * u * v;
  const a = Math.min(R, I), b = Math.max(R, I);
  // exact: b^2 >= 15 a^2  (b^2 can exceed 2^53 for p near 1e8 -> BigInt)
  const fail = BigInt(b) * BigInt(b) >= 15n * BigInt(a) * BigInt(a);
  const bi = bandOf(p);
  bandCount[bi].primes++;
  if (fail) { nFail++; failList.push(p); bandCount[bi].fails++; }
}

// anchor check vs published 1e6 extension
const pub = JSON.parse(fs.readFileSync('anchor-fam20-extend-1000000.json', 'utf8'));
let anchorBad = 0;
if (PMAX >= 1000000) {
  const myFailSet = new Set(failList.filter(p => p <= 1000000));
  const pubSet = new Set(pub.failList);
  if (myFailSet.size !== pubSet.size || pub.nFail !== nFail1e6(failList)) anchorBad++;
  for (const p of pubSet) if (!myFailSet.has(p)) anchorBad++;
  for (const p of myFailSet) if (!pubSet.has(p)) anchorBad++;
}
function nFail1e6(fl) { let c = 0; for (const p of fl) if (p <= 1000000) c++; return c; }

const theta = Math.atan(Math.sqrt(15));
const density = 2 - (4 / Math.PI) * theta;
const out = {
  PMAX, nPrimes, nFail,
  anchor: { publishedPrimes: pub.nPrimes, publishedFail: pub.nFail, mismatches: anchorBad },
  densityConstant: { theta, density },
  bands: bandEdges.slice(1).map((hi, i) => ({ lo: bandEdges[i], hi, primes: bandCount[i].primes, fails: bandCount[i].fails, ratio: bandCount[i].fails / bandCount[i].primes })),
  overallRatio: nFail / nPrimes,
  elapsedMs: Date.now() - t0,
};
console.log(JSON.stringify({ ...out, failList: undefined }, null, 1));
fs.writeFileSync('out-density-' + PMAX + '.json', JSON.stringify({ ...out, failList: failList.length <= 20000 ? failList : 'omitted' }));