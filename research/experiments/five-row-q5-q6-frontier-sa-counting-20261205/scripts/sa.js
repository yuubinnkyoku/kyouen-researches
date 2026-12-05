// Local-search (SA + targeted repair) witness finder for row-deficient maximal safe
// configurations on w x m q-point boards.
// Usage: node sa.js W M Q K MODE SEEDARG SEEDVAL STEPS T0 [SHIFT]
'use strict';
const { buildCensus } = require('./engine.js');

function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

class Search {
  constructor(cen) {
    this.cen = cen;
    const { N } = cen;
    this.occ = new Uint8Array(N);
    this.cnt = new Int32Array(cen.curves.length);
    this.blockedBy = new Int32Array(N);
    this.violations = 0;
    this.unblockedEmpty = 0;
    this.stones = [];
  }
  addStone(cell) {
    const { cen } = this; const { q } = cen;
    this.occ[cell] = 1; this.stones.push(cell);
    const transHot = [];
    for (const ci of cen.cellCurves[cell]) {
      const c = ++this.cnt[ci];
      if (c >= q) this.violations++;
      if (c === q - 1) transHot.push(ci);
    }
    const wasUnblocked = this.blockedBy[cell] === 0; // pre-transition state
    for (const ci of transHot) {
      for (const p of cen.curvePts[ci]) {
        this.blockedBy[p]++;
        if (!this.occ[p] && this.blockedBy[p] === 1) this.unblockedEmpty--;
      }
    }
    if (wasUnblocked) this.unblockedEmpty--;
  }
  removeStone(cell) {
    const { cen } = this; const { q } = cen;
    this.occ[cell] = 0;
    const idx = this.stones.indexOf(cell); this.stones.splice(idx, 1);
    const transCold = [];
    for (const ci of cen.cellCurves[cell]) {
      const c = --this.cnt[ci];
      if (c >= q - 1) this.violations--;
      if (c === q - 2) transCold.push(ci);
    }
    for (const ci of transCold) {
      for (const p of cen.curvePts[ci]) {
        this.blockedBy[p]--;
        if (p !== cell && !this.occ[p] && this.blockedBy[p] === 0) this.unblockedEmpty++;
      }
    }
    if (this.blockedBy[cell] === 0) this.unblockedEmpty++;
  }
  recomputeAll() {
    const { cen } = this; const { N, q } = cen;
    this.cnt.fill(0); this.blockedBy.fill(0);
    for (let cell = 0; cell < N; cell++) this.occ[cell] = 0;
    for (const s of this.stones) this.occ[s] = 1;
    for (let ci = 0; ci < cen.curves.length; ci++) {
      let c = 0;
      for (const p of cen.curvePts[ci]) if (this.occ[p]) c++;
      this.cnt[ci] = c;
    }
    this.violations = 0;
    for (let ci = 0; ci < cen.curves.length; ci++) {
      const c = this.cnt[ci];
      if (c >= q) this.violations += c - q + 1;
      if (c >= q - 1) for (const p of cen.curvePts[ci]) this.blockedBy[p]++;
    }
    this.unblockedEmpty = 0;
    for (let cell = 0; cell < N; cell++) if (!this.occ[cell] && this.blockedBy[cell] === 0) this.unblockedEmpty++;
  }
  energy() { return 1000 * this.violations + this.unblockedEmpty; }
  rows() {
    const r = Array(this.cen.w).fill(0);
    for (const s of this.stones) r[Math.floor(s / this.cen.m)]++;
    return r;
  }
  checkInvariant() { // debug: compare incremental vs full recompute
    const v = this.violations, u = this.unblockedEmpty, b = Int32Array.from(this.blockedBy);
    this.recomputeAll();
    let ok = v === this.violations && u === this.unblockedEmpty;
    if (ok) for (let i = 0; i < b.length; i++) if (b[i] !== this.blockedBy[i]) { ok = false; break; }
    if (!ok) throw new Error('incremental invariant mismatch');
  }
}

function rowsAfter(S, s, e, q) {
  const m = S.cen.m, w = S.cen.w;
  const r = Array(w).fill(0);
  for (const st of S.stones) r[Math.floor(st / m)]++;
  r[Math.floor(s / m)]--; r[Math.floor(e / m)]++;
  return r;
}
function moveOk(S, s, e, q) {
  if (S.occ[e]) return false;
  const rows = rowsAfter(S, s, e, q);
  for (const v of rows) if (v > q - 1) return false;
  if (Math.min(...rows) > q - 2) return false;
  return true;
}

