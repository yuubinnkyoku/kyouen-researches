'use strict';
// Drill mu2 r=0 (min(Y)=2, mixed with >=3, no ones) by (j, mn, sig, s%2).
const fs = require('fs');
const lines = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n');
const agg = new Map();
for (const line of lines) {
  const { s, X, v } = JSON.parse(line);
  const arr = X.split(',').map(Number);
  const r = arr.filter(x => x === 1).length;
  const Y = arr.filter(x => x !== 1);
  if (r !== 0 || Y.length === 0 || Y[Y.length - 1] !== 2 || Y.every(y => y === 2)) continue;
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const mn = Math.min(...R);
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const key = 'j=' + j + ' mn=' + mn + ' sig=' + sig + ' s%2=' + (s % 2);
  let e = agg.get(key); if (!e) { e = new Map(); agg.set(key, e); }
  e.set(v, (e.get(v) || 0) + 1);
}
const keys = [...agg.keys()].sort();
for (const k of keys) console.log(k.padEnd(22), [...agg.get(k).entries()].sort((a,b)=>a[0]-b[0]).map(([v,n])=>v+'x'+n).join(' '));
