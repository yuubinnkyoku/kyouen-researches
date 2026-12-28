'use strict';
const rows = JSON.parse(require('fs').readFileSync('census_d9.json','utf8'));
const { def1d9claim } = require('./claims_def1d9.js');
let bad = 0, tot = 0;
for (const row of rows){
  tot++;
  const X = row.X.split(',').map(Number);
  const w = def1d9claim(row.s, X);
  if (w !== row.v){ bad++; if (bad <= 30) console.log('BAD s=' + row.s + ' X=' + row.X + ' v=' + row.v + ' claim=' + w); }
}
console.log('tot=' + tot + ' bad=' + bad);
