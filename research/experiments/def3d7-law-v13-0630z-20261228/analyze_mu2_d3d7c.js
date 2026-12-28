'use strict';
const { H } = require('./engine.js');
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const rows = [];
for (let s = 10; s <= 24; s++) {
  for (const X of partitions(s)) {
    const r = X.filter(x => x === 1).length;
    const Y = X.filter(x => x !== 1);
    if (Y.length < 2 || r !== 0) continue;
    const mu = Y[Y.length - 1];
    if (mu !== 2 || Y.every(y => y === 2)) continue;
    const R = Y.filter(y => y !== 2);
    const j = Y.length - R.length;
    if (j < 2) continue;
    const mn = R[R.length - 1];
    if (mn > 4) continue;
    rows.push({ s, j, R: R.join(','), mn, v: H(s - 3, X, s - 10) });
  }
}
const g = {};
for (const w of rows) {
  const k = 'j=' + w.j + ',R=' + w.R;
  (g[k] = g[k] || new Set()).add(w.v + '(s' + w.s + ')');
}
const keys = Object.keys(g).sort((a,b)=>a.localeCompare(b, undefined, {numeric:true}));
for (const k of keys) console.log(k, '->', [...g[k]].join(' | '));
