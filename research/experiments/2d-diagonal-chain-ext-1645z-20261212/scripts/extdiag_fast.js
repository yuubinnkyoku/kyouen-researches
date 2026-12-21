// extdiag_fast.js — fast re-implementation of the published extdiag.js search
// (kit 2d-strips-sumbound-a6-20261212/scripts/extdiag.js, sha256 bf13fc76…).
// Same base enumeration (dihedral 8 x translations) and the same iteration
// order (phase1: bases -> cells ascending; phase2: bases -> rem -> free pairs
// ascending), so the first-found witness is identical to what the published
// script would find. Speed: instead of generating all board quads
// (genQuads2d, O(C(ab,4)) with 4x4 determinants), a candidate cell c is
// addable to a valid set S iff c does not lie on any circle-or-line through
// any 3 points of S (every 4-subset of S∪{c} containing c is c plus a
// triple of S). We test that directly with the engine determinant
// det[[x^2+y^2, x, y, 1]] (same predicate family as twod_capacity3.js).
// Final witnesses are re-verified with BOTH ablib predicates, full C(n,4)
// scan — identical to the published script's valid().
// Usage: node extdiag_fast.js <a0> <A> <B> <idxs-comma-separated> [phase3]
'use strict';
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const a0 = +process.argv[2];
const A = +process.argv[3], B = +process.argv[4];
const baseIdxs = process.argv[5].split(',').map(Number);
const withPhase3 = process.argv[6] === 'phase3';

// engine determinant (identical formula to twod_capacity3.js concyclicDet)
function det4(p, q, r, s) {
  const rows = [p, q, r, s].map(([x, y]) => [x * x + y * y, x, y, 1]);
  const minor = (r_, c) => {
    const m = [];
    for (let i = 0; i < 4; i++) { if (i === r_) continue; const row = []; for (let j = 0; j < 4; j++) { if (j === c) continue; row.push(rows[i][j]); } m.push(row); }
    return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
  };
  return (minor(0, 3) - minor(1, 3) + minor(2, 3) - minor(3, 3)) === 0;
}

