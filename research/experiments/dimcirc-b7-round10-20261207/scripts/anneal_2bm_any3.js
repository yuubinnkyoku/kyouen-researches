// anneal_2bm_any2.js — any.js with necessary-condition-feasible pattern generation (round26).
// Identical moves/scoring/flush verification; only randomPattern is replaced (see below).
//
// Generalization of anneal_2bm_cap3.js (published r22) from T=6b (all rows 3,
// forced by pigeonhole) to arbitrary T < 6b, where row sizes are NOT forced.
// Search space = the published necessary conditions of K1755/K1848 for safe
// sets (a SUPERSET of all safe T-sets):
//   - R = 2b rows (fixed (x,y), varying z), each row size in {0,1,2,3}
//   - total points = T
//   - ALL within-row pair sums (Sum2) are pairwise disjoint across all rows
//     and contained in [1, 2m-3]
//   score = number of catalog forbidden quads fully inside the point set
//   A state with score 0 is re-verified against the FULL catalog before
//   flushing, and offline by catalog-free witness_check.py.
// Hard-constraint pruning can only MISS witnesses, never fabricate them:
// every flush is independently re-verified.
//
// Moves:
//   A: replace one z in one row (size unchanged)
//   B: swap the z-sets of two rows of EQUAL size (Sum2 mask unchanged)
//   C: swap one z between two rows (both sizes >= 1, sizes unchanged)
//   D: re-roll one row (same size, respecting freed Sum2)
//   E: transfer one z from row r1 to row r2 (sizes s1-1 / s2+1, pattern changes)
//   F: pattern shuffle on two rows: new sizes (s1',s2') with s1'+s2' = s1+s2,
//      each in 0..3, s1' != s1 (re-draw both rows' contents)
//
// Usage: node anneal_2bm_any.js <catalog.json> <T> [iters] [seed]
// Env:   FLUSH_FILE=<path>  (best-so-far witness, atomically written)
//        WARM_FILE=<path>   (JSON {witness:[ids]} of size T, optional)
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const T = parseInt(process.argv[3], 10);
const ITERS = parseInt(process.argv[4] || '2000000', 10);
const SEED = parseInt(process.argv[5] || '12345', 10);
const FLUSH_FILE = process.env.FLUSH_FILE || null;
const NEARMISS_FILE = process.env.NEARMISS_FILE || null;
const WARM_FILE = process.env.WARM_FILE || null;
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('x must be 2-valued');
const N = cat.n_points;
const R = 2 * b;
if (T > 6 * b || T < 0) throw new Error('T out of range');
const U = 2 * m - 3;               // Sum2 universe [1, U]
// point id: p = x + 2*(y + b*z)
const pid = (x, y, z) => x + 2 * (y + b * z);
const rowOf = (p) => (p % 2) * b + ((p >> 1) % b);
const zOf = (p) => Math.floor(p / (2 * b));

// point index: quads containing each point
const quadIdx = Array.from({ length: N }, () => []);
cat.quads.forEach((q, qi) => q.forEach(p => quadIdx[p].push(qi)));

