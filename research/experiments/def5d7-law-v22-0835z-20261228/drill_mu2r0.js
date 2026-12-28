'use strict';
// Drill: mu2 r=0 rows of DEF5-D7 census, grouped by (j, R-shape).
const fs = require('fs');
const file = process.argv[2];
const par = (s) => 2 * (1 - (s % 2));
const groups = new Map();
for (const line of fs.readFileSync(file, 'utf8').trim().split('\n')) {
  const { s, X, v } = JSON.parse(line);
  const A = X.split(',').map(Number);
  const r = A.filter(x => x === 1).length;
  if (r !== 0) continue;
  const Y = A.filter(x => x !== 1);
  if (Y.length === 0 || Y.length === 1) continue;
  if (Y.every(y => y === 2) || Y.every(y => y === 3)) continue;
  const mu = Y[Y.length - 1];
  if (mu >= 3) continue;
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const key = 'j=' + j + '|R=[' + R.join(',') + ']';
  let e = groups.get(key);
  if (!e) { e = { n: 0, vals: new Map(), sPar: 0, sNot: 0 }; groups.set(key, e); }
  e.n++;
  e.vals.set(v, (e.vals.get(v) || 0) + 1);
  if (v === par(s)) e.sPar++; else e.sNot++;
}
const keys = [...groups.keys()].sort();
for (const k of keys) {
  const e = groups.get(k);
  const vals = [...e.vals.entries()].sort((a,b)=>a[0]-b[0]).map(([v,n])=>v+'x'+n).join(' ');
  console.log(k.padEnd(24), 'n=' + String(e.n).padEnd(5), 'vals=[' + vals + ']', 'par=' + e.sPar, 'not=' + e.sNot);
}
