'use strict';
// Mirror C-band prediction test (K2619 addendum, alpha -> 45-alpha invariance):
// the invariance F(45-alpha_l, alpha_p) = F(alpha_l, alpha_p) predicts a type-C
// band mirrored around 22.5 deg: alpha_l in (35.5, 36.5) should behave like the
// known type-C band (8.531, 9.462). Test all split primes with alpha in
// (35.0, 37.0) and classify their type over p <= PMAX.
const L = require('./lib.js');
const fs = require('fs');

const PMAX = Number(process.argv[2] || 30000);
const t0 = Date.now();

const isc = L.sieveOdd(Math.max(PMAX, 50000));
const cands = [];
for (let l = 5; l <= 50000; l += 2) {
  if (isc[l] || l % 4 !== 1) continue;
  const [u, v] = L.cornacchia(l);
  const alpha = Math.atan2(v, u) * 180 / Math.PI;
  if (alpha > 35.0 && alpha < 37.0) cands.push({ l, u, v, alpha });
}
const primes = [];
for (let p = 5; p <= PMAX; p += 2) {
  if (isc[p] || p % 4 !== 1) continue;
  const [u, v] = L.cornacchia(p);
  primes.push({ p, u, v });
}
console.log('candidates:', cands.length, '| test primes p <= ' + PMAX + ':', primes.length);

function p2fail(rec) {
  const R = Math.abs(rec.u * rec.u - rec.v * rec.v), I = 2 * rec.u * rec.v;
  const a = Math.min(R, I), b = Math.max(R, I);
  return BigInt(b) * BigInt(b) >= 15n * BigInt(a) * BigInt(a);
}

const rows = [];
for (const sp of cands) {
  const s = { l: sp.l, alpha: sp.alpha, inBand: sp.alpha > 35.5 && sp.alpha < 36.5, n: 0, lFail: 0, p2Fail: 0, both: 0, lFailOnly: 0, p2FailOnly: 0, neither: 0 };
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
  console.log('l=' + s.l, 'alpha=' + s.alpha.toFixed(3), 'band=' + s.inBand, 'n=' + s.n, 'lFail=' + s.lFail, 'both=' + s.both, 'lFailOnly=' + s.lFailOnly, 'type=' + s.type, 'ms=' + (Date.now() - t0));
}
fs.writeFileSync('out-mirror-band-' + PMAX + '.json', JSON.stringify({ PMAX, nPrimes: primes.length, rows, elapsedMs: Date.now() - t0 }, null, 1));
console.log('done ms', Date.now() - t0);