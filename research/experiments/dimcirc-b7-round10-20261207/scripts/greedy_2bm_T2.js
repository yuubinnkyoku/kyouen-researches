// greedy_2bm_T2.js — iterated-greedy witness finder for B(2,b,m) circle-4 safe
// sets of target size T, with best-so-far flush (survives sandbox chunking).
//
// Extends the published greedy_2bm_T.js in two ways, neither of which weakens
// soundness (every flushed/reported witness is re-verified against the FULL
// catalog before being written, and the published catalog-free Fraction check
// witness_check.py is run offline on the final witnesses):
//   [iterated seed bias] every other restart starts from the current best set
//   (shuffled) followed by the remaining points (shuffled); the other half are
//   plain random-order restarts, so the search keeps global diversity.
//   [best-so-far flush] the best witness is re-verified (safeFull) and written
//   to FLUSH_FILE atomically whenever it improves, so a killed chunk still
//   yields its best witness.  WARM_FILE resumes a later chunk from a previous
//   chunk's flushed witness (rejected unless it passes the full catalog check).
//
// Conflict tracking is identical to greedy_2bm_T.js: conflict[x] counts
// triplets {a,b,c} of chosen points with {x,a,b,c} forbidden; adding x is safe
// iff conflict[x] == 0.
//
// Usage: node greedy_2bm_T2.js <catalog.json> <T> [restarts] [seed]
// Env:   FLUSH_FILE=<path> WARM_FILE=<path>
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const T = parseInt(process.argv[3], 10);
const restarts = parseInt(process.argv[4] || '200000', 10);
const SEED = parseInt(process.argv[5] || '12345', 10);
const FLUSH_FILE = process.env.FLUSH_FILE || null;
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('x must be 2-valued');
const N = cat.n_points;

// point index: for each point p, list of [w, s1, s2] meaning quad {p,w,s1,s2}
const pointIdx = Array.from({ length: N }, () => []);
for (const q of cat.quads) {
  const [q0, q1, q2, q3] = q;
  const parts = [[[q0, q1], [q2, q3]], [[q0, q2], [q1, q3]], [[q0, q3], [q1, q2]]];
  for (const [[u, v], [s1, s2]] of parts) {
    pointIdx[u].push([v, s1, s2]);
    pointIdx[v].push([u, s1, s2]);
  }
}

function mulberry32(s) {
  return function () {
    s |= 0; s = (s + 0x6D2B79F5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rnd = mulberry32(SEED);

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

function shuffled(arr) {
  const o = arr.slice();
  for (let i = o.length - 1; i > 0; i--) { const j = (rnd() * (i + 1)) | 0; const t = o[i]; o[i] = o[j]; o[j] = t; }
  return o;
}

const allPts = Array.from({ length: N }, (_, i) => i);
let best = 0, bestSet = null;
let bestVerified = null; // last size flushed at the current best
// warm start: resume from a previous chunk's flushed witness (if valid)
if (process.env.WARM_FILE) {
  try {
    const w = JSON.parse(fs.readFileSync(process.env.WARM_FILE, 'utf8')).witness;
    if (Array.isArray(w) && w.length > 0 && safeFull(w)) {
      bestSet = w.slice(); best = w.length;
      console.error('warm start from ' + process.env.WARM_FILE + ': best=' + best + ' (full-catalog verified)');
    } else if (Array.isArray(w)) {
      console.error('warm start REJECTED: witness failed full catalog check');
    }
  } catch (e) { /* no warm file: plain start */ }
}

function flushWitness(r) {
  if (!bestSet) return;
  if (bestVerified && bestVerified.size === best) return; // already flushed at this size
  if (!safeFull(bestSet)) throw new Error('INTERNAL ERROR: best set failed full catalog check');
  bestVerified = { size: best, set: bestSet.slice() };
  const rec = {
    box: cat.box, target: T, seed: SEED, restarts_done: r,
    best_size: best, witness: bestSet.slice(),
    witness_reverified_full_catalog: true, complete: false, wall_ms: Date.now() - t0,
  };
  if (FLUSH_FILE) {
    const tmp = FLUSH_FILE + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(rec, null, 1));
    fs.renameSync(tmp, FLUSH_FILE);
  }
  console.error('[' + new Date().toISOString() + '] restart=' + r + ' new best=' + best + ' (flushed, full-catalog verified)');
}

const t0 = Date.now();
let done = false;
for (let r = 0; r < restarts && !done; r++) {
  let order;
  if (bestSet && (r & 1) === 1) {
    // iterated seed bias: current best (shuffled) + remaining points (shuffled)
    const bs = new Set(bestSet);
    order = shuffled(bestSet).concat(shuffled(allPts.filter(p => !bs.has(p))));
  } else {
    order = shuffled(allPts);
  }
  const chosen = [];
  const inChosen = new Uint8Array(N);
  const conflict = new Uint32Array(N);
  for (const p of order) {
    if (conflict[p] !== 0) continue;
    let viol = false;
    const incs = [];
    for (const [w, s1, s2] of pointIdx[p]) {
      const cw = inChosen[w], c1 = inChosen[s1], c2 = inChosen[s2];
      const cnt = cw + c1 + c2;
      if (cnt === 3) { viol = true; break; }
      if (cnt === 2) {
        if (!cw) incs.push(w);
        else if (!c1) incs.push(s1);
        else incs.push(s2);
      }
    }
    if (viol) { conflict[p] = 1; continue; }
    chosen.push(p); inChosen[p] = 1;
    for (const x of incs) conflict[x]++;
    if (chosen.length > best) { best = chosen.length; bestSet = chosen.slice(); flushWitness(r); }
    if (best >= T) { done = true; break; }
  }
  if (r % 20000 === 0 && r > 0) console.error('r=' + r + ' best=' + best + ' t=' + ((Date.now() - t0) / 1000 | 0) + 's');
}
const report = {
  box: cat.box, target: T, restarts_run: restarts, seed: SEED,
  best_size: best,
  witness: bestSet,
  witness_reverified_full_catalog: bestSet ? safeFull(bestSet) : null,
  complete: true, reached_target: best >= T, wall_ms: Date.now() - t0,
};
if (FLUSH_FILE) {
  const tmp = FLUSH_FILE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(report, null, 1));
  fs.renameSync(tmp, FLUSH_FILE);
}
console.log(JSON.stringify(report, null, 1));
