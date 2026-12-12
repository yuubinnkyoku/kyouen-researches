'use strict';
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');
const [a, b, idxs] = [7, 7, [0,1,5,8,9,19,20,24,26,28,38,39,41,42]];
const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
let bad = 0;
for (let i = 0; i < W.length; i++) for (let j = i+1; j < W.length; j++) for (let k = j+1; k < W.length; k++) for (let l = k+1; l < W.length; l++) {
  const f1 = forbidden4(W[i], W[j], W[k], W[l]), f2 = forbidden4_rat(W[i], W[j], W[k], W[l]);
  if (f1 || f2) { bad++; console.log('BAD quad', [i,j,k,l], 'ptolemy=', f1, 'rat=', f2); }
}
console.log('witness quads bad =', bad);
const { quads } = genQuads2d(a, b);
const ws = new Set(idxs);
let inEngine = 0;
for (const q of quads) if (q.every(p => ws.has(p))) inEngine++;
console.log('engine-quads fully inside witness =', inEngine);
const cols = new Map();
for (const i of idxs) { const c = Math.floor(i/b); if (!cols.has(c)) cols.set(c, []); cols.get(c).push(i%b); }
console.log('cols:', [...cols.entries()].map(([c,z])=>c+':'+z.sort((x,y)=>x-y).join(',')).join(' | '));
