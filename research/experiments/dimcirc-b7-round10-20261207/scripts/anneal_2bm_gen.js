// anneal_2bm_gen.js — generalized structure-forced annealing witness finder.
//
// For B(2,b,m) with target T <= 6b, the budget theorem [K1755] plus the
// collinearity row cap (any 4 points in a row are collinear => forbidden)
// forces every safe T-set to have row sizes s_r in {2,3} with
//   a rows of 3 and c rows of 2,  3a + 2c = T,  a + c = 2b
//   (=> c = 6b - T, a = T - 4b; requires 4b <= T <= 6b)
// and all within-row pair sums (Sum2) pairwise distinct across rows and
// <= 2m-3. This tool searches ONLY in that forced structure:
//   state: sizes[r] in {2,3}, rows[r] = sizes[r]-subset of {0..m-1}
//   hard constraint: the (2T - 8b) pair sums distinct and <= 2m-3
//   score: number of catalog forbidden quads fully inside the point set
//   moves: A (replace one z), B (swap two same-size rows), C (cross-row
//          z swap), D (re-roll one row), E (move the 2-row role)
// A state with score 0 is a genuine witness (re-verified against the FULL
// catalog before flushing, and offline by catalog-free witness_check.py).
//
// Usage: node anneal_2bm_gen.js <catalog.json> <T> [iters] [seed]
// Env:   FLUSH_FILE=<path>  (best-so-far witness, atomically written)
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const T = parseInt(process.argv[3], 10);
const ITERS = parseInt(process.argv[4] || '2000000', 10);
const SEED = parseInt(process.argv[5] || '12345', 10);
const FLUSH_FILE = process.env.FLUSH_FILE || null;
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const [aDim, b, m] = cat.box;
if (aDim !== 2) throw new Error('x must be 2-valued');
const N = cat.n_points;
const R = 2 * b;
if (T > 6 * b || T < 4 * b) throw new Error('T out of [4b, 6b]');
const U = 2 * m - 3;               // Sum2 universe [1, U]
const n2 = 6 * b - T;              // rows of 2
const n3 = T - 4 * b;              // rows of 3
const SUMS = 3 * n3 + n2;          // total pair sums = 2T - 8b
if (SUMS > U) throw new Error('budget infeasible: ' + SUMS + ' > ' + U);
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
let sizes = new Array(R).fill(3);
let rows = Array.from({ length: R }, () => []);
let sumMask = [0, 0];
const rowMask = new Array(R).fill(null);
const quadCount = new Int32Array(cat.quads.length);
let violated = 0;

function rowSums(zs) { const o = []; for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) o.push(zs[i] + zs[j]); return o; }
// two-word Sum2 mask: sums 1..30 -> lo bits, 31..62 -> hi bits (32-bit safe)
function maskOf(zs) {
  let lo = 0, hi = 0;
  for (const s of rowSums(zs)) {
    if (s > U) return null;
    if (s <= 30) { const bit = 1 << s; if (lo & bit) return null; lo |= bit; }
    else { const hb = 1 << (s - 31); if (hi & hb) return null; hi |= hb; }
  }
  return [lo, hi];
}
const maskHit = (sm, mk) => ((sm[0] & mk[0]) | (sm[1] & mk[1]));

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

// all k-subsets of {0..m-1}, precomputed
function subsets(k) {
  const out = [];
  const rec = (start, cur) => {
    if (cur.length === k) { out.push(cur.slice()); return; }
    for (let z = start; z < m; z++) { cur.push(z); rec(z + 1, cur); cur.pop(); }
  };
  rec(0, []);
  return out;
}
const allSubs = { 2: subsets(2), 3: subsets(3) };

