'use strict';
const { H } = require('./engine.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const smin = parseInt(process.argv[2] || '1');
const smax = parseInt(process.argv[3] || '24');
const out = [];
for (let s = smin; s <= smax; s++) {
  for (const X of parts(s)) {
    const v = H(s, X, s - 10);
    out.push(s + ' ' + X.join(',') + ' ' + v);
  }
}
require('fs').writeFileSync(process.argv[4] || 'off0d10_census.txt', out.join('\n') + '\n');
console.log('rows:', out.length);
