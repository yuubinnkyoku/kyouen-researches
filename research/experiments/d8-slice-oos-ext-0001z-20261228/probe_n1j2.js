'use strict';
// nR=1 j=2 window probe, KMAX=22: [m,3,3] W = m-5 exact (earlier W=13/14
// "saturation" in probe_all3.out was a KMAX=14 truncation artifact).
const { H } = require('./engine.js');
const { d8claim: v2 } = require('./claims_d8_v2.js');
for (let m = 16; m <= 28; m++) {
  const s = m + 6, X = [m, 3, 3], sig = s % 2;
  const dev = []; let bad = 0, badk = [];
  for (let k = 1; k <= 22; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + e);
    if (v2(s, X, k) !== e) { bad++; badk.push('k' + k + '(v2=' + v2(s, X, k) + ',e=' + e + ')'); }
  }
  console.log('[' + m + ',3,3]@' + (m + 6) + ' sig=' + sig + ' W=' + (dev.length ? dev[dev.length - 1].split(':')[0] : 0) + ' dev{' + dev.join(' ') + '} bad=' + bad + (badk.length ? ' ' + badk.join(' ') : ''));
}
