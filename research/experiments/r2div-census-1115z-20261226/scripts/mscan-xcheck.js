#!/usr/bin/env node
// mscan-xcheck.js — external cross-check: every published K3432 mscan witness
// (kernel-side k=3, D=h class; h=4..120, total 1831) must appear in the
// witness set produced by the independent census of r2div.js
// (witness = canonical b>t>h, t===b mod 2, Case A m<2h^2, root-1 integral,
//  acceptance A3<A2 [automatic by ACCEPT-AUTO], kx-primitive).
// m = tb/k where k is the K-PARAM parameter (K-DIV: m|tb for all witnesses).
// Usage: node mscan-xcheck.js <witset-2-120.json> <mscan-4-60.json> <mscan-61-90.json> <mscan-91-120.json>
'use strict';
const fs = require('fs');
const wit = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const wset = new Set(wit.rows.map(r => r.join('|')));
let total = 0, inSet = 0, missing = [];
for (const f of process.argv.slice(3)) {
  const ms = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const p of ms.perH) {
    for (const hit of p.hits) {
      total++;
      const t = hit.t, b = hit.b, k = BigInt(hit.k);
      const tb = BigInt(t) * BigInt(b);
      if (tb % k !== 0n) { missing.push({ h: p.h, hit, kind: 'k-does-not-divide' }); continue; }
      const m = Number(tb / k);
      const key = `${p.h}|${m}|${t}|${b}`;
      if (wset.has(key)) inSet++;
      else if (missing.length < 20) missing.push({ h: p.h, m, t, b, k: hit.k });
    }
  }
}
console.log(JSON.stringify({ total, inSet, missingCount: total - inSet, missing: missing.slice(0, 20) }, null, 1));
