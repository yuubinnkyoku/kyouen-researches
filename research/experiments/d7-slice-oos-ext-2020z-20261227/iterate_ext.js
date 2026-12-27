'use strict';
// Census-range checker child: d7claim vs engine over all partitions of s in [SMIN..SMAX], k in [1..KMAX].
const { H } = require('./engine.js');
const { d7claim } = require('./claims_d7.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const SMAX = parseInt(process.env.SMAX || '18', 10);
const SMIN = parseInt(process.env.SMIN || '1', 10);
const KMAX = parseInt(process.env.KMAX || '30', 10);
const TAMPER = parseInt(process.env.TAMPER || '0', 10);
let bad = 0, tot = 0;
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of parts(s)) {
    const eng = [], cl = [];
    for (let k = 1; k <= KMAX; k++) {
      eng.push(H(s + k, X, s - 7));
      let v = d7claim(s, X, k);
      if (TAMPER === 1 && k === 1 && v !== s % 2) v = s % 2;      // drop all k=1 deviations
      if (TAMPER === 2 && v === 2) v = (s + 1) % 2;              // 2 -> flip
      cl.push(v);
      tot++;
    }
    if (eng.join('') !== cl.join('')) bad++;
  }
}
console.log(`# census SMIN=${SMIN} SMAX=${SMAX} KMAX=${KMAX} TAMPER=${TAMPER} tot=${tot} bad=${bad}`);
