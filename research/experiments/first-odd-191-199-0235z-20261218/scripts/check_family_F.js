'use strict';
// check_family_F.js — verify every config's M lies in the FIRSTHIT family
// F = {2^s * m : s in {0,1}, all odd prime factors of m are 1 mod 4}
// (empirical confirmation of K2560's support-family theorem on new configs).
const fs = require('fs');
function factor(n) {
  const f = {}; let m = n;
  for (let p = 2; p * p <= m; p += (p === 2 ? 1 : 2)) {
    while (m % p === 0) { f[p] = (f[p] || 0) + 1; m /= p; }
  }
  if (m > 1) f[m] = (f[m] || 0) + 1;
  return f;
}
const out = { files: [], allInF: true, total: 0, v2dist: {}, bad: [] };
for (const f of process.argv.slice(2)) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  let inF = 0;
  for (const c of d.configs) {
    out.total++;
    const fac = factor(c.M);
    const v2 = fac[2] || 0;
    out.v2dist[v2] = (out.v2dist[v2] || 0) + 1;
    let ok = v2 <= 1;
    for (const p in fac) if (Number(p) % 4 === 3 && p !== '2') ok = false;
    if (ok) inF++; else { out.bad.push({ file: f, g: c.g, M: c.M, fac }); out.allInF = false; }
  }
  out.files.push({ file: f, q0: d.q0, s: d.s, configs: d.configs.length, inF });
}
console.log(JSON.stringify(out));
