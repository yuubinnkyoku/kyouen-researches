'use strict';
// Equivalence check: my claims_def2d8.js (0415z lane) vs K3601 claims_def2d8.js
// (0330z lane, commit 8fd7da93b3) over ALL families s=10..34 in local dumps.
const fs = require('fs');
const mine = require('./claims_def2d8.js');
const theirs = require('./claims_def2d8_k3601.js');
const files = [
  './census_def2d8_10_24.jsonl',
  './oos_def2d8_25_34.jsonl',
];
let tot = 0, diff = 0;
const diffEx = [];
for (const f of files) {
  const lines = fs.readFileSync(f, 'utf8').trim().split('\n');
  for (const ln of lines) {
    const o = JSON.parse(ln);
    const s = o.s, X = o.X.split(",").map(Number);
    tot++;
    const a = mine.def2d8claim(s, X);
    const b = theirs.def2d8claim(s, X);
    if (a !== b) { diff++; if (diffEx.length < 10) diffEx.push({s, X, mine: a, theirs: b}); }
  }
}
console.log('tot=' + tot + ' diff=' + diff);
for (const e of diffEx) console.log(JSON.stringify(e));
