// batch_extend.js — in-memory k-point extension DFS over a witness pool (one catalog load).
// Same logic as extend_any.js steps 1-2 (complete for fixed k per base).
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const poolFile = process.argv[3];
const K = parseInt(process.argv[4], 10);
const MINADD = parseInt(process.argv[5], 10); // only bases with >= MINADD addable points
const MAXWIT = parseInt(process.argv[6] || '10', 10);
const N = cat.n_points;
const pointIdx = Array.from({ length: N }, () => []);
for (const q of cat.quads) {
  const [q0, q1, q2, q3] = q;
  const parts = [[[q0, q1], [q2, q3]], [[q0, q2], [q1, q3]], [[q0, q3], [q1, q2]]];
  for (const [[u, v], [s1, s2]] of parts) { pointIdx[u].push([v, s1, s2]); pointIdx[v].push([u, s1, s2]); }
}
function safeFull(set) {
  const inSet = new Uint8Array(N);
  for (const p of set) inSet[p] = 1;
  for (const q of cat.quads) { let c = 0; for (const p of q) c += inSet[p]; if (c === 4) return false; }
  return true;
}
const lines = fs.readFileSync(poolFile, 'utf8').split('\n').filter(l => l.trim());
let tried = 0, found = 0;
const witnesses = [];
for (const line of lines) {
  const W = JSON.parse(line).witness;
  const inW = new Uint8Array(N);
  for (const p of W) inW[p] = 1;
  if (!safeFull(W)) { console.error('BASE UNSAFE (skipped)'); continue; }
  const addable = [];
  for (let x = 0; x < N; x++) {
    if (inW[x]) continue;
    let conflict = false;
    for (const [w, s1, s2] of pointIdx[x]) if (inW[w] && inW[s1] && inW[s2]) { conflict = true; break; }
    if (!conflict) addable.push(x);
  }
  if (addable.length < MINADD) continue;
  tried++;
  // DFS over addable points
  const inChosen = new Uint8Array(N);
  for (const p of W) inChosen[p] = 1;
  const chosen = [];
  let hit = false;
  function tryAdd(x) {
    for (const [w, s1, s2] of pointIdx[x]) if (inChosen[w] && inChosen[s1] && inChosen[s2]) return false;
    return true;
  }
  function dfs(start, k) {
    if (hit) return;
    if (chosen.length === k) {
      const cand = W.concat(chosen).sort((p, q) => p - q);
      if (!safeFull(cand)) { console.error('INTERNAL ERROR'); process.exit(1); }
      found++; hit = true;
      if (witnesses.length < MAXWIT) witnesses.push(cand);
      return;
    }
    const need = k - chosen.length;
    for (let i = start; i <= addable.length - need; i++) {
      const x = addable[i];
      if (!tryAdd(x)) continue;
      chosen.push(x); inChosen[x] = 1;
      dfs(i + 1, k);
      chosen.pop(); inChosen[x] = 0;
      if (hit) return;
    }
  }
  dfs(0, K);
  if (hit) console.error('witness size ' + (W.length + K) + ' found (base ' + W.length + 'pt, addable ' + addable.join(',') + ')');
  if (found >= MAXWIT) break;
}
console.error('bases_tried=' + tried + ' witnesses=' + found);
console.log(JSON.stringify(witnesses));