function runChain(S, q, steps, T0, rng) {
  const { N } = S.cen;
  let bestE = S.energy(), bestStones = Int32Array.from(S.stones);
  let accepts = 0, moves = 0;
  for (let step = 0; step < steps; step++) {
    let s = -1, e = -1;
    const pick = rng();
    if (S.unblockedEmpty > 0 && pick < 0.5) {
      for (let tries = 0; tries < 128; tries++) {
        const c = Math.floor(rng() * N);
        if (!S.occ[c] && S.blockedBy[c] === 0) {
          const cands = S.cen.cellCurves[c];
          const ci = cands[Math.floor(rng() * cands.length)];
          const pts = S.cen.curvePts[ci];
          const target = pts[Math.floor(rng() * pts.length)];
          if (!S.occ[target]) {
            const st = S.stones[Math.floor(rng() * S.stones.length)];
            if (moveOk(S, st, target, q)) { s = st; e = target; break; }
          }
        }
      }
    } else if (S.violations > 0 && pick < 0.85) {
      for (let tries = 0; tries < 128; tries++) {
        const ci = Math.floor(rng() * S.cen.curves.length);
        if (S.cnt[ci] >= q) {
          const pts = S.cen.curvePts[ci];
          const from = pts[Math.floor(rng() * pts.length)];
          if (S.occ[from]) {
            const to = Math.floor(rng() * N);
            if (moveOk(S, from, to, q)) { s = from; e = to; break; }
          }
        }
      }
    }
    if (s < 0) {
      for (let tries = 0; tries < 128; tries++) {
        const st = S.stones[Math.floor(rng() * S.stones.length)];
        const to = Math.floor(rng() * N);
        if (moveOk(S, st, to, q)) { s = st; e = to; break; }
      }
    }
    if (s < 0) continue;
    moves++;
    const preE = S.energy();
    S.removeStone(s); S.addStone(e);
    const postE = S.energy();
    const dE = postE - preE;
    const Temp = Math.max(0.15, T0 * (1 - step / steps));
    if (dE <= 0 || rng() < Math.exp(-dE / Temp)) {
      accepts++;
      if (postE < bestE) { bestE = postE; bestStones = Int32Array.from(S.stones); }
      if (postE === 0) return { found: true, stones: Int32Array.from(S.stones), steps: step, moves, accepts };
    } else {
      S.removeStone(e); S.addStone(s);
    }
  }
  return { found: false, bestE, bestStones, moves, accepts };
}

function randomStart(S, k, q, rng) {
  const { w, m } = S.cen;
  S.stones = []; S.occ.fill(0);
  const r = Array(w).fill(0);
  let rem = k;
  for (let i = 0; i < w && rem > 0; i++) {
    const cap = Math.min(q - 1, rem);
    const take = Math.floor(rng() * (cap + 1));
    r[i] = take; rem -= take;
  }
  for (let i = 0; i < w && rem > 0; i++) { const add = Math.min(q - 1 - r[i], rem); r[i] += add; rem -= add; }
  if (Math.min(...r) > q - 2) r[Math.floor(rng() * w)] = q - 2;
  for (let y = 0; y < w; y++) {
    const chosen = new Set();
    while (chosen.size < r[y]) chosen.add(Math.floor(rng() * m));
    for (const x of chosen) { const c = y * m + x; S.occ[c] = 1; S.stones.push(c); }
  }
  S.recomputeAll();
  return r;
}

function transplantStart(S, seedStones, shiftX) {
  const { m } = S.cen;
  S.stones = []; S.occ.fill(0);
  for (const [x, y] of seedStones) {
    const xx = x + shiftX;
    if (xx < 0 || xx >= m) return null;
    const c = y * m + xx;
    S.occ[c] = 1; S.stones.push(c);
  }
  S.recomputeAll();
  return S.rows();
}

module.exports = { Search, runChain, randomStart, transplantStart, mulberry32, moveOk };

if (require.main === module) {
  const [W, M, Q, K, mode, seedJson, seedVal, steps, T0, shift] = process.argv.slice(2);
  const t0 = Date.now();
  const cen = buildCensus(+W, +M, +Q);
  console.log(`census ${cen.curves.length} curves (${Date.now() - t0} ms)`);
  const rng = mulberry32(+seedVal || 12345);
  const S = new Search(cen);
  if (mode === 'transplant') {
    const seed = JSON.parse(require('fs').readFileSync(seedJson, 'utf8')).stones;
    const prof = transplantStart(S, seed, +shift || 0);
    if (!prof) { console.log('shift out of range'); process.exit(1); }
    console.log('transplant rows:', JSON.stringify(prof), 'E:', S.energy());
  } else if (mode === 'profile') {
    // profile mode: JSON array of row counts
    const prof = JSON.parse(seedJson);
    S.stones = []; S.occ.fill(0);
    const { w, m } = cen;
    for (let y = 0; y < w; y++) {
      const chosen = new Set();
      while (chosen.size < prof[y]) chosen.add(Math.floor(rng() * m));
      for (const x of chosen) { const c = y * m + x; S.occ[c] = 1; S.stones.push(c); }
    }
    S.recomputeAll();
    console.log('profile rows:', JSON.stringify(S.rows()), 'E:', S.energy());
  } else {
    const prof = randomStart(S, +K, +Q, rng);
    console.log('random rows:', JSON.stringify(prof), 'E:', S.energy());
  }
  const res = runChain(S, +Q, +steps || 2000000, +T0 || 8, rng);
  console.log(JSON.stringify({ found: res.found, bestE: res.bestE, steps: res.steps, moves: res.moves, accepts: res.accepts, ms: Date.now() - t0 }));
  if (res.found) {
    const stones = [...res.stones].map(c => [c % +M, Math.floor(c / +M)]);
    console.log('WITNESS ' + JSON.stringify(stones));
  } else if (res.bestE <= 3) {
    const stones = [...res.bestStones].map(c => [c % +M, Math.floor(c / +M)]);
    console.log('BEST ' + JSON.stringify({ E: res.bestE, stones }));
  }
}