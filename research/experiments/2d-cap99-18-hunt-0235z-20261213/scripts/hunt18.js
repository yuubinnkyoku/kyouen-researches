// hunt18.js — randomized hunt for 18-point quad-free witnesses on (9,9) and (8,9).
// Phase A: random greedy 17-point witnesses (LCG restarts) + immediate +1 test
//          (a 17-witness that admits an addable cell IS an 18-witness).
// Phase B: min-conflicts random walk on 18-point sets: remove a violating point,
//          recompute addable cells of the 17-base; if any -> WITNESS; else add a
//          min-violation cell and continue.
// Predicates: ablib forbidden4 || forbidden4_rat (engine verify3d identical).
// Any witness is re-verified here by full C(18,4) scan and must also pass the
// published determinant-family verify_witness.py before any claim.
'use strict';
const { forbidden4, forbidden4_rat } = require('./engine/ablib.js');
function bad4(p1, p2, p3, p4) { return forbidden4(p1, p2, p3, p4) || forbidden4_rat(p1, p2, p3, p4); }
function fullViol(set) {
  const n = set.length; let v = 0;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++)
    if (bad4(set[i], set[j], set[k], set[l])) v++;
  return v;
}
// LCG (numerical recipes)
function mkRng(seed) { let s = seed >>> 0; return () => { s = (1664525 * s + 1013904223) >>> 0; return s / 4294967296; }; }

