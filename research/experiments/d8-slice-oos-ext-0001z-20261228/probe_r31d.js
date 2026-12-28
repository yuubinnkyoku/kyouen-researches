'use strict';
const { H } = require('./engine.js');
const { d8claim: v21 } = require('./claims_d8_v21.js');
// [a,4,3,t] and [a,b,4,3,t] (f4 branch, window k<=3), s<=38, k<=12
let n = 0, bad = 0; const fails = [];
function scan(X, s) {
  const sig = s % 2; n++;
  for (let k = 1; k <= 12; k++) {
    const e = H(s + k, X, s - 8);
    if (v21(s, X, k) !== e) { bad++; if (fails.length < 25) fails.push('[' + X.join(',') + ']@' + s + ' k' + k + ' v21=' + v21(s, X, k) + ' e=' + e); }
  }
}
for (let s = 13; s <= 38; s++) {
  for (let a = 5; a <= 30; a++) for (const t of [1, 2]) if (a + 4 + 3 + t === s) scan([a, 4, 3, t], s);
  for (let a = 5; a <= 24; a++) for (let b = 5; b <= a; b++) for (const t of [1, 2])
    if (a + b + 4 + 3 + t === s) scan([a, b, 4, 3, t], s);
}
console.log('families=' + n + ' bad=' + bad);
fails.forEach(f => console.log('BAD ' + f));
