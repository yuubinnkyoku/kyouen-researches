// chain26_step.js — chain a witness into B(2,6,m) via complete addable DFS.
// Usage: node chain26_step.js <m> <witness.json> [out.json]
'use strict';
const fs = require('fs');
const m = parseInt(process.argv[2], 10);
const inFile = process.argv[3];
const outFile = process.argv[4] || ('output/worklist/witness_2_6_' + m + '_chain.json');
const cat = JSON.parse(fs.readFileSync('cat_2_6_' + m + '.json', 'utf8'));
const N = cat.n_points;
const pointIdx = Array.from({ length: N }, () => []);
cat.quads.forEach(q => { for (const p of q) pointIdx[p].push(q); });
function addableAbove(w, minId) {
  const inW = new Uint8Array(N);
  for (const p of w) inW[p] = 1;
  const addable = [];
  for (let x = minId; x < N; x++) {
    if (inW[x]) continue;
    let conflict = false;
    for (const q of pointIdx[x]) { let c = 0; for (const p of q) { if (p !== x && inW[p]) c++; } if (c === 3) { conflict = true; break; } }
    if (!conflict) addable.push(x);
  }
  return addable;
}
const base = JSON.parse(fs.readFileSync(inFile, 'utf8')).witness;
let best = null; let visited = 0;
function dfs(w, added, lastId) {
  visited++;
  if (!best || w.length > best.w.length) best = { w: w.slice(), added: added.slice() };
  const a = addableAbove(w, lastId + 1);
  for (const p of a) dfs(w.concat([p]).sort((x, y) => x - y), added.concat([p]), p);
}
dfs(base.slice(), [], -1);
fs.writeFileSync(outFile, JSON.stringify({ box: [2, 6, m], witness: best.w, added: best.added }, null, 1) + '\n');
console.log('m=' + m + ' base=' + base.length + ' best=' + best.w.length + ' added=' + JSON.stringify(best.added) + ' visited=' + visited);
