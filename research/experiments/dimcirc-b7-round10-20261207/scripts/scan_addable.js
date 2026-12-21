// scan_addable.js — for each witness in a JSONL pool, count individually-addable
// points in the given catalog (step-1 of extend_any, complete for k=1).
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const N = cat.n_points;
const quads = cat.quads;
// pointIdx: for each point, list of quads containing it (as quad arrays)
const pointIdx = Array.from({ length: N }, () => []);
quads.forEach((q, i) => { for (const p of q) pointIdx[p].push(q); });
const lines = fs.readFileSync(process.argv[3], 'utf8').split('\n').filter(l => l.trim());
let maximal = 0, extensible = 0;
const results = [];
for (const line of lines) {
  const w = JSON.parse(line).witness;
  const inW = new Uint8Array(N);
  for (const p of w) inW[p] = 1;
  const addable = [];
  for (let x = 0; x < N; x++) {
    if (inW[x]) continue;
    let conflict = false;
    for (const q of pointIdx[x]) {
      let c = 0;
      for (const p of q) { if (p !== x && inW[p]) c++; }
      if (c === 3) { conflict = true; break; }
    }
    if (!conflict) addable.push(x);
  }
  if (addable.length === 0) maximal++;
  else { extensible++; results.push({ witness: w, addable }); }
}
console.error('pool=' + lines.length + ' maximal=' + maximal + ' extensible=' + extensible);
console.log(JSON.stringify(results));
