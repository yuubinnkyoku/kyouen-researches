'use strict';
// worker: chunk file -> check DEF2-D10 law (H(s-2,X,s-12)) against engine, per-s process.
const fs = require('fs');
const { H } = require('./engine.js');
const { def2d10claim } = require('./claims_def2d10.js');
const chunk = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let tot = 0, bad = 0;
for (const row of chunk){
  tot++;
  const X = row.split(',').map(Number);
  const s = X.reduce((a,b)=>a+b,0);
  const v = H(s - 2, X, s - 12);
  if (v !== def2d10claim(s, X)) { bad++; if (bad <= 10) console.log('BAD ' + row + ' v=' + v); }
}
console.log('chunk tot=' + tot + ' bad=' + bad);
