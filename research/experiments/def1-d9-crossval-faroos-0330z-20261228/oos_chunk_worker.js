'use strict';
// worker: reads a chunk file (JSON array of families), checks engine vs claim.
const fs = require('fs');
const { H } = require('./engine.js');
const { def1d9claim } = require('./claims_def1d9.js');
const chunk = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let tot = 0, bad = 0;
for (const row of chunk){
  tot++;
  const X = row.split(',').map(Number);
  const s = X.reduce((a,b)=>a+b,0);
  const v = H(s - 1, X, s - 10);
  if (v !== def1d9claim(s, X)) { bad++; if (bad <= 10) console.log('BAD ' + row + ' v=' + v); }
}
console.log('chunk tot=' + tot + ' bad=' + bad);
