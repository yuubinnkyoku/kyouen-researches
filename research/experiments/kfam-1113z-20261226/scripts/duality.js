#!/usr/bin/env node
// duality.js — K-2ADIC duality check on the published witness roster (K3432/K3433 mscan outputs).
// Usage: node duality.js mscan-2-3.json mscan-4-60.json mscan-61-90.json mscan-91-120.json
// For every witness (hit with integer k) verify: h odd => k ≡ 0 (mod 4); h even => k ≡ 1 (mod 4).
'use strict';
const fs = require('fs');
const files = process.argv.slice(2);
let n = 0, viol = [];
const dist = {};
for (const f of files) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const band of d.perH) {
    for (const w of band.hits) {
      if (!w.kInt) { viol.push({ h: band.h, t: w.t, b: w.b, reason: 'non-integer k' }); continue; }
      n++;
      const k = Number(w.k), h = band.h;
      const pred = (h % 2 === 1) ? 0 : 1;
      const key = (h % 2 === 1 ? 'h-odd,k%4=' : 'h-even,k%4=') + (k % 4);
      dist[key] = (dist[key] || 0) + 1;
      if (k % 4 !== pred) viol.push({ h, t: w.t, b: w.b, k, kmod4: k % 4 });
    }
  }
}
console.log(JSON.stringify({ mode: 'duality', files, witnesses: n, violations: viol.length, distribution: dist, allPass: viol.length === 0, samples: viol.slice(0, 5) }));
