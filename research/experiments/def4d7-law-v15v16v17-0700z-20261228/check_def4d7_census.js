'use strict';
const fs = require('fs');
const { def4d7claim } = require('./claims_def4d7.js');
const lines = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n');
let bad = 0, n = 0;
for (const ln of lines) {
  const o = JSON.parse(ln);
  const X = o.X.split(',').map(Number);
  n++;
  if (def4d7claim(o.s, X) !== o.v) {
    bad++;
    if (bad <= 20) console.log('BAD s=' + o.s + ' X=' + o.X + ' engine=' + o.v + ' claim=' + def4d7claim(o.s, X));
  }
}
console.log('n=' + n + ' bad=' + bad);
