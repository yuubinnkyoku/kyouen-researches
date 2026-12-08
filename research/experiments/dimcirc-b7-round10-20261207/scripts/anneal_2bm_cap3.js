// anneal_2bm_cap.js — structure-forced annealing witness finder for cap cells.
//
// For B(2,b,m) with target T = 6b (the 6b cap), the row-sum budget theorem
// [K1755] forces EVERY safe T-set to have exactly 3 points in each of the
// 2b rows (row cap 3 by the budget theorem; pigeonhole 2b*3 = 6b = T).
// Additionally the budget theorem forces all per-row pair sums (Sum2) to be
// pairwise disjoint across all 2b rows and contained in [1, 2m-3].
// This tool therefore searches ONLY in that forced structure:
//   state: rows[2b] each a 3-subset of {0..m-1}
//   hard constraint: the 6b pair sums are distinct and <= 2m-3
//   score: number of catalog forbidden quads fully inside the point set
//   moves: replace one z in one row by another z (subject to hard constraint)
// Acceptance: simulated annealing on the score. A state with score 0 is a
// genuine witness (re-verified against the FULL catalog before flushing,
// and offline by catalog-free witness_check.py).
//
// Usage: node anneal_2bm_cap.js <catalog.json> [iters] [seed]
// Env:   FLUSH_FILE=<path>  (best-so-far witness, atomically written)
//        WARM_FILE=<path>   (JSON {witness:[ids]} to warm-start, optional)
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const ITERS = parseInt(process.argv[3] || '2000000', 10);
const SEED = parseInt(process.argv[4] || '12345', 10);
const FLUSH_FILE = process.env.FLUSH_FILE || null;
const WARM_FILE = process.env.WARM_FILE || null;
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('x must be 2-valued');
const N = cat.n_points;
const R = 2 * b;
const T = 6 * b;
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
let rows = Array.from({ length: R }, () => []);
let sumMask = [0, 0];
const rowMask = new Array(R).fill(null);
const quadCount = new Int32Array(cat.quads.length);
let violated = 0;

function rowSums(zs) { const o = []; for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) o.push(zs[i] + zs[j]); return o; }
// two-word Sum2 mask: sums 1..30 -> lo bits 1..30, sums 31..62 -> hi bits 0..31.
// (Fixes the original 1<<s 32-bit-sign bug: sum 31 made the mask negative and
//  sums 32/33 wrapped onto bits 0/1, spuriously colliding with sums 1/2.)
function maskOf(zs) {
  let lo = 0, hi = 0;
  for (const s of rowSums(zs)) {
    if (s > U) return null;
    if (s <= 30) { const bit = 1 << s; if (lo & bit) return null; lo |= bit; }
    else { const hb = 1 << (s - 31); if (hi & hb) return null; hi |= hb; }
  }
  return [lo, hi];
}

function addRow(r, zs) {
  const mk = maskOf(zs);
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
  for (const z of rows[r]) {
    const p = pid(Math.floor(r / b), r % b, z);
    for (const qi of quadIdx[p]) { if (quadCount[qi] === 4) violated--; quadCount[qi]--; }
  }
  sumMask[0] &= ~rowMask[r][0]; sumMask[1] &= ~rowMask[r][1];
  rowMask[r] = null;
  rows[r] = [];
}

// all 3-subsets of {0..m-1}, precomputed
const allSubs = [];
{
  const rec = (start, cur) => {
    if (cur.length === 3) { allSubs.push(cur.slice()); return; }
    for (let z = start; z < m; z++) { cur.push(z); rec(z + 1, cur); cur.pop(); }
  };
  rec(0, []);
}

function initRandom() {
  for (let attempt = 0; attempt < 50; attempt++) {
    sumMask = [0, 0]; rowMask.fill(null); quadCount.fill(0); violated = 0;
    rows = Array.from({ length: R }, () => []);
    let ok = true;
    for (let r = 0; r < R && ok; r++) {
      // candidates that fit the current mask
      const cands = [];
      for (const zs of allSubs) {
        const mk = maskOf(zs);
        if (!mk) continue;
        if ((sumMask[0] & mk[0]) | (sumMask[1] & mk[1])) continue;
        cands.push(zs);
      }
      if (cands.length === 0) { ok = false; break; }
      addRow(r, cands[Math.floor(rnd() * cands.length)]);
    }
    if (ok) return;
  }
  throw new Error('initRandom failed after 50 attempts');
}

