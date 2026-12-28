'use strict';
const fs = require('fs');
const { def2d10claim } = require('./claims_def2d10.js');
let tot = 0, bad = 0;
const bads = [];
for (const f of process.argv.slice(2)) {
  for (const ln of fs.readFileSync(f, 'utf8').trim().split('\n')) {
    const { s, X, v } = JSON.parse(ln);
    tot++;
    const arr = X.split(',').map(Number);
    const c = def2d10claim(s, arr);
    if (c !== v) { bad++; if (bads.length < 40) bads.push('s=' + s + ' X=' + X + ' v=' + v + ' claim=' + c); }
  }
}
console.log('tot=' + tot + ' bad=' + bad);
console.log(bads.join('\n'));
