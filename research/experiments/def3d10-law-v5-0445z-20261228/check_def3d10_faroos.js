'use strict';
// Check DEF3-D10 claim against far-OOS dump s=31..34 (37,644 families).
const fs = require('fs');
const { def3d10claim } = require('./claims_def3d10.js');
let tot = 0, bad = 0;
const badEx = [];
for (const ln of fs.readFileSync('/tmp/oos_d3d10_31_34.jsonl', 'utf8').trim().split('\n')) {
  const o = JSON.parse(ln);
  const X = o.X.split(',').map(Number);
  tot++;
  if (def3d10claim(o.s, X) !== o.v) { bad++; if (badEx.length < 10) badEx.push(o.s + ':' + o.X + ' eng=' + o.v); }
}
console.log('faroos_def3d10 s=31..34: tot=' + tot + ' bad=' + bad);
for (const e of badEx) console.log('  ' + e);
