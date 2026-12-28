'use strict';
const { H } = require('./engine.js');
const { d8claim: v22 } = require('./claims_d8_v22.js');
function scan(X, s) {
  const sig = s % 2; const dev = []; let bad = 0; const badk = [];
  for (let k = 1; k <= 12; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
    if (v22(s, X, k) !== e) { bad++; badk.push('k' + k + '(v22=' + v22(s, X, k) + ',e=' + e + ')'); }
  }
  const R = X.slice(0, X.length - 2);
  const d = Math.min(...R);
  const W = d - 2;
  let lawok = true;
  for (let k = 1; k <= 12; k++) {
    const expect2 = (k % 2 !== sig) && k <= W;
    const dk = dev.find(t => +t.split(':')[0] === k);
    const actual2 = dk && dk.split(':')[1] === '2';
    if (expect2 !== !!actual2) lawok = false;
    if (dk && dk.split(':')[1] === 'f') lawok = false;
  }
  console.log('[' + X.join(',') + ']@' + s + ' sig=' + sig + ' d=' + d + ' W=' + W + ' dev{' + dev.join(' ') + '} lawok=' + lawok + ' bad=' + bad + (bad ? ' ' + badk.join(' ') : ''));
}
// [a,b,c,d,3,1] R4, s=26..34
for (let s = 26; s <= 34; s++) for (let a = 5; a <= 14; a++) for (let b = 5; b <= a; b++) for (let c = 5; c <= b; c++) for (let d = 5; d <= c; d++) {
  if (a + b + c + d + 4 === s) scan([a, b, c, d, 3, 1], s);
}
// [a^5,3,1] R5
for (let a = 5; a <= 7; a++) scan(new Array(5).fill(a).concat([3, 1]), 5 * a + 4);
console.log('done');
