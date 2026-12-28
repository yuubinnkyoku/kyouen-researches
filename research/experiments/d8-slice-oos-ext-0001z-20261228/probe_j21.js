'use strict';
const { H } = require('./engine.js');
const { d8claim: v23 } = require('./claims_d8_v23.js');
function scan(X, s) {
  const sig = s % 2; const dev = []; let bad = 0; const badk = [];
  for (let k = 1; k <= 12; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
    if (v23(s, X, k) !== e) { bad++; badk.push('k' + k + '(v23=' + v23(s, X, k) + ',e=' + e + ')'); }
  }
  console.log('[' + X.join(',') + ']@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=' + bad + (bad ? ' ' + badk.join(' ') : ''));
}
for (let j = 6; j <= 11; j++) scan(new Array(j).fill(3).concat([2, 1]), 3 * j + 3);
console.log('done');
