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
console.log('=== A [a,b,c,2,1] non-eq c=5..10 ===');
for (let s = 24; s <= 34; s++) for (let a = 5; a <= 16; a++) for (let b = 5; b <= a; b++) for (let c = 5; c <= Math.min(b, 10); c++) {
  if (a === b && b === c) continue;
  if (a + b + c + 3 === s) scan([a, b, c, 2, 1], s, 12, 'A');
}
console.log('=== B [a,b,c,d,2,1] R4 ===');
for (let s = 24; s <= 34; s++) for (let a = 5; a <= 14; a++) for (let b = 5; b <= a; b++) for (let c = 5; c <= b; c++) for (let d = 5; d <= c; d++) {
  if (a + b + c + d + 3 === s) scan([a, b, c, d, 2, 1], s, 12, 'B');
}
console.log('=== C [a^j,2,1] j=5,6 ===');
for (let j = 5; j <= 6; j++) for (let a = 5; a <= 8; a++) scan(new Array(j).fill(a).concat([2, 1]), j * a + 3, 12, 'C');
console.log('=== D [a,b,c,3,3,1^4] ===');
for (let s = 24; s <= 32; s++) for (let a = 5; a <= 14; a++) for (let b = 5; b <= a; b++) for (let c = 5; c <= b; c++) {
  if (a + b + c + 6 + 4 === s) scan([a, b, c, 3, 3, 1, 1, 1, 1], s, 12, 'D');
}
console.log('done');
