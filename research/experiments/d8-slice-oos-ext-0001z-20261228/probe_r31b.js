'use strict';
const { H } = require('./engine.js');
const { d8claim: v2 } = require('./claims_d8_v2.js');
// extended: c=7..12, s=24..38, k<=12; report per-family dev signature + v2 bad
for (let s = 24; s <= 38; s++) {
  for (let a = 5; a <= 20; a++) for (let b = 5; b <= a; b++) for (let c = 7; c <= Math.min(b, 12); c++) {
    if (a === b && b === c) continue;
    for (const tail of [[3, 1], [3, 2]]) {
      if (a + b + c + tail[0] + tail[1] !== s) continue;
      const X = [a, b, c].concat(tail), sig = s % 2;
      const dev = []; let bad = 0, badk = [];
      for (let k = 1; k <= 12; k++) {
        const e = H(s + k, X, s - 8);
        if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
        if (v2(s, X, k) !== e) { bad++; badk.push('k' + k + '(v2=' + v2(s, X, k) + ',e=' + e + ')'); }
      }
      console.log('[' + X.join(',') + ']@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=' + bad + (bad ? ' ' + badk.join(' ') : ''));
    }
  }
}
console.log('done');
