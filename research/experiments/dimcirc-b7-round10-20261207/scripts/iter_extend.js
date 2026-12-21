// iter_extend.js — greedy k=1 extension loop: repeatedly add any individually-addable
// point (chosen in ascending id order for determinism) until maximal.
// Complete for the sequence of k=1 steps it takes; NOT a search over all extensions.
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const N = cat.n_points;
const pointIdx = Array.from({ length: N }, () => []);
cat.quads.forEach((q) => { for (const p of q) pointIdx[p].push(q); });
let w = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')).witness;
const inW = new Uint8Array(N);
for (const p of w) inW[p] = 1;
function addablePoints() {
  const out = [];
  for (let x = 0; x < N; x++) {
    if (inW[x]) continue;
    let conflict = false;
    for (const q of pointIdx[x]) {
      let c = 0;
      for (const p of q) { if (p !== x && inW[p]) c++; }
      if (c === 3) { conflict = true; break; }
    }
    if (!conflict) out.push(x);
  }
  return out;
}
let step = 0;
while (true) {
  const add = addablePoints();
  if (add.length === 0) break;
  const x = add[0]; // deterministic: smallest id
  inW[x] = 1; w.push(x); w.sort((a, b) => a - b);
  step++;
  console.error('step ' + step + ': added ' + x + ' -> size ' + w.length + ' (candidates were [' + add.join(',') + '])');
}
// final full-catalog safety check
const s = new Uint8Array(N);
for (const p of w) s[p] = 1;
let contained = 0;
for (const q of cat.quads) { let c = 0; for (const p of q) c += s[p]; if (c === 4) contained++; }
console.log(JSON.stringify({ box: cat.box, size: w.length, witness: w, steps: step, contained_quads: contained, safe: contained === 0 }));