function initRandom() {
  for (let attempt = 0; attempt < 200; attempt++) {
    sumMask = [0, 0]; rowMask.fill(null); quadCount.fill(0); violated = 0;
    rows = Array.from({ length: R }, () => []);
    sizes = new Array(R).fill(3);
    // choose which rows are 2-rows
    const idx = Array.from({ length: R }, (_, i) => i);
    for (let i = R - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
    for (let i = 0; i < n2; i++) sizes[idx[i]] = 2;
    // fill rows in random order
    const order = idx.slice();
    let ok = true;
    for (const r of order) {
      const cands = [];
      for (const zs of allSubs[sizes[r]]) {
        const mk = maskOf(zs);
        if (!mk) continue;
        if (maskHit(sumMask, mk)) continue;
        cands.push(zs);
      }
      if (cands.length === 0) { ok = false; break; }
      addRow(r, cands[Math.floor(rnd() * cands.length)]);
    }
    if (ok) return;
  }
  throw new Error('initRandom failed after 200 attempts');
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
initRandom();
let best = violated;
let accepted = 0, applied = 0;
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
  if (mv < 0.10) {
    // move B: swap z-sets of two same-size rows
    const r1 = Math.floor(rnd() * R);
    let r2 = Math.floor(rnd() * R);
    if (r1 === r2) r2 = (r2 + 1) % R;
    if (sizes[r1] !== sizes[r2]) continue;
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
  } else if (mv < 0.45) {
    // move A: replace one z in one row
    const r = Math.floor(rnd() * R);
    const k = Math.floor(rnd() * sizes[r]);
    const z = Math.floor(rnd() * m);
    const oldZs = rows[r];
    if (z === oldZs[0] || z === oldZs[1] || z === oldZs[2]) continue;
    const zs = oldZs.slice();
    zs[k] = z;
    zs.sort((x, y) => x - y);
    const mk = maskOf(zs);
    if (!mk) continue;
    if (maskHit([sumMask[0] & ~rowMask[r][0], sumMask[1] & ~rowMask[r][1]], mk)) continue;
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
  } else if (mv < 0.65) {
    // move C: swap one z between two rows (sizes preserved)
    const r1 = Math.floor(rnd() * R);
    let r2 = Math.floor(rnd() * R);
    if (r1 === r2) r2 = (r2 + 1) % R;
    const k1 = Math.floor(rnd() * sizes[r1]), k2 = Math.floor(rnd() * sizes[r2]);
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
    if ((mk1[0] & mk2[0]) | (mk1[1] & mk2[1])) continue;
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
  } else if (mv < 0.90) {
    // move D: re-roll one entire row from candidates of its size
    const r = Math.floor(rnd() * R);
    const oldZs = rows[r];
    removeRow(r);
    const cands = [];
    for (const zs of allSubs[sizes[r]]) {
      const mk = maskOf(zs);
      if (!mk) continue;
      if (maskHit(sumMask, mk)) continue;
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
  } else {
    // move E: move the 2-row role to another row (requires n2 >= 1)
    if (n2 === 0) continue;
    const r2 = sizes.indexOf(2);
    let r1 = Math.floor(rnd() * R);
    if (r1 === r2) r1 = (r1 + 1) % R;
    if (sizes[r1] !== 3) continue;
    const old1 = rows[r1], old2 = rows[r2];
    removeRow(r1); removeRow(r2);
    // r1 becomes a 2-row
    const cands2 = [];
    for (const zs of allSubs[2]) {
      const mk = maskOf(zs);
      if (!mk) continue;
      if (maskHit(sumMask, mk)) continue;
      cands2.push(zs);
    }
    if (cands2.length === 0) { addRow(r1, old1); addRow(r2, old2); continue; }
    const pair = cands2[Math.floor(rnd() * cands2.length)];
    sizes[r1] = 2; sizes[r2] = 3;
    addRow(r1, pair);
    const cands3 = [];
    for (const zs of allSubs[3]) {
      const mk = maskOf(zs);
      if (!mk) continue;
      if (maskHit(sumMask, mk)) continue;
      cands3.push(zs);
    }
    if (cands3.length === 0) {
      removeRow(r1);
      sizes[r1] = 3; sizes[r2] = 2;
      addRow(r1, old1); addRow(r2, old2);
      continue;
    }
    const tri = cands3[Math.floor(rnd() * cands3.length)];
    addRow(r2, tri);
    applied++;
    const delta = violated - before;
    if (delta <= 0 || rnd() < Math.exp(-delta / temp)) {
      accepted++;
      if (violated < best) { best = violated; if (best <= 3) flushBest(); }
    } else {
      removeRow(r1); removeRow(r2);
      sizes[r1] = 3; sizes[r2] = 2;
      addRow(r1, old1); addRow(r2, old2);
    }
  }
  if (it % 200000 === 0 && it > 0) console.error('prog it=' + it + ' viol=' + violated + ' best=' + best + ' acc=' + accepted + '/' + applied + ' t=' + ((Date.now() - t0) / 1000 | 0) + 's');
}
console.log(JSON.stringify({ found: false, iters: ITERS, seed: SEED, best: best, wall_ms: Date.now() - t0 }));
if (best <= 3) flushBest();
