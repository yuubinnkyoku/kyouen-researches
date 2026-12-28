'use strict';
const fs = require('fs');
const { def3d8claim } = require('./claims_def3d8.js');
const lines = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n');
let bad = 0, n = 0;
const badex = [];
for (const ln of lines) {
  const o = JSON.parse(ln);
  const X = o.X.split(',').map(Number);
  const v = def3d8claim(o.s, X);
  n++;
  if (v !== o.v) { bad++; if (badex.length < 15) badex.push(o.s + ' ' + o.X + ' exp=' + o.v + ' got=' + v); }
}
console.log('n=' + n + ' bad=' + bad);
for (const b of badex) console.log('  ' + b);
