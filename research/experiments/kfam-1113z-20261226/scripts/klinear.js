#!/usr/bin/env node
// klinear.js — verify the master LINEAR identity and K-DIV-H on the published
// witness roster (K3432/K3433 mscan outputs).
//
// Master linear identity (derived from the published kscan equation
// ((k-1)t+kh)((k-1)b+kh) = k*h^2*(2k^2-2k+1) by expanding and adding (k-1)h^2):
//   (k-1)*A1 + k*h*(t+b) = (2k^2-1)*h^2        with A1 = tb + h^2.
// K-DIV-H: reducing mod h gives h/gcd(h,k-1) | A1; primitivity gcd(A1,2h)=1
// then forces h | k-1, i.e. k = j*h + 1.
//
// Usage: node klinear.js mscan-2-3.json mscan-4-60.json mscan-61-90.json mscan-91-120.json
'use strict';
const fs = require('fs');
const files = process.argv.slice(2);
let n = 0, idViol = [], hdivViol = [], jfamViol = [];
const dist = {};
for (const f of files) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const band of d.perH) {
    const h = BigInt(band.h);
    for (const w of band.hits) {
      if (!w.kInt) continue;
      n++;
      const k = BigInt(w.k), t = BigInt(w.t), b = BigInt(w.b);
      const A1 = t * b + h * h;
      // linear identity
      const lhs = (k - 1n) * A1 + k * h * (t + b);
      const rhs = (2n * k * k - 1n) * h * h;
      if (lhs !== rhs) idViol.push({ h: band.h, t: w.t, b: w.b, k: w.k });
      // K-DIV-H: h | k-1
      if ((k - 1n) % h !== 0n) hdivViol.push({ h: band.h, t: w.t, b: w.b, k: w.k });
      const j = (k - 1n) / h;
      // J-FAM-REDUCE: (jt+jh+1)(jb+jh+1) == (jh+1)((jh+1)^2 + (jh)^2)
      const jfL = (j * t + j * h + 1n) * (j * b + j * h + 1n);
      const jfR = k * (k * k + (k - 1n) * (k - 1n));
      if (jfL !== jfR) jfamViol.push({ h: band.h, t: w.t, b: w.b, k: w.k });
      const key = j === 1n ? 'j=1 (Family A)' : j <= 4n ? ('j=' + j.toString()) : j <= 16n ? ('j<=' + j.toString()) : 'j>16';
      dist[key] = (dist[key] || 0) + 1;
    }
  }
}
console.log(JSON.stringify({
  mode: 'klinear', files, witnesses: n,
  identityViolations: idViol.length, hDivViolations: hdivViol.length, jfamViolations: jfamViol.length,
  allPass: idViol.length === 0 && hdivViol.length === 0 && jfamViol.length === 0,
  idSamples: idViol.slice(0, 5), hdivSamples: hdivViol.slice(0, 5), jfamSamples: jfamViol.slice(0, 5), dist
}));
