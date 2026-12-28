'use strict';
const rows = JSON.parse(require('fs').readFileSync('census_d9.json','utf8'));
const { def1d9claim: mine } = require('./claims_def1d9.js');
const { def1d9claim: theirs } = require('./claims_k3594.js');
for (const row of rows){
  if (row.s !== 10) continue;
  const X = row.X.split(',').map(Number);
  if (theirs(10, X) !== row.v) console.log('X=' + row.X + ' v=' + row.v + ' K3594=' + theirs(10, X) + ' mine=' + mine(10, X));
}
