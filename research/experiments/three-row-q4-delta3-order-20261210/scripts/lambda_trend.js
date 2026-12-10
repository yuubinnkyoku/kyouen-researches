// lambda_trend.js â per-profile growth diagnostics for T(v) series.
// For each (profile, comp) series: empirical local degree estimate
// d_loc = log(T(m2)/T(m1))/log(m2/m1) over the last available pair, and
// lambda_hat = T(m)/m^(|v|-3) at the two largest m. Contribution to
// kappa3 needs d_loc -> |v|-3 with lambda converging; d_loc > |v|-3 means
// a DIVERGENT contribution (kappa3 would not exist as a finite constant).
'use strict';
const fs = require('fs');
const files = process.argv.slice(2);
const recs = [];
for (const f of files) {
  for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
    const s = line.trim();
    if (!s.startsWith('{')) continue;
    try { const o = JSON.parse(s); if (o.m !== undefined && o.perProfile) recs.push(o); } catch (e) {}
  }
}
recs.sort((a, b) => a.m - b.m);
const ms = recs.map(r => r.m);
const series = new Map();
for (const r of recs) for (const pp of r.perProfile) {
  const key = pp.u.join(',');
  for (let c = 0; c < 4; c++) {
    const k = key + '|C' + c;
    if (!series.has(k)) series.set(k, []);
    series.get(k).push([r.m, Number(pp.comp[c])]);
  }
  if (!series.has(key)) series.set(key, []);
  series.get(key).push([r.m, Number(pp.triples)]);
}
const rows = [];
for (const [k, s] of series) {
  const u = k.split('|')[0].split(',').map(Number);
  const vv = u[0] + u[1] + u[2];
  const dExp = vv - 3;
  const srt = s.slice().sort((a, b) => a[0] - b[0]);
  const [m1, t1] = srt[srt.length - 2], [m2, t2] = srt[srt.length - 1];
  if (t2 === 0) continue;
  const dLoc = Math.log(t2 / t1) / Math.log(m2 / m1);
  const lam1 = t1 / Math.pow(m1, dExp), lam2 = t2 / Math.pow(m2, dExp);
  const denom = [1, 1, 2, 6][3 - u[0]] * [1, 1, 2, 6][3 - u[1]] * [1, 1, 2, 6][3 - u[2]];
  const contrib2 = 216 * lam2 / denom;
  rows.push({ k, vv, dExp, dLoc, lam1, lam2, contrib2, t2, m2 });
}
rows.sort((a, b) => b.contrib2 - a.contrib2);
console.log('key        |v| dExp dLoc   lam(m-1)  lam(m)   contrib216  T(last)');
for (const r of rows.filter(r => r.contrib2 > 0.5 || r.dLoc > r.dExp + 0.3))
  console.log([r.k, r.vv, r.dExp, r.dLoc.toFixed(3), r.lam1.toFixed(4), r.lam2.toFixed(4), r.contrib2.toFixed(1), r.t2].join(' '));
console.log('--- sum of contrib216 over all series at m=' + ms[ms.length - 1] + ':');
let tot = 0; for (const r of rows) tot += r.contrib2;
console.log(tot.toFixed(1));