function mulberry32(s) {
  return function () {
    s |= 0; s = (s + 0x6D2B79F5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rnd = mulberry32(SEED);

// ---- state -----------------------------------------------------------------
let rows = Array.from({ length: R }, () => []);   // sorted z-sets
let sumMask = [0, 0];
const rowMask = new Array(R).fill(null);
const quadCount = new Int32Array(cat.quads.length);
let violated = 0;

function pairSums(zs) {
  const o = [];
  for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) o.push(zs[i] + zs[j]);
  return o;
}
// two-word Sum2 mask: sums 1..30 -> lo bits 1..30, sums 31..62 -> hi bits 0..31.
function maskOf(zs) {
  let lo = 0, hi = 0;
  for (const s of pairSums(zs)) {
    if (s > U) return null;
    if (s <= 30) { const bit = 1 << s; if (lo & bit) return null; lo |= bit; }
    else { const hb = 1 << (s - 31); if (hi & hb) return null; hi |= hb; }
  }
  return [lo, hi];
}
const maskEmpty = [0, 0];
const maskCollide = (A, B) => ((A[0] & B[0]) | (A[1] & B[1])) !== 0;

function addRow(r, zs) {
  const mk = zs.length ? maskOf(zs) : maskEmpty;
  if (!mk) throw new Error('addRow: invalid sums');
  rowMask[r] = mk;
  sumMask[0] |= mk[0]; sumMask[1] |= mk[1];
  rows[r] = zs;
  for (const z of zs) {
    const p = pid(Math.floor(r / b), r % b, z);
    for (const qi of quadIdx[p]) { quadCount[qi]++; if (quadCount[qi] === 4) violated++; }
  }
}
function removeRow(r) {
  // any2 fix (disclosed): rows that were never added (size-0 at init) have
  // rowMask[r] === null; the original any.js crashed in move F when such a
  // row was picked (TypeError: Cannot read properties of null). Guard added;
  // behavior for added rows is identical.
  if (rowMask[r] === null) { rows[r] = []; return; }
  for (const z of rows[r]) {
    const p = pid(Math.floor(r / b), r % b, z);
    for (const qi of quadIdx[p]) { if (quadCount[qi] === 4) violated--; quadCount[qi]--; }
  }
  sumMask[0] &= ~rowMask[r][0]; sumMask[1] &= ~rowMask[r][1];
  rowMask[r] = null;
  rows[r] = [];
}

// candidate z-sets per size, precomputed
const subsBySize = [[], [], [], []];
{
  const rec = (start, cur) => {
    if (cur.length >= 1 && cur.length <= 3) subsBySize[cur.length].push(cur.slice());
    if (cur.length === 3) return;
    for (let z = start; z < m; z++) { cur.push(z); rec(z + 1, cur); cur.pop(); }
  };
  rec(0, []);
}

// random size pattern summing to T with parts in 0..3.
// any2 modification (round26, disclosed): the original randomPattern seeded from
// a near-all-3s pool and split 3s with p=0.25 per step, which for T < 4b cells
// (e.g. b=9, T=35: feasible patterns are 17x2+1x1 or 1x3+16x2+1x1, pair budget
// 2m-3) almost never reaches a pattern with <= U pair sums, so initRandom
// failed structurally ("initRandom failed after 400 attempts").
// any2 enumerates patterns that satisfy the K1755 necessary conditions exactly:
//   3*k3 + 2*k2 + k1 = T, k3+k2+k1 <= R, k2+3*k3 <= U  (U = 2m-3)
// and draws one uniformly at random (weighted by a few repeats). This only
// SHRINKS the search space to necessary-condition-feasible patterns; every
// safe T-set still corresponds to a reachable pattern (K1755 (i)-(iv)).
function feasiblePatterns() {
  const pats = [];
  for (let k3 = 0; k3 <= Math.min(R, Math.floor(T / 3), Math.floor(U / 3)); k3++) {
    for (let k2 = 0; k2 <= Math.min(R - k3, T - 3 * k3, U - 3 * k3); k2++) {
      const k1 = T - 3 * k3 - 2 * k2;
      if (k1 < 0 || k3 + k2 + k1 > R) continue;
      pats.push([k3, k2, k1]);
    }
  }
  return pats;
}
const PATS = feasiblePatterns();
function randomPattern() {
  if (PATS.length === 0) throw new Error('no feasible pattern: T=' + T + ' U=' + U + ' R=' + R);
  const [k3, k2, k1] = PATS[Math.floor(rnd() * PATS.length)];
  const pool = [];
  for (let i = 0; i < k3; i++) pool.push(3);
  for (let i = 0; i < k2; i++) pool.push(2);
  for (let i = 0; i < k1; i++) pool.push(1);
  const sizes = new Array(R).fill(0);
  for (let i = pool.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = pool[i]; pool[i] = pool[j]; pool[j] = t; }
  for (let i = 0; i < R; i++) sizes[i] = pool[i] !== undefined ? pool[i] : 0;
  return sizes;
}

function initRandom() {
  for (let attempt = 0; attempt < 400; attempt++) {
    sumMask = [0, 0]; rowMask.fill(null); quadCount.fill(0); violated = 0;
    rows = Array.from({ length: R }, () => []);
    const sizes = randomPattern();
    let ok = true;
    const order = [...Array(R).keys()];
    for (let i = R - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = order[i]; order[i] = order[j]; order[j] = t; }
    for (const r of order) {
      if (!ok) break;
      if (sizes[r] === 0) continue;
      const cands = [];
      for (const zs of subsBySize[sizes[r]]) {
        const mk = maskOf(zs);
        if (!mk) continue;
        if (maskCollide(sumMask, mk)) continue;
        cands.push(zs);
      }
      if (cands.length === 0) { ok = false; break; }
      addRow(r, cands[Math.floor(rnd() * cands.length)]);
    }
    if (ok) return;
  }
  throw new Error('initRandom failed after 400 attempts');
}

function initWarm() {
  const w = JSON.parse(fs.readFileSync(WARM_FILE, 'utf8'));
  const ids = w.witness ?? w;
  if (ids.length !== T) throw new Error('warm witness size != T, got ' + ids.length);
  const perRow = Array.from({ length: R }, () => []);
  for (const p of ids) perRow[rowOf(p)].push(zOf(p));
  sumMask = [0, 0]; rowMask.fill(null); quadCount.fill(0); violated = 0;
  rows = Array.from({ length: R }, () => []);
  for (let r = 0; r < R; r++) {
    if (perRow[r].length === 0) continue;
    addRow(r, perRow[r].sort((x, y) => x - y));
  }
}

function witnessIds() {
  const ids = [];
  for (let r = 0; r < R; r++) for (const z of rows[r]) ids.push(pid(Math.floor(r / b), r % b, z));
  return ids.sort((x, y) => x - y);
}
function safeFull(ids) {
  const s = new Uint8Array(N);
  for (const p of ids) s[p] = 1;
  for (const q of cat.quads) { let c = 0; for (const p of q) c += s[p]; if (c === 4) return false; }
  return true;
}
function totalSize() { let t = 0; for (const r of rows) t += r.length; return t; }
function flushBest() {
  const ids = witnessIds();
  if (totalSize() !== T) return;
  // any3 (r35, disclosed): near-miss harvesting. True witnesses still go to
  // FLUSH_FILE unchanged (and exit); states with 0 < violated <= 3 are written
  // to NEARMISS_FILE for offline exhaustive repair (repair_nearmiss.js).
  if (safeFull(ids)) {
    if (!FLUSH_FILE) return;
    const rec = { box: cat.box, target: T, anneal_size: ids.length, witness: ids, seed: SEED, violated: violated };
    const tmp = FLUSH_FILE + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(rec, null, 1));
    fs.renameSync(tmp, FLUSH_FILE);
    return;
  }
  if (violated > 0 && violated <= 3 && NEARMISS_FILE) {
    const rec = { box: cat.box, target: T, anneal_size: ids.length, witness: ids, seed: SEED, violated: violated, note: 'near-miss state (not safe); harvest for repair' };
    const tmp = NEARMISS_FILE + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(rec, null, 1));
    fs.renameSync(tmp, NEARMISS_FILE);
  }
}

