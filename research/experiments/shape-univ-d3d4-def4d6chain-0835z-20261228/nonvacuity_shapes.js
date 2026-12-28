'use strict';
// Non-vacuity: the shape laws re-derive the published per-kappa laws exactly.
//   S4(kappa=2) vs def2d4claim  (K3622 canon, kit def2d4-law-v10cc-0735z-20261228,
//                               git-blob 8f7a5c53711e)   s=6..30
//   S4(kappa=4) vs def4d4claim  (this kit, NEW law)      s=8..30
//   S3(kappa=5) vs def5d3claim  (this kit, NEW law)      s=8..30
const { def2d4claim } = require('./claims_def2d4.js');
const { def4d4claim } = require('./claims_def4d4.js');
const { def5d3claim } = require('./claims_def5d3.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
function s4(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return P(s);
  if (Y.length === 1) {
    const m = Y[0];
    if (m === 2) return 1;
    if (r === 0) return 0;
    if (r === 1) return 1;
    return P(s);
  }
  if (Y.every(y => y === 2)) return r === 1 ? 1 : P(s);
  const mu = Y[Y.length - 1];
  if (mu >= 3) return r === 0 ? 0 : (r === 1 ? 1 : P(s));
  return r === 1 ? 1 : P(s);
}
function s3(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return 0;
  if (r === 0) return 1;
  return P(s);
}
let a = 0, aBad = 0, b = 0, bBad = 0, c = 0, cBad = 0;
for (let s = 6; s <= 30; s++) for (const X of partitions(s)) { a++; if (s4(s, X, parp) !== def2d4claim(s, X)) aBad++; }
for (let s = 8; s <= 30; s++) for (const X of partitions(s)) { b++; if (s4(s, X, parp) !== def4d4claim(s, X)) bBad++; }
for (let s = 8; s <= 30; s++) for (const X of partitions(s)) { c++; if (s3(s, X, par) !== def5d3claim(s, X)) cBad++; }
console.log('NONVACUITY S4(kap=2) vs def2d4claim: n=' + a + ' bad=' + aBad);
console.log('NONVACUITY S4(kap=4) vs def4d4claim: n=' + b + ' bad=' + bBad);
console.log('NONVACUITY S3(kap=5) vs def5d3claim: n=' + c + ' bad=' + cBad);
process.exit((aBad + bBad + cBad) === 0 ? 0 : 1);
