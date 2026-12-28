'use strict';
// OOS degradation probe: D9 law (parametric + EXC) vs engine BEYOND the
// verified envelope (s=27,28, k=1..8). Failures are REPORTED AS RESULTS,
// not fatal. The EXC table has no rows at these s, so this measures how the
// published law generalizes outside its envelope.
const { H } = require('./engine.js');
const { d9claim } = require('./claims_d9slice.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
for (const s of [27, 28]) {
  let n = 0, bad = 0;
  const groups = {};
  for (const X of parts(s)) {
    for (let k = 1; k <= 8; k++) {
      n++;
      const eng = H(s + k, X, s - 9);
      const pred = d9claim(s, X, k);
      if (pred !== eng) {
        bad++;
        const key = '[' + X.join(',') + ']';
        (groups[key] = groups[key] || []).push(k + ':p' + pred + '!=e' + eng);
      }
    }
  }
  console.log('s=' + s + ': points=' + n + ' bad=' + bad + ' (' + (100 * bad / n).toFixed(3) + '%) mismatched-families=' + Object.keys(groups).length);
  const keys = Object.keys(groups).sort();
  for (const k of keys.slice(0, 40)) console.log('  ' + k + '  ' + groups[k].join(' '));
  if (keys.length > 40) console.log('  ... +' + (keys.length - 40) + ' more families');
}