// ---- annealing -------------------------------------------------------------
if (WARM_FILE) initWarm(); else initRandom();
if (totalSize() !== T) throw new Error('init size mismatch: ' + totalSize());
let best = violated;
let accepted = 0, tried = 0, applied = 0;
const t0 = Date.now();
const TEMP0 = 2.5, TEMP1 = 0.02;

function accept(delta, temp, undo) {
  applied++;
  if (delta <= 0 || rnd() < Math.exp(-delta / temp)) {
    accepted++;
    if (violated < best) { best = violated; if (best <= 3) flushBest(); }
    return true;
  }
  undo();
  return false;
}

for (let it = 0; it < ITERS; it++) {
  if (violated === 0) {
    console.error('FOUND at iter ' + it);
    flushBest();
    console.log(JSON.stringify({ found: true, iters: it, seed: SEED, wall_ms: Date.now() - t0, witness: witnessIds() }));
    process.exit(0);
  }
  const temp = TEMP0 * Math.pow(TEMP1 / TEMP0, it / ITERS);
  const before = violated;
  const mv = rnd();
  if (mv < 0.10) {
    // move B: swap z-sets of two rows of EQUAL size >= 1
    const r1 = Math.floor(rnd() * R);
    let r2 = Math.floor(rnd() * R);
    if (r1 === r2) r2 = (r2 + 1) % R;
    tried++;
    const s1 = rows[r1].length, s2 = rows[r2].length;
    if (s1 !== s2 || s1 === 0) continue;
    const zs1 = rows[r1], zs2 = rows[r2];
    removeRow(r1); removeRow(r2);
    addRow(r1, zs2); addRow(r2, zs1);
    accept(violated - before, temp, () => { removeRow(r1); removeRow(r2); addRow(r1, zs1); addRow(r2, zs2); });
  } else if (mv < 0.45) {
    // move A: replace one z in one row (size >= 1)
    const r = Math.floor(rnd() * R);
    if (rows[r].length === 0) continue;
    const k = Math.floor(rnd() * rows[r].length);
    const z = Math.floor(rnd() * m);
    tried++;
    const oldZs = rows[r];
    if (oldZs.includes(z)) continue;
    const zs = oldZs.slice(); zs[k] = z; zs.sort((x, y) => x - y);
    const mk = maskOf(zs);
    if (!mk) continue;
    const other0 = sumMask[0] & ~rowMask[r][0], other1 = sumMask[1] & ~rowMask[r][1];
    if (((other0 & mk[0]) | (other1 & mk[1]))) continue;
    removeRow(r);
    addRow(r, zs);
    accept(violated - before, temp, () => { removeRow(r); addRow(r, oldZs); });
  } else if (mv < 0.65) {
    // move C: swap one z between two rows (both >= 1)
    const r1 = Math.floor(rnd() * R);
    let r2 = Math.floor(rnd() * R);
    if (r1 === r2) r2 = (r2 + 1) % R;
    if (rows[r1].length === 0 || rows[r2].length === 0) continue;
    const k1 = Math.floor(rnd() * rows[r1].length), k2 = Math.floor(rnd() * rows[r2].length);
    tried++;
    const zs1 = rows[r1], zs2 = rows[r2];
    const z1 = zs1[k1], z2 = zs2[k2];
    if (z1 === z2) continue;
    if (zs1.includes(z2) || zs2.includes(z1)) continue;
    const n1 = zs1.slice(); n1[k1] = z2; n1.sort((x, y) => x - y);
    const n2 = zs2.slice(); n2[k2] = z1; n2.sort((x, y) => x - y);
    const mk1 = maskOf(n1), mk2 = maskOf(n2);
    if (!mk1 || !mk2) continue;
    const other0 = sumMask[0] & ~rowMask[r1][0] & ~rowMask[r2][0];
    const other1 = sumMask[1] & ~rowMask[r1][1] & ~rowMask[r2][1];
    if (((other0 & (mk1[0] | mk2[0]))) | ((other1 & (mk1[1] | mk2[1])))) continue;
    if (maskCollide(mk1, mk2)) continue;
    removeRow(r1); removeRow(r2);
    addRow(r1, n1); addRow(r2, n2);
    accept(violated - before, temp, () => { removeRow(r1); removeRow(r2); addRow(r1, zs1); addRow(r2, zs2); });
  } else if (mv < 0.80) {
    // move D: re-roll one row (same size >= 1)
    const r = Math.floor(rnd() * R);
    if (rows[r].length === 0) continue;
    tried++;
    const oldZs = rows[r];
    removeRow(r);
    const cands = [];
    for (const zs of subsBySize[oldZs.length]) {
      const mk = maskOf(zs);
      if (!mk) continue;
      if (maskCollide(sumMask, mk)) continue;
      cands.push(zs);
    }
    if (cands.length === 0) { addRow(r, oldZs); continue; }
    const zs = cands[Math.floor(rnd() * cands.length)];
    addRow(r, zs);
    accept(violated - before, temp, () => { removeRow(r); addRow(r, oldZs); });
  } else if (mv < 0.90) {
    // move E: transfer one z from r1 (size>=2 or (size>=1 and target row can grow)) to r2
    const r1 = Math.floor(rnd() * R);
    let r2 = Math.floor(rnd() * R);
    if (r1 === r2) r2 = (r2 + 1) % R;
    if (rows[r1].length === 0 || rows[r2].length >= 3) continue;
    tried++;
    const zs1 = rows[r1].slice(), zs2 = rows[r2].slice();
    const k = Math.floor(rnd() * zs1.length);
    const z = zs1[k];
    if (zs2.includes(z)) continue;
    const n1 = zs1.slice(); n1.splice(k, 1);
    const n2 = zs2.slice(); n2.push(z); n2.sort((x, y) => x - y);
    const mk1 = n1.length ? maskOf(n1) : maskEmpty;
    const mk2 = maskOf(n2);
    if (!mk1 || !mk2) continue;
    // any2 fix 2b (round26, disclosed): rows[r2] may be empty here (transfer
    // into an empty row is legal), but removeRow sets rowMask[r2] = null for
    // empty rows -> TypeError at the mask reads below (observed: m=11 T=34
    // seed 31337). Treat null as the zero mask; semantics unchanged (an empty
    // row contributes nothing to sumMask).
    const rm2 = rowMask[r2] || [0, 0];
    const other0 = sumMask[0] & ~rowMask[r1][0] & ~rm2[0];
    const other1 = sumMask[1] & ~rowMask[r1][1] & ~rm2[1];
    if (((other0 & (mk1[0] | mk2[0]))) | ((other1 & (mk1[1] | mk2[1])))) continue;
    if (maskCollide(mk1, mk2)) continue;
    removeRow(r1); removeRow(r2);
    addRow(r1, n1); addRow(r2, n2);
    accept(violated - before, temp, () => { removeRow(r1); removeRow(r2); addRow(r1, zs1); addRow(r2, zs2); });
  } else {
    // move F: pattern shuffle on two rows: sizes (s1,s2) -> (s1',s2'), s1'+s2'=s1+s2, s1'!=s1
    const r1 = Math.floor(rnd() * R);
    let r2 = Math.floor(rnd() * R);
    if (r1 === r2) r2 = (r2 + 1) % R;
    tried++;
    const s = rows[r1].length + rows[r2].length;
    const options = [];
    for (let s1 = 0; s1 <= Math.min(3, s); s1++) { const s2 = s - s1; if (s2 >= 0 && s2 <= 3 && s1 !== rows[r1].length) options.push([s1, s2]); }
    if (options.length === 0) continue;
    const [ns1, ns2] = options[Math.floor(rnd() * options.length)];
    const zs1 = rows[r1].slice(), zs2 = rows[r2].slice();
    removeRow(r1); removeRow(r2);
    // fill r1 then r2 greedily; abort -> restore
    const mk1 = ns1 ? (() => { const c = []; for (const zs of subsBySize[ns1]) { const mk = maskOf(zs); if (mk && !maskCollide(sumMask, mk)) c.push(zs); } return c; })() : [[]];
    if (mk1.length === 0) { addRow(r1, zs1); addRow(r2, zs2); continue; }
    addRow(r1, mk1[Math.floor(rnd() * mk1.length)]);
    const mk2 = ns2 ? (() => { const c = []; for (const zs of subsBySize[ns2]) { const mk = maskOf(zs); if (mk && !maskCollide(sumMask, mk)) c.push(zs); } return c; })() : [[]];
    if (mk2.length === 0) { removeRow(r1); addRow(r1, zs1); addRow(r2, zs2); continue; }
    addRow(r2, mk2[Math.floor(rnd() * mk2.length)]);
    accept(violated - before, temp, () => { removeRow(r1); removeRow(r2); addRow(r1, zs1); addRow(r2, zs2); });
  }
  if (it % 200000 === 0 && it > 0) console.error('prog it=' + it + ' viol=' + violated + ' best=' + best + ' acc=' + accepted + '/' + applied + ' t=' + ((Date.now() - t0) / 1000 | 0) + 's');
}
console.log(JSON.stringify({ found: false, iters: ITERS, seed: SEED, best: best, wall_ms: Date.now() - t0 }));
if (best <= 3 && violated === best) flushBest(); // any3 final: only if current state IS the best (else keep the harvested best near-miss)
