'use strict';
// Check claims_def5d9 against a census dump: H(s-5,X,s-14), s=14..24.
const { def5d9claim } = require('./claims_def5d9.js');
const fs = require('fs');
const file = process.argv[2];
let n = 0, bad = 0;
for (const line of fs.readFileSync(file, 'utf8').trim().split('\n')) {
  const row = JSON.parse(line);
  const X = row.X.split(',').map(Number);
  const c = def5d9claim(row.s, X);
  n++;
  if (c !== row.v) { bad++; if (bad <= 10) console.log('BAD s=' + row.s + ' X=[' + row.X + '] engine=' + row.v + ' claim=' + c); }
}
console.log('census check: n=' + n + ' bad=' + bad);
