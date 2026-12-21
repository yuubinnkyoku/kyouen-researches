// extend_any.js — complete k-point extension search for circle-4 witnesses.
//
// Given a catalog of box B and a base witness W ⊂ B (verified safe), enumerate
// ALL subsets S of the remaining points, |S| = k (k = kmin..kmax), such that
// W ∪ S is safe.  This is a complete search for fixed k (not a heuristic):
//   - step 1: a point x ∉ W is individually addable iff no forbidden quad
//     {x,a,b,c} has a,b,c ∈ W (conflict0[x] == 0);
//   - step 2: DFS over addable points in index order; adding x is allowed iff
//     no forbidden quad contains x with its other 3 points all in W ∪ chosen;
//   - every reported witness is additionally re-verified with a full-catalog
//     scan (safeFull) before being emitted.
//
// Negative results are complete for the given base: "no k-point extension of W
// exists" is proved by exhausting the DFS (and if step 1 finds zero addable
// points, ALL k >= 1 are trivially negative — this is exactly what happens for
// greedy witnesses, which are maximal by construction: see the maximality
// lemma in the round10 log).
//
// Usage: node extend_any.js <catalog.json> <base.json> <kmin> <kmax> [maxRecord]
// Env:   FLUSH_FILE=<path> (optional; each witness appended as one JSON line)
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const baseFile = process.argv[3];
const KMIN = parseInt(process.argv[4], 10);
const KMAX = parseInt(process.argv[5], 10);
const maxRecord = parseInt(process.argv[6] || '50', 10);
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const baseDoc = JSON.parse(fs.readFileSync(baseFile, 'utf8'));
const W = baseDoc.witness;
const [a, b, m] = cat.box;
const N = cat.n_points;
if (baseDoc.box && (baseDoc.box[0] !== a || baseDoc.box[2] !== m)) {
  throw new Error('base box mismatch: ' + JSON.stringify(baseDoc.box) + ' vs catalog ' + JSON.stringify(cat.box));
}

// point index: for each point p, list of [w,s1,s2] meaning quad {p,w,s1,s2}
const pointIdx = Array.from({ length: N }, () => []);
for (const q of cat.quads) {
  const [q0, q1, q2, q3] = q;
  const parts = [[[q0, q1], [q2, q3]], [[q0, q2], [q1, q3]], [[q0, q3], [q1, q2]]];
  for (const [[u, v], [s1, s2]] of parts) {
    pointIdx[u].push([v, s1, s2]);
    pointIdx[v].push([u, s1, s2]);
  }
}

function safeFull(set) {
  const inSet = new Uint8Array(N);
  for (const p of set) inSet[p] = 1;
  for (const q of cat.quads) {
    let c = 0;
    for (const p of q) c += inSet[p];
    if (c === 4) return false;
  }
  return true;
}

const inW = new Uint8Array(N);
for (const p of W) {
  if (p < 0 || p >= N) throw new Error('base point out of range: ' + p);
  inW[p] = 1;
}
if (!safeFull(W)) throw new Error('base witness is not safe in this catalog');

// step 1: individually addable points
const addable = [];
for (let x = 0; x < N; x++) {
  if (inW[x]) continue;
  let conflict0 = 0;
  for (const [w, s1, s2] of pointIdx[x]) if (inW[w] && inW[s1] && inW[s2]) conflict0++;
  if (conflict0 === 0) addable.push(x);
}

// step 2: DFS. chosen = array of ext points; inChosen marks W ∪ chosen.
const inChosen = new Uint8Array(N);
for (const p of W) inChosen[p] = 1;
const chosen = [];
let found = 0, nodes = 0;
const witnesses = [];
function tryAdd(x) {
  for (const [w, s1, s2] of pointIdx[x]) {
    if (inChosen[w] && inChosen[s1] && inChosen[s2]) return false;
  }
  return true;
}
function dfs(start, k) {
  if (chosen.length === k) {
    const cand = W.concat(chosen).sort((p, q) => p - q);
    if (!safeFull(cand)) throw new Error('INTERNAL ERROR: DFS candidate failed full check');
    found++;
    if (witnesses.length < maxRecord) witnesses.push(cand);
    if (process.env.FLUSH_FILE) {
      try { fs.appendFileSync(process.env.FLUSH_FILE, JSON.stringify({ box: cat.box, base_size: W.length, k, witness: cand }) + '\n'); } catch (e) {}
    }
    console.error('[' + new Date().toISOString() + '] k=' + k + ' witness #' + found + ' (size ' + cand.length + ')');
    return;
  }
  const need = k - chosen.length;
  for (let i = start; i <= addable.length - need; i++) {
    const x = addable[i];
    nodes++;
    if (!tryAdd(x)) continue;
    chosen.push(x); inChosen[x] = 1;
    dfs(i + 1, k);
    chosen.pop(); inChosen[x] = 0;
  }
}
const t0 = Date.now();
const results = [];
for (let k = KMIN; k <= KMAX; k++) {
  found = 0;
  const tk = Date.now();
  dfs(0, k);
  results.push({ k, witnesses_found: found, dfs_nodes: nodes, wall_ms: Date.now() - tk });
  nodes = 0;
  console.error('k=' + k + ' done: ' + found + ' witness(es), ' + results[results.length - 1].wall_ms + 'ms');
}
const report = {
  box: cat.box, base: { box: baseDoc.box || cat.box, size: W.length, points: W },
  base_verified_safe: true,
  addable_points: addable.length, addable_list: addable,
  search: 'complete DFS over all k-subsets of individually-addable points',
  results: results,
  witnesses: witnesses,
  catalog_quads: cat.quads.length,
  wall_ms: Date.now() - t0,
};
console.log(JSON.stringify(report, null, 1));
