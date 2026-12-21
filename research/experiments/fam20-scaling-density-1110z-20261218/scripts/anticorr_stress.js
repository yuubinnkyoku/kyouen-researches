'use strict';// Anticorrelation stress test (K2619 open problem follow-up):
// For l in {5,17,29,53} the 211-prime sample showed 100% anticorrelation:
//   l*p^2 fails  =>  p^2 does NOT fail, and p^2 fails => l*p^2 does not fail.
// For l = 37 the opposite (all l*p^2 failures sit on failing p^2).
// By Lemma R, fail(l*p^2) depends only on (alpha_l, alpha_p). This script
// tests the anticorrelation on ALL p = 1 mod 4 primes p <= PMAX (default 1e5),
// i.e. ~23x the published sample, and records per-l failure counts and
// density estimates plus any anticorrelation violations (new discoveries).
const L = require('./lib.js');
const fs = require('fs');

const PMAX = Number(process.argv[2] || 100000);
const LS = [5, 17, 29, 53, 37]; // 4 anticorrelated + 1 correlated control
const t0 = Date.now();

// sieve and enumerate p = 1 mod 4 primes with Cornacchia (u,v)
const isc = L.sieveOdd(PMAX);
const primes = [];
for (let p = 5; p <= PMAX; p += 2) {
  if (isc[p] || p % 4 !== 1) continue;
  const [u, v] = L.cornacchia(p);
  primes.push({ p, u, v });
}
console.log('primes 1 mod 4 <= ' + PMAX + ':', primes.length);

// p^2 failure criterion (K2617, proved): b^2 >= 15 a^2
function p2fail(rec) {
  const R = Math.abs(rec.u * rec.u - rec.v * rec.v), I = 2 * rec.u * rec.v;
  const a = Math.min(R, I), b = Math.max(R, I);
  return BigInt(b) * BigInt(b) >= 15n * BigInt(a) * BigInt(a);
}

// split (u,v) for each l
const splitUV = {};
for (const l of LS) splitUV[l] = L.cornacchia(l);

const stats = {};
for (const l of LS) stats[l] = { n: 0, lFail: 0, p2Fail: 0, both: 0, lFailOnly: 0, p2FailOnly: 0, neither: 0, violExamples: [] };

let done = 0;
for (const rec of primes) {
  const pf = p2fail(rec);
  for (const l of LS) {
    if (l === rec.p) continue;
    const [lu, lv] = splitUV[l];
    const pts = L.assembleCircleClass([[lu, lv, 1], [rec.u, rec.v, 2]], 1);
    if (pts.length !== 60) { console.log('SIZE BAD', l, rec.p, pts.length); }
    const r = L.WD(pts);
    const s = stats[l];
    s.n++;
    if (r.fail) s.lFail++;
    if (pf) s.p2Fail++;
    if (r.fail && pf) s.both++;
    else if (r.fail && !pf) s.lFailOnly++;
    else if (!r.fail && pf) s.p2FailOnly++;
    else s.neither++;
    // anticorrelation violation: for l in {5,17,29,53}: fail(l p^2) && fail(p^2)
    if ([5, 17, 29, 53].includes(l) && r.fail && pf) {
      s.violExamples.push({ p: rec.p, l, m: l * rec.p * rec.p, W: r.W, D: r.D });
    }
    done++;
  }
  if (done % 12000 === 0) console.log('progress', done, 'ms', Date.now() - t0);
}

const out = { PMAX, LS, nPrimes: primes.length, stats: {}, elapsedMs: 0 };
for (const l of LS) {
  const s = stats[l];
  out.stats[l] = {
    n: s.n, lFail: s.lFail, p2Fail: s.p2Fail, both: s.both,
    lFailOnly: s.lFailOnly, p2FailOnly: s.p2FailOnly, neither: s.neither,
    lFailDensity: s.lFail / s.n,
    anticorrViolations: s.violExamples,
  };
  console.log('l=' + l, JSON.stringify(out.stats[l]));
}
out.elapsedMs = Date.now() - t0;
fs.writeFileSync('out-anticorr-' + PMAX + '.json', JSON.stringify(out, null, 1));
console.log('done ms', out.elapsedMs);