function valid(idxs) {
  const W = idxs.map(i => [Math.floor(i / B), i % B, 0]);
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

// cells (as indices) blocked for addition to valid set S (array of [x,y]):
// on a circle/line through some triple of S
function blockedOf(Spts) {
  const n = Spts.length;
  const blocked = new Uint8Array(A * B);
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    const p = Spts[i], q = Spts[j], r = Spts[k];
    for (let c = 0; c < A * B; c++) {
      if (det4(p, q, r, [Math.floor(c / B), c % B])) blocked[c] = 1;
    }
  }
  return blocked;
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
console.log(`extdiag_fast: base ${a0}x${a0} (${baseIdxs.length} pts) -> ${A}x${B}, bases: ${bases.length}`);

let found = null, phase = null, base_i = -1, rem_i = -1, addIdx = -1;
// Phase 1: +1 point
for (let bi = 0; bi < bases.length && !found; bi++) {
  const pts = bases[bi];
  const inS = new Uint8Array(A * B);
  for (const [x, y] of pts) inS[x * B + y] = 1;
  const blocked = blockedOf(pts);
  for (let c = 0; c < A * B && !found; c++) {
    if (inS[c] || blocked[c]) continue;
    const cand = pts.map(([x, y]) => x * B + y).concat([c]).sort((p, q) => p - q);
    if (valid(cand)) { found = cand; phase = `phase1 (+1, add ${c})`; base_i = bi; addIdx = c; }
  }
}
if (!found) {
  console.log(`Phase 1: no 1-point extension among ${bases.length} bases`);
  // Phase 2: -1 +2
  outer:
  for (let bi = 0; bi < bases.length; bi++) {
    const pts = bases[bi];
    for (let rem = 0; rem < pts.length; rem++) {
      const keep = pts.filter((_, i) => i !== rem);
      const inKeep = new Uint8Array(A * B);
      for (const [x, y] of keep) inKeep[x * B + y] = 1;
      const blocked0 = blockedOf(keep);
      const free = [];
      for (let c = 0; c < A * B; c++) if (!inKeep[c] && !blocked0[c]) free.push(c);
      for (let i = 0; i < free.length; i++) {
        // incremental blocked: circles/lines through free[i] + 2 points of keep
        const blocked1 = Uint8Array.from(blocked0);
        const p1 = [Math.floor(free[i] / B), free[i] % B];
        for (let a = 0; a < keep.length; a++) for (let b = a + 1; b < keep.length; b++) {
          for (let c = 0; c < A * B; c++) {
            if (det4(p1, keep[a], keep[b], [Math.floor(c / B), c % B])) blocked1[c] = 1;
          }
        }
        for (let j = i + 1; j < free.length; j++) {
          if (blocked1[free[j]] || free[j] === free[i]) continue;
          const cand = keep.map(([x, y]) => x * B + y).concat([free[i], free[j]]).sort((p, q) => p - q);
          if (valid(cand)) { found = cand; phase = `phase2 (-1+2), rem ${rem}`; base_i = bi; rem_i = rem; break outer; }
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
      const keep = pts.filter((_, i) => i !== rem);
      const inKeep = new Uint8Array(A * B);
      for (const [x, y] of keep) inKeep[x * B + y] = 1;
      const blocked0 = blockedOf(keep);
      const free = [];
      for (let c = 0; c < A * B; c++) if (!inKeep[c] && !blocked0[c]) free.push(c);
      for (let i = 0; i < free.length; i++) {
        const blocked1 = Uint8Array.from(blocked0);
        const p1 = [Math.floor(free[i] / B), free[i] % B];
        for (let a = 0; a < keep.length; a++) for (let b = a + 1; b < keep.length; b++) {
          for (let c = 0; c < A * B; c++) { if (det4(p1, keep[a], keep[b], [Math.floor(c / B), c % B])) blocked1[c] = 1; }
        }
        for (let j = i + 1; j < free.length; j++) {
          if (blocked1[free[j]] || free[j] === free[i]) continue;
          const blocked2 = Uint8Array.from(blocked1);
          const p2 = [Math.floor(free[j] / B), free[j] % B];
          const keepPlus = keep.concat([p1]);
          for (let a = 0; a < keepPlus.length; a++) for (let b = a + 1; b < keepPlus.length; b++) {
            for (let c = 0; c < A * B; c++) { if (det4(p2, keepPlus[a], keepPlus[b], [Math.floor(c / B), c % B])) blocked2[c] = 1; }
          }
          for (let k = j + 1; k < free.length; k++) {
            if (blocked2[free[k]] || free[k] === free[i] || free[k] === free[j]) continue;
            const cand = keep.map(([x, y]) => x * B + y).concat([free[i], free[j], free[k]]).sort((p, q) => p - q);
            if (valid(cand)) { found = cand; phase = `phase3 (-1+3), rem ${rem}`; base_i = bi; rem_i = rem; break outer3; }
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
  const n = found.length;
  let quadsScanned = 1; for (let i = 0; i < 4; i++) quadsScanned = quadsScanned * (n - i) / (i + 1);
  const colCount = {};
  for (const c of found) { const x = Math.floor(c / B); colCount[x] = (colCount[x] || 0) + 1; }
  const colProfile = Object.keys(colCount).sort((a, b) => a - b).map(x => `${x}:${colCount[x]}`).join(',');
  console.log('final witness valid (both predicates, full scan):', ok);
  const out = {
    a: A, b: B, T: n, status: 'SAT',
    method: `extdiag_fast ${phase} from ${a0}x${a0}@${baseIdxs.length} witness; base ${base_i}${rem_i >= 0 ? `, rem ${rem_i}` : ''} (dihedral 8 x translations, both predicates full scan)`,
    witness: found, witnessVerified: ok, quadsScanned, colProfile
  };
  console.log('JSON ' + JSON.stringify(out));
} else if (!withPhase3) {
  console.log('no witness found (phases 1-2)');
}
