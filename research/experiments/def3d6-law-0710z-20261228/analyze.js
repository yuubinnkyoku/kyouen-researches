'use strict';
// Aggregate census by class x r: value distribution vs par/parp/const.
const fs = require('fs');
const file = process.argv[2];
const par = (s) => 2 * (1 - (s % 2));   // 2 if s even
const parp = (s) => 2 * (s % 2);        // 2 if s odd
function classify(X) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return { cls: 'ones', r };
  if (Y.length === 1) return { cls: 'm1', r, m: Y[0] };
  if (Y.every(y => y === 2)) return { cls: 'p2', r, j: Y.length };
  if (Y.every(y => y === 3)) return { cls: 'p3', r };
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  const sig = R.reduce((a, b) => a + b, 0) % 2;
  const mn = Math.min(...R);
  if (mu >= 5) return { cls: 'mu5', r, R, j, mn, sig };
  if (mu === 4) return { cls: 'mu4', r, R, j, mn, sig };
  if (mu === 3) {
    const n3 = Y.filter(y => y === 3).length;
    const R3 = Y.filter(y => y !== 3);
    const sub = (n3 === 1) ? 'n1' : 'R';
    return { cls: 'mu3' + sub, r, R: R3, j, mn, sig, n3 };
  }
  return { cls: 'mu2', r, R, j, mn, sig };
}
const agg = new Map(); // key -> {counts: Map(val->n), exC: Map(val->n) (exceptions vs parp), exP: ...}
const lines = fs.readFileSync(file, 'utf8').trim().split('\n');
for (const line of lines) {
  const { s, X, v } = JSON.parse(line);
  const c = classify(X.split(',').map(Number));
  const key = c.cls + '|r=' + c.r;
  let e = agg.get(key); if (!e) { e = { n: 0, vals: new Map(), notPar: new Map(), notParp: new Map(), sMin: 1e9, sMax: 0, extra: new Map() }; agg.set(key, e); }
  e.n++; e.sMin = Math.min(e.sMin, s); e.sMax = Math.max(e.sMax, s);
  e.vals.set(v, (e.vals.get(v) || 0) + 1);
  if (v !== par(s)) e.notPar.set(v, (e.notPar.get(v) || 0) + 1);
  if (v !== parp(s)) e.notParp.set(v, (e.notParp.get(v) || 0) + 1);
}
const keys = [...agg.keys()].sort((a, b) => {
  const [ca, ra] = a.split('|'); const [cb, rb] = b.split('|');
  const order = ['ones','m1','p2','p3','mu5','mu4','mu3n1','mu3R','mu2'];
  const oa = order.indexOf(ca), ob = order.indexOf(cb);
  if (oa !== ob) return oa - ob; return parseInt(ra.slice(2)) - parseInt(rb.slice(2));
});
for (const k of keys) {
  const e = agg.get(k);
  const vals = [...e.vals.entries()].sort((a,b)=>a[0]-b[0]).map(([v,n])=>v+'x'+n).join(' ');
  const npar = [...e.notPar.entries()].map(([v,n])=>v+'x'+n).join(' ') || '-';
  const nparp = [...e.notParp.entries()].map(([v,n])=>v+'x'+n).join(' ') || '-';
  console.log(k.padEnd(12), 'n=' + String(e.n).padEnd(6), 's=' + e.sMin + '..' + e.sMax, 'vals=[' + vals + ']', 'vsPar{' + npar + '}', 'vsParp{' + nparp + '}');
}
