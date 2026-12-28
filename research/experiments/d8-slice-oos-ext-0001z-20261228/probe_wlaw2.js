'use strict';
const { H } = require('./engine.js');
const { d8claim: v22 } = require('./claims_d8_v22.js');
function scan(X, s) {
  const sig = s % 2; const dev = []; let bad = 0; const badk = [];
  for (let k = 1; k <= 12; k++) {
    const e = H(s + k, X, s - 8);
    if (e !== sig) dev.push(k + ':' + (e === (sig + 1) % 2 ? 'f' : e));
    if (v22(s, X, k) !== e) { bad++; badk.push('k' + k + '(v22=' + v22(s, X, k) + ',e=' + e + ')'); }
  }
  const R = X.slice(0, X.length - 2);
  const c = Math.min(...R);
  const W = c - ((c % 2 === sig) ? 1 : 0);
  let lawok = true;
  for (let k = 1; k <= 12; k++) {
    const expect2 = (k % 2 !== sig) && k <= W;
    const d = dev.find(t => +t.split(':')[0] === k);
    const actual2 = d && d.split(':')[1] === '2';
    if (expect2 !== !!actual2) lawok = false;
    if (d && d.split(':')[1] === 'f') lawok = false;
  }
  console.log('[' + X.join(',') + ']@' + s + ' sig=' + sig + ' c=' + c + ' W=' + W + ' dev{' + dev.join(' ') + '} lawok=' + lawok + ' bad=' + bad + (bad ? ' ' + badk.join(' ') : ''));
}
// [R,3,3] with min(R) in {9,10}: R length 3: [a,b,c]; length 4: [a,b,c,c'] with min c
for (let s = 31; s <= 36; s++) {
  for (const c of [9, 10]) {
    for (let a = c; a <= 20; a++) for (let b = c; b <= a; b++) {
      if (a + b + c + 6 === s) scan([a, b, c, 3, 3], s);
      for (let d = c; d <= b; d++) if (a + b + d + c + 6 === s) scan([a, b, d, c, 3, 3], s);
    }
  }
}
console.log('done');
