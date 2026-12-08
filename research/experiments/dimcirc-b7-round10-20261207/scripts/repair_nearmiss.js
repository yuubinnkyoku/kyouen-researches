// repair_nearmiss.js — exhaustive local repair of SA near-miss states (r35).
//
// Input: a near-miss JSON {box:[2,b,m], witness:[ids], violated:k} (a T-point
// set with k > 0 fully-contained forbidden quads) plus the box catalog.
//
// Search (COMPLETE for its scope, not a heuristic):
//   Let V = points covered by the violated quads.
//   k1: remove one point p in V, add one point x anywhere in the box
//   k2: remove two points {p,q} in V (|V| choose 2), add any two points {x,y}
// Each candidate must satisfy: |S'| = T, row sizes <= 3, all within-row pair
// sums distinct across rows and <= U = 2m-3 (K1755 necessary conditions — a
// valid pruning superset), and zero catalog forbidden quads inside.
// A candidate passing all checks is a certified witness (re-verified offline
// by catalog-free witness_check.py before any publication).
//
// Usage: node repair_nearmiss.js <catalog.json> <nearmiss.json> [maxRemove=2]
'use strict';
const fs = require('fs');
const [catFile, nmFile, maxRemoveArg] = process.argv.slice(2);
const maxRemove = parseInt(maxRemoveArg || '2', 10);
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const nm = JSON.parse(fs.readFileSync(nmFile, 'utf8'));
const [a, b, m] = cat.box;
const N = cat.n_points;
const T = nm.witness.length;
const U = 2 * m - 3;
const pid = (x, y, z) => x + 2 * (y + b * z);
const rowOf = (p) => (p % 2) * b + ((p >> 1) % b);
const zOf = (p) => Math.floor(p / (2 * b));

// quad index by point
const quadIdx = Array.from({ length: N }, () => []);
cat.quads.forEach((q, qi) => q.forEach(p => quadIdx[p].push(qi)));

// violated quads inside the near-miss set
const inS0 = new Uint8Array(N);
for (const p of nm.witness) inS0[p] = 1;
const violatedQuads = [];
for (const q of cat.quads) { let c = 0; for (const p of q) c += inS0[p]; if (c === 4) violatedQuads.push(q); }
const V = [...new Set(violatedQuads.flat())];
console.error(JSON.stringify({ nearmiss: nmFile, T, violated_quads: violatedQuads.length, V: V.length }));

function sum2Ok(ids) {
  const rows = Array.from({ length: 2 * b }, () => []);
  for (const p of ids) rows[rowOf(p)].push(zOf(p));
  const seen = new Set();
  for (const zs of rows) {
    if (zs.length > 3) return false;
    for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) {
      const s = zs[i] + zs[j];
      if (s > U) return false;
      if (seen.has(s)) return false;
      seen.add(s);
    }
  }
  return true;
}
function safe(ids) {
  const s = new Uint8Array(N);
  for (const p of ids) s[p] = 1;
  for (const q of cat.quads) { let c = 0; for (const p of q) c += s[p]; if (c === 4) return false; }
  return true;
}
// fast safety: only quads involving the added points can newly complete
function safeFast(ids, added, removedSet) {
  const s = new Uint8Array(N);
  for (const p of ids) s[p] = 1;
  for (const x of added) {
    for (const qi of quadIdx[x]) {
      const q = cat.quads[qi];
      let c = 0;
      for (const p of q) c += s[p];
      if (c === 4) return false;
    }
  }
  return true;
}

let tried = 0, witness = null;
const base = nm.witness.slice();

// A removal set R is admissible only if it hits EVERY violated quad
// (otherwise the residual S1 = base - R still contains a complete quad and
// safeFast, which only scans quads through the added points, would miss it).
const coversAll = (R) => violatedQuads.every(q => R.some(r => q.includes(r)));

// k1: remove 1 from V, add 1 anywhere
outer1:
for (const p of V) {
  if (!coversAll([p])) continue;
  const S1 = base.filter(x => x !== p);
  for (let x = 0; x < N; x++) {
    if (inS0[x] || x === p) continue;
    tried++;
    const S2 = S1.concat([x]).sort((u, v) => u - v);
    if (!sum2Ok(S2)) continue;
    if (safeFast(S2, [x])) { witness = S2; break outer1; }
  }
}
// k2: remove 2 from V, add 2 anywhere
if (!witness && maxRemove >= 2 && V.length >= 2) {
  const others = [];
  for (let x = 0; x < N; x++) if (!inS0[x]) others.push(x);
  outer2:
  for (let i = 0; i < V.length; i++) for (let j = i + 1; j < V.length; j++) {
    if (!coversAll([V[i], V[j]])) continue;
    const S1 = base.filter(x => x !== V[i] && x !== V[j]);
    for (let xi = 0; xi < others.length; xi++) {
      for (let yi = xi + 1; yi < others.length; yi++) {
        const x = others[xi], y = others[yi];
        tried++;
        const S2 = S1.concat([x, y]).sort((u, v) => u - v);
        if (!sum2Ok(S2)) continue;
        if (safeFast(S2, [x, y])) { witness = S2; break outer2; }
      }
    }
  }
}
if (witness) {
  const out = nmFile.replace(/\.json$/, '') + '_repaired.json';
  fs.writeFileSync(out, JSON.stringify({ box: cat.box, target: T, witness, source: 'repair of ' + nmFile.split('/').pop(), tried }, null, 1));
  console.log(JSON.stringify({ found: true, tried, out }));
} else {
  console.log(JSON.stringify({ found: false, tried, scope: 'k<=2 removals from V, unrestricted adds' }));
}