function hunt(a, b, T, budgetMs, seed, label, seedIdxArg) {
  const rng = mkRng(seed);
  const N = a * b;
  const t0 = Date.now();
  let restarts = 0, phaseBSteps = 0, bestViol = Infinity;
  const log = (m) => console.log(`[${label}] ${m}`);

  const idx2p = (i) => [Math.floor(i / b), i % b, 0];
  const key = (p) => p[0] * 1000 + p[1];

  // blocked[] maintenance for greedy: cell blocked if some triple of S + cell is forbidden
  function addableFromBlocked(blocked, used) {
    const res = [];
    for (let i = 0; i < N; i++) if (!blocked[i] && !used[i]) res.push(i);
    return res;
  }
  function newBlockedByPoint(p, S, blocked) {
    // quads {x, p, s1, s2}: for each pair in S, for each cell x
    const bl = blocked.slice();
    for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) {
      for (let x = 0; x < N; x++) {
        if (bl[x]) continue;
        if (x === key(p) % 1000 + 0) { /* noop */ }
        const xp = idx2p(x);
        if (bad4(xp, p, S[i], S[j])) bl[x] = 1;
      }
    }
    // quads {x, p, s1, s2} handled; quads {p, x, s, s'} same form; quads {x, s1, s2, s3} already blocked
    return bl;
  }

  // Phase A: greedy builds with restarts; check +1 on each completed (T-1)-set
  function greedyOne() {
    const used = new Array(N).fill(0);
    const blocked = new Array(N).fill(0);
    const S = [];
    while (S.length < T - 1) {
      const cands = addableFromBlocked(blocked, used);
      if (cands.length === 0) return null;
      const c = cands[Math.floor(rng() * cands.length)];
      const cp = idx2p(c);
      const Sp = S.map(idx2p);
      used[c] = 1; S.push(c);
      // update blocked for pairs with cp
      for (let x = 0; x < N; x++) {
        if (blocked[x] || used[x]) continue;
        const xp = idx2p(x);
        for (let i = 0; i < Sp.length && !blocked[x]; i++) for (let j = i + 1; j < Sp.length && !blocked[x]; j++)
          if (bad4(xp, cp, Sp[i], Sp[j])) blocked[x] = 1;
      }
    }
    return S.slice();
  }

  function addableCells(S) { // cells addable to S (no quad c+3S)
    const Sp = S.map(idx2p);
    const used = new Set(S);
    const res = [];
    for (let x = 0; x < N; x++) {
      if (used.has(x)) continue;
      const xp = idx2p(x); let ok = true;
      for (let i = 0; i < Sp.length && ok; i++) for (let j = i + 1; j < Sp.length && ok; j++) for (let k = j + 1; k < Sp.length && ok; k++)
        if (bad4(xp, Sp[i], Sp[j], Sp[k])) ok = false;
      if (ok) res.push(x);
    }
    return res;
  }
  function violCount(S, c) { // quads {c}+3S
    const Sp = S.map(idx2p); const cp = idx2p(c); let v = 0;
    for (let i = 0; i < Sp.length; i++) for (let j = i + 1; j < Sp.length; j++) for (let k = j + 1; k < Sp.length; k++)
      if (bad4(cp, Sp[i], Sp[j], Sp[k])) v++;
    return v;
  }

  // Phase B walk from a (T-1)-set + 1 cell
  function violatingQuads(set) {
    const Sp = set.map(idx2p); const n = Sp.length; const quads = [];
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++)
      if (bad4(Sp[i], Sp[j], Sp[k], Sp[l])) quads.push([i, j, k, l]);
    return quads;
  }
  function walk(Sbase, startExtra) {
    let S = Sbase.slice(); let extra = startExtra;
    for (let step = 0; step < 400; step++) {
      phaseBSteps++;
      const full = S.concat([extra]);
      const v = fullViol(full.map(idx2p));
      if (v < bestViol) { bestViol = v; if (v <= 1) log(`  walk bestViol=${v} (steps=${phaseBSteps})`); }
      if (v === 0) { return fullViol(full.map(idx2p)) === 0 ? full : null; }
      // remove a random point OF a random violating quad (kills that quad)
      const vq = violatingQuads(full);
      const q = vq[Math.floor(rng() * vq.length)];
      const r = q[Math.floor(rng() * 4)];
      const base = full.filter((_, i) => i !== r);
      if (fullViol(base.map(idx2p)) === 0) {
        const A = addableCells(base);
        if (A.length > 0) {
          const cand = base.concat([A[Math.floor(rng() * A.length)]]);
          if (fullViol(cand.map(idx2p)) === 0) return cand;
        }
      }
      // pick min-violation cell to add (random tie-break among best)
      let bestV = Infinity; const bests = [];
      const baseSet = new Set(base);
      for (let x = 0; x < N; x++) {
        if (baseSet.has(x)) continue;
        const vv = violCount(base, x);
        if (vv < bestV) { bestV = vv; bests.length = 0; bests.push(x); }
        else if (vv === bestV) bests.push(x);
      }
      S = base; extra = bests[Math.floor(rng() * bests.length)];
    }
    return null;
  }

  // Seed mode: skip greedy, walk repeatedly from a fixed (T-1)-seed with
  // different startExtra cells and RNG streams.
  function seedWalk(seedIdx) {
    const S = seedIdx.slice();
    for (let tries = 0; tries < 100000; tries++) {
      if (Date.now() - t0 > budgetMs) { log('seedwalk budget out'); return null; }
      // pick startExtra = random free cell (min-violation among a sample)
      let best = -1, bestV = Infinity;
      const sset = new Set(S);
      for (let x = 0; x < N; x++) {
        if (sset.has(x)) continue;
        const vv = violCount(S, x);
        if (vv < bestV) { bestV = vv; best = x; }
      }
      const w = walk(S, best);
      if (w) { log(`WITNESS(seedwalk) tries=${tries}`); return w; }
    }
    return null;
  }

  while (Date.now() - t0 < budgetMs) {
    if (seedIdxArg) { const w = seedWalk(seedIdxArg); if (w) return w; log('seedwalk exhausted'); return null; }
    restarts++;
    const S = greedyOne();
    if (S === null) continue;
    // +1 test
    const A = addableCells(S);
    if (A.length > 0) {
      const w = S.concat([A[0]]);
      log(`WITNESS(+1 on random ${T - 1}-set) restart=${restarts}`);
      return w;
    }
    // Phase B walk seeded from this (T-1)-set + least-bad cell
    let best = -1, bestV = Infinity;
    for (let x = 0; x < N; x++) {
      if (S.includes(x)) continue;
      const vv = violCount(S, x);
      if (vv < bestV) { bestV = vv; best = x; }
    }
    const w = walk(S, best);
    if (w) { log(`WITNESS(walk) restart=${restarts} steps=${phaseBSteps}`); return w; }
    if (restarts % 200 === 0) log(`  restarts=${restarts} bestViol=${bestViol} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
  }
  log(`exhausted budget: restarts=${restarts} walkSteps=${phaseBSteps} bestViol=${bestViol}`);
  return null;
}

const a = +process.argv[2], b = +process.argv[3], T = +process.argv[4];
const budgetMs = +(process.argv[5] || 60) * 1000;
const seed = +(process.argv[6] || 12345);
const label = process.argv[7] || `${a}x${b}@${T}`;
const seedIdxArg = process.argv[8] ? JSON.parse(process.argv[8]) : null;
const w = hunt(a, b, T, budgetMs, seed, label, seedIdxArg);
if (w) {
  const pts = w.map(idx => [Math.floor(idx / b), idx % b]);
  const viol = fullViol(pts.map(p => [p[0], p[1], 0]));
  console.log(`FINAL witness(${label}) viol=${viol}`);
  console.log(JSON.stringify(pts));
} else {
  console.log(`FINAL none(${label})`);
}
