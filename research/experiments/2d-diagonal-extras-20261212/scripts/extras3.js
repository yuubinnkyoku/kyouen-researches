'use strict';
// extras3.js — greedy extras over an ARBITRARY base witness on a x a.
// Usage: node extras3.js <a> <orders> <base-idxs-comma-separated>
const { forbidden4, forbidden4_rat } = require('./ablib.js');
const a = +process.argv[2], orders = +process.argv[3];
const baseIdxs = process.argv[4].split(',').map(Number);
const base = baseIdxs.map(i => [Math.floor(i/a), i%a, 0]);
const baseSet = new Set(baseIdxs.map(i => Math.floor(i/a)*1000 + i%a));
const compat = [];
for (let x = 0; x < a; x++) for (let z = 0; z < a; z++) {
  if (baseSet.has(x*1000 + z)) continue;
  const e = [x, z, 0];
  let ok = true;
  for (let i = 0; i < base.length && ok; i++) for (let j = i+1; j < base.length && ok; j++) for (let k = j+1; k < base.length && ok; k++)
    if (forbidden4(base[i], base[j], base[k], e) || forbidden4_rat(base[i], base[j], base[k], e)) ok = false;
  if (ok) compat.push([x, z, 0]);
}
function addOK(W, e) {
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++)
    if (forbidden4(W[i], W[j], W[k], e) || forbidden4_rat(W[i], W[j], W[k], e)) return false;
  return true;
}
function fullVerify(W) {
  const N = W.length; let bad = 0;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) bad++;
  return bad;
}
let seed = 98765;
function rnd() { seed = (1103515245*seed + 12345) & 0x7fffffff; return seed / 0x80000000; }
let best = null;
for (let t = 0; t < orders; t++) {
  const order = compat.slice();
  for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(rnd()*(i+1)); const tmp = order[i]; order[i] = order[j]; order[j] = tmp; }
  const W = base.slice();
  for (const e of order) if (addOK(W, e)) W.push(e);
  if (!best || W.length > best.length) best = W;
}
const bad = fullVerify(best);
console.log(`a=${a}: base=${base.length} compat=${compat.length} best=${best.length} fullVerifyBad=${bad}`);
if (bad === 0) console.log(`witness (${best.length}):`, JSON.stringify(best.map(p => p[0]*a + p[1])));
