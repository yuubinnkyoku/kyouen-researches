'use strict';
// chunked census checker: node check_chunk.js <claimsFile> <s> <KMAX> <fLo> <fHi>
const { H } = require('./engine.js');
const { d8claim } = require('./' + process.argv[2]);
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const s = +process.argv[3], KMAX = +process.argv[4], fLo = +process.argv[5], fHi = +process.argv[6];
const fams = parts(s);
let bad = 0, c = 0;
for (let i = fLo; i < Math.min(fHi, fams.length); i++) {
  const X = fams[i];
  for (let k = 1; k <= KMAX; k++) {
    const exp = H(s + k, X, s - 8);
    const got = d8claim(s, X, k);
    if (got !== exp) { bad++; console.log('BAD s=' + s + ' [' + X.join(',') + '] k' + k + ' got=' + got + ' exp=' + exp); }
    c++;
  }
}
console.log('chunk ' + fLo + '..' + fHi + ' checks=' + c + ' bad=' + bad);
