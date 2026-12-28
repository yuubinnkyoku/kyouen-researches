'use strict';
const { H } = require('./engine.js');
const { d8claim: v21 } = require('./claims_d8_v21.js');
function scan(X, s, KMAX) {
  const sig = s % 2; const dev = []; let bad = 0; const badk = [];
  for (let k = 1; k <= KMAX; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
    if (v21(s, X, k) !== e) { bad++; badk.push('k' + k + '(v21=' + v21(s, X, k) + ',e=' + e + ')'); }
  }
  console.log('[' + X.join(',') + ']@' + s + ' sig=' + sig + ' dev{' + dev.join(' ') + '} bad=' + bad + (bad ? ' ' + badk.join(' ') : ''));
}
scan([5, 5, 5, 5, 5, 3, 3, 1, 1, 1, 1], 35, 8);
scan([6, 6, 6, 6, 6, 3, 3, 1, 1, 1, 1], 40, 8);
console.log('done');
