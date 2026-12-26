#!/usr/bin/env node
// kident-verify.js — verify on all published witnesses (recomputed from h,t,b,k):
//  (1) m = tb/k integer, n = 2h^2*k, m+n = (t+h)(b+h), mn = 2h^2*tb (system)
//  (2) k = (y2+y3)/h with y3 = (tb+h^2-m)/(2h)  (K-HEIGHT identity)
//  (3) ((k-1)t+kh)((k-1)b+kh) = k*h^2*(2k^2-2k+1)
//  (4) root-1 integrality 2h | tb+h^2-m, and A3 = m-h(t+b) < A2 = tb-h^2
//  (5) Case A: m < 2h^2
// Usage: node kident-verify.js <dir-with-mscan-jsons>
'use strict';
const fs = require('fs');
const dir = process.argv[2] || '.';
const path = require('path');
const files = ['mscan-4-60.json','mscan-61-90.json','mscan-91-120.json'].map(f => path.join(dir, f));
let n = 0; const bad = [];
for (const f of files) {
  const j = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const per of j.perH) for (const w of per.hits) {
    n++;
    const h = BigInt(per.h), t = BigInt(w.t), b = BigInt(w.b), k = BigInt(w.k);
    const tb = t * b, H2 = h * h;
    const m = tb / k, nn = 2n * H2 * k;
    if (tb % k !== 0n) bad.push(['k-int', per.h, w.M]);
    if (m + nn !== (t + h) * (b + h)) bad.push(['sys-sum', per.h, w.M]);
    if (m * nn !== 2n * H2 * tb) bad.push(['sys-prod', per.h, w.M]);
    const y2 = (t + b) / 2n, y3 = (tb + H2 - m) / (2n * h);
    if ((tb + H2 - m) % (2n * h) !== 0n) bad.push(['root1-int', per.h, w.M]);
    if (y2 + y3 !== k * h) bad.push(['kident', per.h, w.M]);
    const lhs = ((k - 1n) * t + k * h) * ((k - 1n) * b + k * h);
    if (lhs !== k * H2 * (2n * k * k - 2n * k + 1n)) bad.push(['kparam-eq', per.h, w.M]);
    const A3 = m - h * (t + b), A2 = tb - H2;
    if (!(A3 < A2)) bad.push(['A3<A2', per.h, w.M]);
    if (!(m < 2n * H2)) bad.push(['caseA', per.h, w.M]);
  }
}
console.log(JSON.stringify({ nWitness: n, nBad: bad.length, bad: bad.slice(0, 5) }));
