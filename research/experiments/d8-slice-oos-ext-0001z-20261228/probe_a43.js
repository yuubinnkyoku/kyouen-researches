'use strict';
// E15 probe: [a,4,3^j] census families, a=5..12, j=3..8, k<=12.
// Law: a=6 -> k0 only; a>=7 -> k%!sigma k<=3 -> 2; a=5 -> j odd only.
const { H } = require('./engine.js');
const { d8claim: v2 } = require('./claims_d8_v2.js');
for (let a = 5; a <= 12; a++) for (let j = 3; j <= 8; j++) {
  const s = a + 4 + 3 * j, X = [a, 4]; for (let q = 0; q < j; q++) X.push(3);
  const sig = s % 2; const dev = []; let bad = 0, badk = [];
  for (let k = 1; k <= 12; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + e);
    if (v2(s, X, k) !== e) { bad++; badk.push('k' + k + '(v2=' + v2(s, X, k) + ',e=' + e + ')'); }
  }
  console.log('[' + a + ',4,3^' + j + ']@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=' + bad + (badk.length ? ' ' + badk.join(' ') : ''));
}
