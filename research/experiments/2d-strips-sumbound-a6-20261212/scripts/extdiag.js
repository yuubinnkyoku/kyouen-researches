// extdiag.js — constructive diagonal witness hunt: extend a known a0×a0 witness
// (and its dihedral/translated variants) inside a larger A×B grid.
// Phase 1: base + 1 free cell. Phase 2: base - 1 point + 2 free cells.
// Phase 3 (optional, slow): base - 1 point + 3 free cells.
// Validity via BOTH ablib predicates (full C(n,4) scan on survivors, plus a
// fast pre-filter via the engine quad list).
// Usage: node extdiag.js <a0> <A> <B> <idxs-comma-separated> [phase3]
'use strict';
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const a0 = +process.argv[2];
const A = +process.argv[3], B = +process.argv[4];
const baseIdxs = process.argv[5].split(',').map(Number);
const withPhase3 = process.argv[6] === 'phase3';
const { quads } = genQuads2d(A, B);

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

const base = baseIdxs.map(i => [Math.floor(i / a0), i % a0]);
function dihedral(pts) {
  const out = [];
  for (let d = 0; d < 8; d++) {
    out.push(pts.map(([x, y]) => {
      let [u, v] = [x, y];
      if (d & 1) [u, v] = [v, u];
      if (d & 2) u = (a0 - 1) - u;
      if (d & 4) v = (a0 - 1) - v;
      return [u, v];
    }));
  }
  return out;
}
const bases = [];
for (const variant of dihedral(base)) {
  for (let dx = 0; dx <= A - a0; dx++) for (let dy = 0; dy <= B - a0; dy++) {
    bases.push(variant.map(([x, y]) => [x + dx, y + dy]));
  }
}
console.log(`extdiag: base ${a0}x${a0} (${baseIdxs.length} pts) -> ${A}x${B}, bases: ${bases.length}`);

let found = null;
// Phase 1: +1 point
for (let bi = 0; bi < bases.length && !found; bi++) {
  const S = new Set(bases[bi].map(([x, y]) => x * B + y));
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
    for (let rem = 0; rem < pts.length; rem++) {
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
}
if (!found && withPhase3) {
  console.log('Phase 2: no (-1,+2) extension either; trying (-1,+3)');
  outer3:
  for (let bi = 0; bi < bases.length; bi++) {
    const pts = bases[bi];
    for (let rem = 0; rem < pts.length; rem++) {
      const keep = pts.filter((_, i) => i !== rem).map(([x, y]) => x * B + y);
      const S = new Set(keep);
      const free = [];
      for (let c = 0; c < A * B; c++) if (!S.has(c)) free.push(c);
      const addables = free.filter(c => addable(S, c));
      for (let i = 0; i < addables.length; i++) {
        const S1 = new Set(keep); S1.add(addables[i]);
        for (let j = i + 1; j < addables.length; j++) {
          if (!addable(S1, addables[j])) continue;
          const S2 = new Set(S1); S2.add(addables[j]);
          for (let k = j + 1; k < addables.length; k++) {
            if (!addable(S2, addables[k])) continue;
            const cand = [...S2, addables[k]].sort((p, q) => p - q);
            if (valid(cand)) { found = cand; console.log('PHASE3 WITNESS base', bi, 'rem', rem, ':', JSON.stringify(found)); break outer3; }
          }
        }
      }
    }
    if ((bi & 7) === 0) console.log('phase3 base', bi, 'done');
  }
  if (!found) console.log('Phase 3: no (-1,+3) extension either');
}
if (found) {
  const ok = valid(found);
  console.log('final witness valid (both predicates, full scan):', ok, JSON.stringify(found));
} else if (!withPhase3) {
  console.log('no witness found (phases 1-2)');
}
