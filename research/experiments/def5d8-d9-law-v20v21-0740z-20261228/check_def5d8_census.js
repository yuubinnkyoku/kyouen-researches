'use strict';
// Check claims_def5d8 against a census dump: H(s-5,X,s-13), s=13..24.
const { def5d8claim } = require('./claims_def5d8.js');
const fs = require('fs');
const file = process.argv[2];
let n = 0, bad = 0;
for (const line of fs.readFileSync(file, 'utf8').trim().split('\n')) {
  const row = JSON.parse(line);
  const X = row.X.split(',').map(Number);
  const c = def5d8claim(row.s, X);
  n++;
  if (c !== row.v) { bad++; if (bad <= 10) console.log('BAD s=' + row.s + ' X=[' + row.X + '] engine=' + row.v + ' claim=' + c); }
}
console.log('census check: n=' + n + ' bad=' + bad);
