// bb_points.js — point-wise branch & bound max safe set (independent of capsearch column logic).
// Uses only the quad list. Usage: node bb_points.js <m>
'use strict';
const fs = require('fs');
const m = parseInt(process.argv[2], 10);
const { quads } = JSON.parse(fs.readFileSync(`${__dirname}/quads_${m}.json`, 'utf8'));
const n = 9 * m;
const pid = (c, h) => c * m + h;
// quads sorted by max point id
const byMaxPt = Array.from({ length: n }, () => []);
for (const q of quads) {
  const ids = q.map(([c, h]) => pid(c, h)).sort((a, b) => a - b);
  byMaxPt[ids[3]].push(ids[0] * 1e6 + ids[1] * 1e3 + ids[2]); // other 3 packed (ids < 1000)
}
let best = 0, bestSet = null, nodes = 0;
const t0 = Date.now();
function dfs(idx, set, size) {
  nodes++;
  if (size + (n - idx) <= best) return;
  if (idx === n) { best = size; bestSet = set.slice(); return; }
  // try include idx
  let ok = true;
  for (const packed of byMaxPt[idx]) {
    const a = Math.floor(packed / 1e6), b = Math.floor(packed / 1e3) % 1e3, c = packed % 1e3;
    if (set[a] && set[b] && set[c]) { ok = false; break; }
  }
  if (ok) { set[idx] = 1; dfs(idx + 1, set, size + 1); set[idx] = 0; }
  dfs(idx + 1, set, size);
}
dfs(0, new Array(n).fill(0), 0);
const w = [];
for (let i = 0; i < n; i++) if (bestSet[i]) w.push([Math.floor(i / m), i % m]);
console.log(JSON.stringify({ m, capacity: best, nodes, ms: Date.now() - t0 }));
console.log(JSON.stringify(w));
