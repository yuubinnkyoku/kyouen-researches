'use strict';
// Cross-lane D6 equivalence (K3627 precedent): this lane's independently
// extracted DEF5-D6 claim and the K3621 DEF4-D6 canon vs the 0745z lane's
// S6 shape law (K3628), on the K3628 census envelope s<=30.
const { def5d6claim } = require('./claims_def5d6.js');
const { def4d6claim } = require('./claims_def4d6.js');
const { s6, par, parp } = require('./shape_d6_k3628_port.js');
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let a = 0, aBad = 0, b = 0, bBad = 0; const ex = [];
for (let s = 11; s <= 30; s++) {
  for (const X of partitions(s)) {
    a++;
    if (def5d6claim(s, X) !== s6(s, X, par)) { aBad++; if (ex.length < 10) ex.push('D5D6 s=' + s + ' X=' + X.join(',')); }
  }
}
for (let s = 10; s <= 30; s++) {
  for (const X of partitions(s)) {
    b++;
    if (def4d6claim(s, X) !== s6(s, X, parp)) { bBad++; if (ex.length < 10) ex.push('D4D6 s=' + s + ' X=' + X.join(',')); }
  }
}
console.log('XLANE D6: def5d6claim vs S6(kap=5,par): n=' + a + ' bad=' + aBad);
console.log('XLANE D6: def4d6claim vs S6(kap=4,parp): n=' + b + ' bad=' + bBad);
ex.forEach(e => console.log('  ' + e));
process.exit((aBad + bBad) === 0 ? 0 : 1);
