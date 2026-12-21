'use strict';
// fam20_union.js — find the union of W/D-argmin classes over all 211 primes p<=3000
const fs = require('fs');
const rows = JSON.parse(fs.readFileSync('/home/user/work/fam20-pmax3000.json', 'utf8'));
const classList = JSON.parse(fs.readFileSync('/home/user/work/fam20-classes.json', 'utf8'));

function coordsOf(i, m, A, T, B, S) {
  const o = Math.floor(i / 4), k = i % 4;
  const bases = [[m, 0], [A, T], [T, A], [B, S], [S, B]];
  const [x, y] = bases[o];
  return [[x, -y, -x, y][k], [y, x, -y, -x][k]];
}
function measure(sub, m, A, T, B, S) {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
  for (const i of sub) {
    const [x, y] = coordsOf(i, m, A, T, B, S);
    if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
    const u = x - y, v = x + y;
    if (u < u0) u0 = u; if (u > u1) u1 = u; if (v < v0) v0 = v; if (v > v1) v1 = v;
  }
  return { W: Math.max(x1 - x0, y1 - y0), D: Math.max(u1 - u0, v1 - v0) };
}
// precompute per class per prime is heavy; instead: per prime, evaluate all 1956 classes
const wArg = new Map(), dArg = new Map(); // classKey -> count
let mismatch = 0;
const perPrime = [];
for (const r of rows) {
  if (r.W === undefined) continue;
  const p = r.p, u = r.u, v = r.v;
  const qq = Math.abs(u * u - v * v), rr = 2 * u * v;
  const a = Math.min(qq, rr), b = Math.max(qq, rr);
  const m = p * p;
  const A = p * a, T = p * b;
  const B = 2 * a * b, S = b * b - a * a;
  let W = Infinity, D = Infinity;
  const wcls = [], dcls = [];
  for (const [key, sub] of classList) {
    const { W: w, D: d } = measure(sub, m, A, T, B, S);
    if (w < W) { W = w; wcls.length = 0; wcls.push(key); } else if (w === W) wcls.push(key);
    if (d < D) { D = d; dcls.length = 0; dcls.push(key); } else if (d === D) dcls.push(key);
  }
  if (W !== r.W || D !== r.D) { mismatch++; console.log('MISMATCH p=' + p + ' computed W=' + W + ' D=' + D + ' published W=' + r.W + ' D=' + r.D); }
  for (const k of wcls) wArg.set(k, (wArg.get(k) || 0) + 1);
  for (const k of dcls) dArg.set(k, (dArg.get(k) || 0) + 1);
  perPrime.push({ p, a, b, W, D, fail: W === D, nw: wcls.length, nd: dcls.length });
}
console.log('mismatches vs published:', mismatch);
console.log('W-argmin classes ever:', wArg.size, 'D-argmin classes ever:', dArg.size);

for (const [k, c] of [...wArg.entries()].sort((x, y) => y[1] - x[1])) console.log('W ' + c + 'x  ' + k);
for (const [k, c] of [...dArg.entries()].sort((x, y) => y[1] - x[1])) console.log('D ' + c + 'x  ' + k);
fs.writeFileSync('/home/user/work/fam20-argmin-union.json', JSON.stringify({
  wClasses: [...wArg.keys()], dClasses: [...dArg.keys()], perPrime
}, null, 1));
