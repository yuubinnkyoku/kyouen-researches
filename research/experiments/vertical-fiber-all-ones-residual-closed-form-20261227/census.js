'use strict';
const { H, Hraw } = require('./engine.js');
// all-ones family f(k,z,R) = H(R;(1^k);z)
const KMAX = 14, ZMAX = 60, RMAX = 140;
const f = {};
for (let k = 1; k <= KMAX; k++) {
  const X = new Array(k).fill(1);
  for (let z = 0; z <= ZMAX; z++) {
    for (let R = 0; R <= RMAX; R++) {
      f[k + ',' + z + ',' + R] = H(R, X.slice(), z);
    }
  }
}
// cross-check raw engine on a sub-box
let cross = 0, crossBad = 0;
for (let k = 1; k <= 6; k++) {
  const X = new Array(k).fill(1);
  for (let z = 0; z <= 12; z++) for (let R = 0; R <= 24; R++) {
    const a = H(R, X.slice(), z), b = Hraw(R, X.slice(), z);
    cross++; if (a !== b) crossBad++;
  }
}
// report: for each (k,z): set of R with f=2, and pattern of f in R
const lines = [];
for (let k = 1; k <= KMAX; k++) {
  for (let z = 0; z <= ZMAX; z++) {
    const twos = [];
    const seq = [];
    for (let R = 0; R <= RMAX; R++) {
      const v = f[k + ',' + z + ',' + R];
      seq.push(v);
      if (v === 2) twos.push(R);
    }
    lines.push({ k, z, twos, seq: seq.join('') });
  }
}
console.log(JSON.stringify({ cross, crossBad, lines }, null, 0));
