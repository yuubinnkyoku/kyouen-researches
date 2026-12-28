'use strict';
const { H } = require('./engine.js');
const { d8claim: v21 } = require('./claims_d8_v21.js');
function scan(X, s, KMAX, label) {
  const sig = s % 2; const dev = []; let bad = 0; const badk = [];
  for (let k = 1; k <= KMAX; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
    if (v21(s, X, k) !== e) { bad++; badk.push('k' + k + '(v21=' + v21(s, X, k) + ',e=' + e + ')'); }
  }
  console.log(label + ' [' + X.join(',') + ']@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=' + bad + (bad ? ' ' + badk.join(' ') : ''));
}
// D1: complete [a,b,c,3,3,1^4] s=29..32
for (let s = 29; s <= 32; s++) for (let a = 5; a <= 16; a++) for (let b = 5; b <= a; b++) for (let c = 5; c <= b; c++) {
  if (a + b + c + 10 === s) scan([a, b, c, 3, 3, 1, 1, 1, 1], s, 12, 'D1');
}
// D2: R4 [a,b,c,d,3,3,1^4] s=29..33
for (let s = 29; s <= 33; s++) for (let a = 5; a <= 12; a++) for (let b = 5; b <= a; b++) for (let c = 5; c <= b; c++) for (let d = 5; d <= c; d++) {
  if (a + b + c + d + 10 === s) scan([a, b, c, d, 3, 3, 1, 1, 1, 1], s, 12, 'D2');
}
// D3: n3=3,4 sigma=1: [R,3^j,1^4]
for (const j of [3, 4]) for (let s = 24; s <= 32; s++) for (let a = 5; a <= 12; a++) for (let b = 5; b <= a; b++) {
  if (a + b + 3 * j + 4 === s) scan([a, b].concat(new Array(j).fill(3)).concat([1, 1, 1, 1]), s, 12, 'D3');
}
for (const j of [3, 4]) for (let a = 5; a <= 10; a++) scan(new Array(3).fill(a).concat(new Array(j).fill(3), [1, 1, 1, 1]), 3 * a + 3 * j + 4, 12, 'D3s');
console.log('done');
