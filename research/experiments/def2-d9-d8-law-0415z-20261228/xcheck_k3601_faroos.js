'use strict';
// Direct engine check of K3601's def2d8claim (0330z lane, commit 8fd7da93b3,
// byte-exact copy verified by git blob sha1 299c385fa61a39abd4bcca123fc54374db39f0ff)
// on far-OOS s=31..34 (engine values from local dumps, 1500-fam chunks).
const fs = require('fs');
const theirs = require('./claims_def2d8_k3601.js');
const files = [
  './oos_def2d8_25_34.jsonl',
];
let tot = 0, bad = 0;
const badEx = [];
for (const f of files) {
  for (const ln of fs.readFileSync(f, 'utf8').trim().split('\n')) {
    const o = JSON.parse(ln);
    if (o.s < 31) continue;
    const X = o.X.split(',').map(Number);
    tot++;
    if (theirs.def2d8claim(o.s, X) !== o.v) { bad++; if (badEx.length < 5) badEx.push(o); }
  }
}
console.log('K3601-law far-OOS s=31..34: tot=' + tot + ' bad=' + bad);
for (const e of badEx) console.log(JSON.stringify(e));
