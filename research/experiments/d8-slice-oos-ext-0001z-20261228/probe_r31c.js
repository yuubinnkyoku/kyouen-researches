'use strict';
const { H } = require('./engine.js');
const { d8claim: v21 } = require('./claims_d8_v21.js');
// P2: [a,b,3,t] and [a,3,t] (R length 1,2), s=20..38, k<=12
// P3: equal-R [a,a,a,3,1] a=10..16, [a,a,a,2,2] a=11..16, k<=14
function scan(X, s, KMAX, label) {
  const sig = s % 2; const dev = []; let bad = 0; const badk = [];
  for (let k = 1; k <= KMAX; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
    if (v21(s, X, k) !== e) { bad++; badk.push('k' + k + '(v21=' + v21(s, X, k) + ',e=' + e + ')'); }
  }
  if (bad) console.log(label + ' [' + X.join(',') + ']@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=' + bad + ' ' + badk.join(' '));
  else console.log(label + ' [' + X.join(',') + ']@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=0');
}
console.log('=== P2 [a,b,3,1]/[a,b,3,2] b>=5 ===');
for (let s = 20; s <= 38; s++) for (let a = 5; a <= 24; a++) for (let b = 5; b <= a; b++)
  for (const t of [1, 2]) if (a + b + 3 + t === s) scan([a, b, 3, t], s, 12, 'P2');
console.log('=== P2 [a,3,1]/[a,3,2] ===');
for (let s = 20; s <= 38; s++) for (let a = 10; a <= 30; a++) for (const t of [1, 2])
  if (a + 3 + t === s) scan([a, 3, t], s, 12, 'P2s');
console.log('=== P3 equal R ===');
for (let a = 10; a <= 16; a++) scan([a, a, a, 3, 1], 3 * a + 4, 14, 'P3');
for (let a = 11; a <= 16; a++) scan([a, a, a, 2, 2], 3 * a + 4, 14, 'P3');
console.log('done');
