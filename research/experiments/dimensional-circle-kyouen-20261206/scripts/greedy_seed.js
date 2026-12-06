// greedy_seed.js — quick lower-bound witness for a box catalog (greedy + random restarts).
// Usage: R=<restarts> node greedy_seed.js <catalog.json>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const N = cat.n_points, quads = cat.quads;
const byPoint = Array.from({length: N}, () => []);
for (const q of quads) for (let i = 0; i < 4; i++) byPoint[q[i]].push(q);
function safeAdd(S, p) {
  for (const t of byPoint[p]) { let c = 0; for (const x of t) if (S.has(x)) c++; if (c >= 3) return false; }
  return true;
}
let best = null;
const R = parseInt(process.env.R || '2000', 10);
for (let trial = 0; trial < R; trial++) {
  const order = Array.from({length: N}, (_, i) => i);
  for (let i = order.length - 1; i > 0; i--) { const j = (trial * 2654435761 + i * 40503) % (i + 1); [order[i], order[j]] = [order[j], order[i]]; }
  const S = new Set();
  for (const p of order) if (safeAdd(S, p)) S.add(p);
  if (!best || S.size > best.size) best = new Set(S);
}
const arr = [...best].sort((a,b)=>a-b);
console.log(JSON.stringify({box: cat.box, greedy_size: arr.length, witness: arr}));
