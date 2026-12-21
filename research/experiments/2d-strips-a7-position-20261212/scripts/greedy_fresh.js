'use strict';
// greedy_fresh.js — from-scratch random greedy on a x b board (q=4).
// Usage: node greedy_fresh.js <a> <b> <orders>
const { forbidden4, forbidden4_rat } = require('./ablib.js');
const a = +process.argv[2], b = +process.argv[3], orders = +process.argv[4];
function addOK(W, e) {
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++)
    if (forbidden4(W[i], W[j], W[k], e) || forbidden4_rat(W[i], W[j], W[k], e)) return false;
  return true;
}
function fullVerify(W) {
  const N = W.length; let bad = 0, quads = 0;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++) {
    quads++;
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) bad++;
  }
  return { bad, quads };
}
let seed = 12345;
function rnd() { seed = (1103515245*seed + 12345) & 0x7fffffff; return seed / 0x80000000; }
const cells = [];
for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) cells.push([x, y, 0]);
let best = null;
for (let o = 0; o < orders; o++) {
  const cand = cells.slice();
  for (let i = cand.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i+1)); [cand[i], cand[j]] = [cand[j], cand[i]]; }
  const W = [];
  for (const e of cand) if (addOK(W, e)) W.push(e);
  if (!best || W.length > best.length) best = W.slice();
}
const fv = fullVerify(best);
console.log(`(${a},${b}) fresh greedy best T=${best.length} ablibBad=${fv.bad}/${fv.quads} -> ${fv.bad === 0 ? 'VALID' : 'INVALID'}`);
console.log('witnessXY: ' + JSON.stringify(best.map(p => [p[0], p[1]])));
