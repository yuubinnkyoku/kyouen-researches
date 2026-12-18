'use strict';
// Extract the violating (alpha_l, alpha_p) pairs for fringe-M primes near the
// mirror C-band edges. Type C means: every l*p^2 failure sits on a failing p^2
// (alpha_p >= 37.7612 deg). Fringe M primes have lFailOnly > 0: failures on
// NON-failing p^2 (alpha_p < 37.7612). Map the incipient violating region.
const L = require('./lib.js');
const fs = require('fs');

const PMAX = 30000;
const isc = L.sieveOdd(Math.max(PMAX, 50000));
const fringe = [14033,12689,23369,47917,29401,35597,9293,11321,21433,433,2897,9109,7541,6121,12377,30937,36749,47309];
const primes = [];
for (let p = 5; p <= PMAX; p += 2) {
  if (isc[p] || p % 4 !== 1) continue;
  const [u, v] = L.cornacchia(p);
  primes.push({ p, u, v, alpha: Math.atan2(v, u) * 180 / Math.PI });
}
function p2fail(rec) {
  const R = Math.abs(rec.u * rec.u - rec.v * rec.v), I = 2 * rec.u * rec.v;
  const a = Math.min(R, I), b = Math.max(R, I);
  return BigInt(b) * BigInt(b) >= 15n * BigInt(a) * BigInt(a);
}
const out = [];
for (const l of fringe) {
  const [lu, lv] = L.cornacchia(l);
  const lalpha = Math.atan2(lv, lu) * 180 / Math.PI;
  const viol = [];
  for (const rec of primes) {
    if (rec.p === l) continue;
    const pf = p2fail(rec);
    if (pf) continue; // only lFailOnly violations
    const pts = L.assembleCircleClass([[lu, lv, 1], [rec.u, rec.v, 2]], 1);
    const r = L.WD(pts);
    if (r.fail) viol.push({ p: rec.p, alpha_p: rec.alpha });
  }
  out.push({ l, alpha_l: lalpha, nViol: viol.length, viol });
  console.log('l=' + l, 'alpha_l=' + lalpha.toFixed(3), 'nViol=' + viol.length,
    'alpha_p:', viol.map(x => x.p + ':' + x.alpha_p.toFixed(2)).join(' '));
}
fs.writeFileSync('out-fringe-pairs-30000.json', JSON.stringify({ PMAX, out }, null, 1));
console.log('done');