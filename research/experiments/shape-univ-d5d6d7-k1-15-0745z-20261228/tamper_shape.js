'use strict';
// tamper_shape.js — mutation tests for the S5/S6 shape laws (V24/V25).
// Each mutation flips one branch of the shape; a correct, non-vacuous law
// must detect it (bad>0) on the census range for the kappa tested.
// Usage: node tamper_shape.js <5|6> <mutation#> <kappa>
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
const WHICH = process.argv[2];
const MUT = parseInt(process.argv[3], 10);
const KAP = parseInt(process.argv[4], 10);
const P = KAP % 2 === 1 ? par : parp;
const D = WHICH === '5' ? 5 : 6;
const SMIN = KAP + D;

function s5m(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return MUT === 3 ? 0 : 1;                    // ones (mut3: ->0)
  if (Y.length === 1) {
    if (r === 1) return 0;
    if (Y[0] === 3) return MUT === 2 ? 1 : P(s);                  // m1 (mut2: m=3 -> 1)
    return 1;
  }
  if (Y.every(y => y === 2)) {
    if (r === 0) return MUT === 1 ? P(s) : 0;                      // p2 r=0 (mut1: ->P(s))
    if (r === 1) return P(s);
    if (Y.length === 2) return MUT === 4 ? 1 : P(s);               // j=2 (mut4: ->1)
    return 1;
  }
  const mu = Y[Y.length - 1];
  if (mu >= 3) return r === 1 ? 0 : 1;
  if (r <= 1) return MUT === 5 ? 1 : P(s);                         // mu2 (mut5: ->1)
  return 1;
}
function s6m(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return MUT === 4 ? 1 : P(s);                 // ones (mut4: ->1)
  if (Y.length === 1) {
    const m = Y[0];
    if (m === 2) return MUT === 2 ? P(s) : 0;                      // m1 m=2 (mut2: ->P(s))
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  if (Y.every(y => y === 2)) {
    if (r === 2) return MUT === 1 ? P(s) : 0;                      // p2 r=2 (mut1: ->P(s))
    return P(s);
  }
  if (Y.every(y => y === 3)) {
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (mu >= 4) {
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  if (mu === 3) {
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  if (r === 1) return P(s);
  if (r === 2) return 0;
  if (r >= 3) return P(s);
  if (j === 1) return 1;
  if (R.length === 1 && R[0] === 3) return MUT === 3 ? P(s) : 1;    // R=[3] (mut3: ->P(s))
  return P(s);
}
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const shape = WHICH === '5' ? s5m : s6m;
let tot = 0, bad = 0, first = null;
for (let s = SMIN; s <= 24; s++) {
  for (const X of partitions(s)) {
    tot++;
    const v = H(s - KAP, X, s - KAP - D);
    const w = shape(s, X, P);
    if (v !== w) { bad++; if (!first) first = 's=' + s + ' X=' + X.join(',') + ' v=' + v + ' mut=' + w; }
  }
}
console.log('TAMPER S' + WHICH + ' mut' + MUT + ' kap=' + KAP + ': fams=' + tot + ' bad=' + bad + (first ? ' first: ' + first : ''));
process.exit(bad > 0 ? 0 : 1); // exit 0 = mutation DETECTED (good)
