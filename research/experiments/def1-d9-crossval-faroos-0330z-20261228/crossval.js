'use strict';
// Cross-validate the two independent DEF1-D9 extractions:
//   mine  = claims_def1d9.js (this lane, s>=10, sig-split mu2 table)
//   k3594 = claims_k3594.js (parallel lane, s>=11, parity-unified mu2)
// against (a) my engine census dump s=10..30, (b) law-vs-law pointwise.
const rows = JSON.parse(require('fs').readFileSync('census_d9.json','utf8'));
const { def1d9claim: mine } = require('./claims_def1d9.js');
const { def1d9claim: theirs } = require('./claims_k3594.js');
let tot = 0, badMine = 0, badTheirs = 0, dis10 = 0, dis11p = 0;
const diffs = [];
for (const row of rows){
  tot++;
  const X = row.X.split(',').map(Number);
  if (mine(row.s, X) !== row.v) badMine++;
  if (row.s >= 11 && theirs(row.s, X) !== row.v) { badTheirs++; if (diffs.length < 20) diffs.push('K3594-vs-engine s=' + row.s + ' X=' + row.X + ' v=' + row.v + ' theirs=' + theirs(row.s, X)); }
  if (row.s === 10 && theirs(10, X) !== row.v) dis10++;
  if (row.s >= 11 && mine(row.s, X) !== theirs(row.s, X)) dis11p++;
}
console.log('tot=' + tot + ' badMine=' + badMine + ' badTheirs(s>=11)=' + badTheirs + ' s10-edge-mismatch-of-K3594=' + dis10 + ' law-vs-law mismatch s>=11=' + dis11p);
console.log(diffs.join('\n'));
