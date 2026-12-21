#!/usr/bin/env node
'use strict';
const fs = require('fs');
function members(p) {
  const t = fs.readFileSync(p, 'utf8');
  const m = t.match(/members=\[([^\]]*)\]/);
  if (!m) throw new Error('no members in ' + p);
  const s = m[1].trim();
  return s === '' ? [] : s.split(',').map(Number);
}
let A = [], B = [];
for (let c = 1; c <= 8; c++) { A = A.concat(members('out/a_q65536_c' + c + '.txt')); B = B.concat(members('out/b_q65536_c' + c + '.txt')); }
A = [...new Set(A)].sort((a, b) => a - b); B = [...new Set(B)].sort((a, b) => a - b);
console.log('A members (' + A.length + '): ' + JSON.stringify(A));
console.log('B members (' + B.length + '): ' + JSON.stringify(B));
console.log('A==B: ' + (JSON.stringify(A) === JSON.stringify(B)));
let ta = 0, tb = 0, badA = 0, badB = 0;
for (let c = 1; c <= 8; c++) {
  const a = fs.readFileSync('out/a_q65536_c' + c + '.txt', 'utf8').match(/checked=(\d+) bad=(\d+)/);
  const b = fs.readFileSync('out/b_q65536_c' + c + '.txt', 'utf8').match(/checked=(\d+) bad=(\d+)/);
  ta += +a[1]; badA += +a[2]; tb += +b[1]; badB += +b[2];
}
console.log('third-channel A: checked=' + ta + ' bad=' + badA + ' ; B: checked=' + tb + ' bad=' + badB);
