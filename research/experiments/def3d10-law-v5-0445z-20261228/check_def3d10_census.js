'use strict';
const fs = require('fs');
const { def3d10claim } = require('./claims_def3d10.js');
let tot = 0, bad = 0;
const badEx = [];
for (const ln of fs.readFileSync('/tmp/cens_d3d10_13_24.jsonl', 'utf8').trim().split('\n')) {
  const o = JSON.parse(ln);
  const X = o.X.split(',').map(Number);
  tot++;
  const v = def3d10claim(o.s, X);
  if (v !== o.v) { bad++; if (badEx.length < 15) badEx.push(o.s + ':' + o.X + ' engine=' + o.v + ' claim=' + v); }
}
console.log('census s=13..24: tot=' + tot + ' bad=' + bad);
for (const e of badEx) console.log('  ' + e);
