// ext88.js — constructive (8,8)@15 witness hunt: extend the published (7,7)@14
// witness (and its dihedral/translated variants) inside the 8x8 grid.
// Phase 1: base(14) + 1 free cell. Phase 2: base - 1 point + 2 free cells.
// Validity via BOTH ablib predicates (full C(n,4) scan on survivors, plus a
// fast pre-filter via the engine quad list).
'use strict';
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const A = 8, B = 8;
const { quads } = genQuads2d(A, B);
const quadSet = new Set(quads.map(q => q.join(',')));

function valid(idxs) {
  const W = idxs.map(i => [Math.floor(i / B), i % B, 0]);
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}
// fast incremental check: is point p addable to valid set S (as indices)?
function addable(S, p) {
  for (const q of quads) {
    if (!q.includes(p)) continue;
    let ok = true;
    for (const x of q) if (x !== p && !S.has(x)) { ok = false; break; }
    if (ok) return false;
  }
  return true;
}

// base witness in 7x7 coords
const base77 = [0,1,5,8,9,19,20,24,26,28,38,39,41,42].map(i => [Math.floor(i/7), i%7]);
// generate dihedral variants of the 7x7 point set
function dihedral(pts) {
  const out = [];
  for (let d = 0; d < 8; d++) {
    out.push(pts.map(([x, y]) => {
      let [u, v] = [x, y];
      if (d & 1) [u, v] = [v, u];
      if (d & 2) u = 6 - u;
      if (d & 4) v = 6 - v;
      return [u, v];
    }));
  }
  return out;
}
const bases = [];
for (const variant of dihedral(base77)) {
  for (let dx = 0; dx <= 1; dx++) for (let dy = 0; dy <= 1; dy++) {
    bases.push(variant.map(([x, y]) => [x + dx, y + dy]));
  }
}
console.log('bases:', bases.length);

// Phase 1: +1 point
let found = null;
for (let bi = 0; bi < bases.length && !found; bi++) {
  const pts = bases[bi];
  const S = new Set(pts.map(([x, y]) => x * B + y));
  for (let c = 0; c < A * B && !found; c++) {
    if (S.has(c)) continue;
    if (addable(S, c)) {
      const cand = [...S, c];
      if (valid(cand)) { found = cand.sort((p, q) => p - q); console.log('PHASE1 WITNESS base', bi, 'add', c, ':', JSON.stringify(found)); }
    }
  }
}
if (!found) {
  console.log('Phase 1: no 1-point extension among', bases.length, 'bases');
  // Phase 2: -1 +2
  outer:
  for (let bi = 0; bi < bases.length; bi++) {
    const pts = bases[bi];
    for (let rem = 0; rem < 14; rem++) {
      const keep = pts.filter((_, i) => i !== rem).map(([x, y]) => x * B + y);
      const S = new Set(keep);
      const free = [];
      for (let c = 0; c < A * B; c++) if (!S.has(c)) free.push(c);
      for (let i = 0; i < free.length; i++) {
        if (!addable(S, free[i])) continue;
        const S1 = new Set(keep); S1.add(free[i]);
        for (let j = i + 1; j < free.length; j++) {
          if (!addable(S1, free[j])) continue;
          const cand = [...S1, free[j]].sort((p, q) => p - q);
          if (valid(cand)) { found = cand; console.log('PHASE2 WITNESS base', bi, 'rem', rem, ':', JSON.stringify(found)); break outer; }
        }
      }
    }
    if ((bi & 7) === 0) console.log('phase2 base', bi, 'done');
  }
  if (!found) console.log('Phase 2: no (-1,+2) extension either');
}
if (found) {
  const ok = valid(found);
  console.log('final witness valid (both predicates, full scan):', ok, JSON.stringify(found));
}
