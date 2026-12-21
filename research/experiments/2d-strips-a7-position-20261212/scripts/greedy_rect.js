'use strict';
// greedy_rect.js — greedy extras over a published base witness on an a(cols) x b(rows) board.
// Usage: node greedy_rect.js <a> <b> <orders> <base-idxs-comma-separated> <base-b>
// base idxs are cell indices of the base witness on its original a x base-b board.
const { forbidden4, forbidden4_rat } = require('./ablib.js');
const a = +process.argv[2], b = +process.argv[3], orders = +process.argv[4];
const baseIdxs = process.argv[5].split(',').map(Number);
const baseB = +process.argv[6] || b;
const base = baseIdxs.map(i => [Math.floor(i/baseB), i%baseB, 0]);
for (const [x, y] of base) if (x >= a || y >= b) { console.log('BASE OFFBOARD', x, y); process.exit(1); }
const baseSet = new Set(base.map(p => p[0]*1000 + p[1]));
const compat = [];
for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) {
  if (baseSet.has(x*1000 + y)) continue;
  const e = [x, y, 0];
  let ok = true;
  for (let i = 0; i < base.length && ok; i++) for (let j = i+1; j < base.length && ok; j++) for (let k = j+1; k < base.length && ok; k++)
    if (forbidden4(base[i], base[j], base[k], e) || forbidden4_rat(base[i], base[j], base[k], e)) ok = false;
  if (ok) compat.push(e);
}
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
let best = null;
for (let o = 0; o < orders; o++) {
  const cand = compat.slice();
  for (let i = cand.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i+1)); [cand[i], cand[j]] = [cand[j], cand[i]]; }
  const W = base.slice();
  let added = true;
  while (added) {
    added = false;
    for (const e of cand) if (addOK(W, e)) { W.push(e); added = true; }
  }
  if (!best || W.length > best.length) best = W.slice();
}
const fv = fullVerify(best);
console.log(`(${a},${b}) base=${base.length} compat=${compat.length} best T=${best.length} ablibBad=${fv.bad}/${fv.quads} -> ${fv.bad === 0 ? 'VALID' : 'INVALID'}`);
console.log('witnessXY: ' + JSON.stringify(best.map(p => [p[0], p[1]])));
