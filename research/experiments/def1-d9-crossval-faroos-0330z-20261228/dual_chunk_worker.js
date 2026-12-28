'use strict';
// worker: chunk file -> check BOTH DEF1-D9 laws against engine.
const fs = require('fs');
const { H } = require('./engine.js');
const { def1d9claim: mine } = require('./claims_def1d9.js');
const { def1d9claim: theirs } = require('./claims_k3594.js');
const chunk = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let tot = 0, badMine = 0, badTheirs = 0;
for (const row of chunk){
  tot++;
  const X = row.split(',').map(Number);
  const s = X.reduce((a,b)=>a+b,0);
  const v = H(s - 1, X, s - 10);
  if (v !== mine(s, X)) { badMine++; if (badMine<=5) console.log('BAD-MINE ' + row + ' v=' + v); }
  if (s >= 11 && v !== theirs(s, X)) { badTheirs++; if (badTheirs<=5) console.log('BAD-K3594 ' + row + ' v=' + v); }
}
console.log('chunk tot=' + tot + ' badMine=' + badMine + ' badK3594=' + badTheirs);
