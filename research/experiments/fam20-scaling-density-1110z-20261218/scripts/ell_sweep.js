'use strict';
// l-type sweep: for ALL split primes l <= LMAX, classify the behavior of
// fail(l*p^2) relative to fail(p^2) over all p = 1 mod 4 primes <= PMAX.
// By Lemma R the type is a function of alpha_l alone; this maps it.
// type A (anticorrelated): both = 0 (no l*p^2 failure on a failing p^2)
// type C (correlated):      lFailOnly = 0 (every l*p^2 failure sits on failing p^2)
// type M (mixed):           both > 0 and lFailOnly > 0
const L = require('./lib.js');
const fs = require('fs');

const PMAX = Number(process.argv[2] || 30000);
const LMAX = Number(process.argv[3] || 150);
const t0 = Date.now();

const isc = L.sieveOdd(Math.max(PMAX, LMAX));
const splitPrimes = [];
for (let l = 5; l <= LMAX; l += 2) {
  if (isc[l] || l % 4 !== 1) continue;
  const [u, v] = L.cornacchia(l);
  const alpha = Math.atan2(v, u) * 180 / Math.PI;
  splitPrimes.push({ l, u, v, alpha });
}
const primes = [];
for (let p = 5; p <= PMAX; p += 2) {
  if (isc[p] || p % 4 !== 1) continue;
  const [u, v] = L.cornacchia(p);
  primes.push({ p, u, v });
}
console.log('split primes l <= ' + LMAX + ':', splitPrimes.length, '| test primes p <= ' + PMAX + ':', primes.length);

function p2fail(rec) {
  const R = Math.abs(rec.u * rec.u - rec.v * rec.v), I = 2 * rec.u * rec.v;
  const a = Math.min(R, I), b = Math.max(R, I);
  return BigInt(b) * BigInt(b) >= 15n * BigInt(a) * BigInt(a);
}

const rows = [];
for (const sp of splitPrimes) {
  const s = { l: sp.l, alpha: sp.alpha, n: 0, lFail: 0, p2Fail: 0, both: 0, lFailOnly: 0, p2FailOnly: 0, neither: 0 };
  for (const rec of primes) {
    if (rec.p === sp.l) continue;
    const pf = p2fail(rec);
    const pts = L.assembleCircleClass([[sp.u, sp.v, 1], [rec.u, rec.v, 2]], 1);
    const r = L.WD(pts);
    s.n++;
    if (r.fail) s.lFail++;
    if (pf) s.p2Fail++;
    if (r.fail && pf) s.both++;
    else if (r.fail && !pf) s.lFailOnly++;
    else if (!r.fail && pf) s.p2FailOnly++;
    else s.neither++;
  }
  s.type = (s.both === 0 && s.lFail > 0) ? 'A' : (s.lFailOnly === 0 && s.lFail > 0) ? 'C' : (s.lFail === 0) ? 'Z' : 'M';
  rows.push(s);
  console.log('l=' + s.l, 'alpha=' + s.alpha.toFixed(3), 'n=' + s.n, 'lFail=' + s.lFail, 'both=' + s.both, 'lFailOnly=' + s.lFailOnly, 'p2FailOnly=' + s.p2FailOnly, 'type=' + s.type, 'ms=' + (Date.now() - t0));
}
fs.writeFileSync('out-ell-sweep-' + PMAX + '-' + LMAX + '.json', JSON.stringify({ PMAX, LMAX, nPrimes: primes.length, rows, elapsedMs: Date.now() - t0 }, null, 1));
console.log('done ms', Date.now() - t0);