function initWarm() {
  const w = JSON.parse(fs.readFileSync(WARM_FILE, 'utf8'));
  const ids = w.witness ?? w;
  if (ids.length !== T) throw new Error('warm witness size != 6b, got ' + ids.length);
  const perRow = Array.from({ length: R }, () => []);
  for (const p of ids) perRow[rowOf(p)].push(zOf(p));
  for (let r = 0; r < R; r++) {
    if (perRow[r].length !== 3) throw new Error('warm witness not all-rows-3 at row ' + r);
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
function flushBest() {
  if (!FLUSH_FILE) return;
  const ids = witnessIds();
  if (!safeFull(ids)) { console.error('FLUSH REFUSED: not safeFull (violated=' + violated + ')'); return; }
  const rec = { box: cat.box, anneal_size: ids.length, witness: ids, seed: SEED, violated: violated };
  const tmp = FLUSH_FILE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(rec, null, 1));
  fs.renameSync(tmp, FLUSH_FILE);
}

// ---- annealing -------------------------------------------------------------
if (WARM_FILE) initWarm(); else initRandom();
let best = violated;
let accepted = 0, tried = 0, applied = 0;
const t0 = Date.now();
const TEMP0 = 2.5, TEMP1 = 0.02;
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
  if (mv < 0.15) {
    // move type B: swap the z-sets of two rows (Sum2 mask unchanged, catalog score changes)
    const r1 = Math.floor(rnd() * R);
    let r2 = Math.floor(rnd() * R);
    if (r1 === r2) r2 = (r2 + 1) % R;
    tried++;
    const zs1 = rows[r1], zs2 = rows[r2];
    removeRow(r1); removeRow(r2);
    addRow(r1, zs2); addRow(r2, zs1);
    applied++;
    const delta = violated - before;
    if (delta <= 0 || rnd() < Math.exp(-delta / temp)) {
      accepted++;
      if (violated < best) { best = violated; if (best <= 3) flushBest(); }
    } else {
      removeRow(r1); removeRow(r2);
      addRow(r1, zs1); addRow(r2, zs2);
    }
  } else if (mv < 0.55) {
    // move type A: replace one z in one row (subject to Sum2 hard constraint)
    const r = Math.floor(rnd() * R);
    const k = Math.floor(rnd() * 3);
    const z = Math.floor(rnd() * m);
    tried++;
    const oldZs = rows[r];
    if (z === oldZs[0] || z === oldZs[1] || z === oldZs[2]) continue;
    const zs = oldZs.slice();
    zs[k] = z;
    zs.sort((x, y) => x - y);
    const mk = maskOf(zs);
    if (!mk) continue;
    if (((sumMask[0] & ~rowMask[r][0]) & mk[0]) | ((sumMask[1] & ~rowMask[r][1]) & mk[1])) continue;   // cross-row Sum2 collision
    removeRow(r);
    addRow(r, zs);
    applied++;
    const delta = violated - before;
    if (delta <= 0 || rnd() < Math.exp(-delta / temp)) {
      accepted++;
      if (violated < best) { best = violated; if (best <= 3) flushBest(); }
    } else {
      removeRow(r);
      addRow(r, oldZs);
    }
  } else if (mv < 0.80) {
    // move type C: swap one z between two rows (changes both rows' Sum2)
    const r1 = Math.floor(rnd() * R);
    let r2 = Math.floor(rnd() * R);
    if (r1 === r2) r2 = (r2 + 1) % R;
    const k1 = Math.floor(rnd() * 3), k2 = Math.floor(rnd() * 3);
    tried++;
    const zs1 = rows[r1], zs2 = rows[r2];
    const z1 = zs1[k1], z2 = zs2[k2];
    if (z1 === z2) continue;
    if (zs1.includes(z2) || zs2.includes(z1)) continue;   // would duplicate within a row
    const n1 = zs1.slice(); n1[k1] = z2; n1.sort((x, y) => x - y);
    const n2 = zs2.slice(); n2[k2] = z1; n2.sort((x, y) => x - y);
    const mk1 = maskOf(n1), mk2 = maskOf(n2);
    if (!mk1 || !mk2) continue;
    // cross-row: both new masks must avoid all other rows' sums (rows r1,r2 currently included in sumMask)
    const other0 = sumMask[0] & ~rowMask[r1][0] & ~rowMask[r2][0];
    const other1 = sumMask[1] & ~rowMask[r1][1] & ~rowMask[r2][1];
    if (((other0 & (mk1[0] | mk2[0]))) | ((other1 & (mk1[1] | mk2[1])))) continue;
    if ((mk1[0] & mk2[0]) | (mk1[1] & mk2[1])) continue;   // the two new rows must not collide with each other
    removeRow(r1); removeRow(r2);
    addRow(r1, n1); addRow(r2, n2);
    applied++;
    const delta = violated - before;
    if (delta <= 0 || rnd() < Math.exp(-delta / temp)) {
      accepted++;
      if (violated < best) { best = violated; if (best <= 3) flushBest(); }
    } else {
      removeRow(r1); removeRow(r2);
      addRow(r1, zs1); addRow(r2, zs2);
    }
  } else {
    // move type D: re-roll one entire row from all candidates fitting the freed sums
    const r = Math.floor(rnd() * R);
    tried++;
    const oldZs = rows[r];
    removeRow(r);
    const cands = [];
    for (const zs of allSubs) {
      const mk = maskOf(zs);
      if (!mk) continue;
      if ((sumMask[0] & mk[0]) | (sumMask[1] & mk[1])) continue;
      cands.push(zs);
    }
    if (cands.length === 0) { addRow(r, oldZs); continue; }
    const zs = cands[Math.floor(rnd() * cands.length)];
    addRow(r, zs);
    applied++;
    const delta = violated - before;
    if (delta <= 0 || rnd() < Math.exp(-delta / temp)) {
      accepted++;
      if (violated < best) { best = violated; if (best <= 3) flushBest(); }
    } else {
      removeRow(r);
      addRow(r, oldZs);
    }
  }
  if (it % 200000 === 0 && it > 0) console.error('prog it=' + it + ' viol=' + violated + ' best=' + best + ' acc=' + accepted + '/' + applied + ' t=' + ((Date.now() - t0) / 1000 | 0) + 's');
}
console.log(JSON.stringify({ found: false, iters: ITERS, seed: SEED, best: best, wall_ms: Date.now() - t0 }));
if (violated < best) { best = violated; }
if (best <= 3) flushBest();
