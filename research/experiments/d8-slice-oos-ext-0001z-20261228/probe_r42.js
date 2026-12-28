'use strict';
const { H } = require('./engine.js');
const { d8claim: v22 } = require('./claims_d8_v22.js');
function scan(X, s) {
  const sig = s % 2; const dev = []; let bad = 0; const badk = [];
  for (let k = 1; k <= 10; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
    if (v22(s, X, k) !== e) { bad++; badk.push('k' + k + '(v22=' + v22(s, X, k) + ',e=' + e + ')'); }
  }
  console.log('[' + X.join(',') + ']@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=' + bad + (bad ? ' ' + badk.join(' ') : ''));
}
scan([7, 7, 7, 7, 3, 2], 33);
scan([8, 7, 7, 7, 3, 2], 34);
scan([8, 8, 7, 7, 3, 2], 35);
scan([6, 6, 6, 6, 6, 3, 2], 35);
console.log('done');
