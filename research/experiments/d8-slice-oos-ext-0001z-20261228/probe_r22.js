'use strict';
const { H } = require('./engine.js');
const { d8claim: v2 } = require('./claims_d8_v2.js');
// all [a,b,c,2,2] census families, a>=b>=c>=5, NOT all equal, s=24..34
for (let s = 24; s <= 34; s++) {
  for (let a = 5; a <= 12; a++) for (let b = 5; b <= a; b++) for (let c = 5; c <= b; c++) {
    if (a + b + c + 4 !== s) continue;
    if (a === b && b === c) continue;
    const X = [a, b, c, 2, 2], sig = s % 2;
    const dev = []; let bad = 0, badk = [];
    for (let k = 1; k <= 10; k++) {
      const e = H(s + k, X, s - 8);
      if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
      if (v2(s, X, k) !== e) { bad++; badk.push('k' + k + '(v2=' + v2(s, X, k) + ',e=' + e + ')'); }
    }
    if (dev.length || bad) console.log('[' + a + ',' + b + ',' + c + ',2,2]@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=' + bad + (badk.length ? ' ' + badk.join(' ') : ''));
  }
}
