// surgery.js — witness surgery toolkit for the (w x m, q) row-deficient
// maximal-safe witness search. Exact integer arithmetic throughout.
// Curve primitives (circleABC/lineABC/onCircle/onLine/verifyConfig) are
// reused verbatim from the pinned repo sat.js (kit seven-row-q8-m25-class-split-20261128).
//
// Commands:
//   census   <w> <m> <q> <stones.json>
//   curvesat <w> <m> <q> <stones.json> <x> <y>   // curves through a cell, stone-count hist
//   repair1  <w> <m> <q> <stones.json> <tx> <ty> [--nearmiss] // 1-move surgery, single unblocked cell
//   seeds    <w> <m> <q> <stones.json> <srcm>    // shifts+reflections census summary
'use strict';
const path = require('path');
const fs = require('fs');
const S = require(path.join(__dirname, 'sat.js'));

function loadStones(p) {
  const raw = JSON.parse(fs.readFileSync(p, 'utf8'));
  const arr = Array.isArray(raw) ? raw : raw.stones;
  return arr.map((pt) => [pt[0], pt[1]]);
}
const keyOf = (type, co) => type + ':' + co.join(',');
const onC = (c, x, y) => (c.type === 'line' ? S.onLine(c.co, x, y) : S.onCircle(c.co, x, y));

// All curves carrying >= 2 stones (lines via pairs) or >= 3 stones (circles
// via triples). Blocking curves (q-1 stones) necessarily appear here.
function allCurves(stones) {
  const N = stones.length;
  const map = new Map();
  for (let i = 0; i < N; i++) {
    for (let j = i + 1; j < N; j++) {
      const lo = S.lineABC(stones[i], stones[j]);
      const lk = keyOf('line', lo);
      if (!map.has(lk)) map.set(lk, { type: 'line', co: lo });
      for (let l = j + 1; l < N; l++) {
        const co = S.circleABC(stones[i], stones[j], stones[l]);
        if (!co) continue;
        const ck = keyOf('circle', co);
        if (!map.has(ck)) map.set(ck, { type: 'circle', co });
      }
    }
  }
  for (const c of map.values()) {
    const on = [];
    for (let i = 0; i < N; i++) {
      if (onC(c, stones[i][0], stones[i][1])) on.push(i);
    }
    c.stones = on;
  }
  return map;
}

function census(w, m, q, stones) {
  const curves = allCurves(stones);
  let maxCnt = 0;
  const unsafe = [];
  const blockers = [];
  for (const [k, c] of curves) {
    const n = c.stones.length;
    if (n > maxCnt) maxCnt = n;
    if (n >= q) unsafe.push({ key: k, n });
    else if (n === q - 1) blockers.push(c);
  }
  const stoneSet = new Set(stones.map((p) => p[0] + ',' + p[1]));
  const covered = new Set();
  for (const c of blockers) {
    for (let y = 0; y < w; y++)
      for (let x = 0; x < m; x++)
        if (onC(c, x, y) && !stoneSet.has(x + ',' + y)) covered.add(x + ',' + y);
  }
  const unblocked = [];
  for (let y = 0; y < w; y++)
    for (let x = 0; x < m; x++)
      if (!stoneSet.has(x + ',' + y) && !covered.has(x + ',' + y)) unblocked.push([x, y]);
  const rows = Array(w).fill(0);
  for (const p of stones) rows[p[1]]++;
  return {
    n: stones.length, maxCnt, safe: unsafe.length === 0,
    nUnsafe: unsafe.length, unsafeSample: unsafe.slice(0, 3),
    blockers: blockers.length, unblocked, rows, minRow: Math.min(...rows),
  };
}

// Curves through a (possibly empty) cell p, enumerated via p + stone pairs
// (circles) and p + single stones (lines). Returns Map key -> {type, co, stones}.
function curvesThrough(stones, p) {
  const N = stones.length;
  const map = new Map();
  for (let i = 0; i < N; i++) {
    const lo = S.lineABC(p, stones[i]);
    const lk = keyOf('line', lo);
    if (!map.has(lk)) map.set(lk, { type: 'line', co: lo });
    for (let j = i + 1; j < N; j++) {
      const co = S.circleABC(p, stones[i], stones[j]);
      if (!co) continue;
      const ck = keyOf('circle', co);
      if (!map.has(ck)) map.set(ck, { type: 'circle', co });
    }
  }
  for (const c of map.values()) {
    const on = [];
    for (let i = 0; i < N; i++) if (onC(c, stones[i][0], stones[i][1])) on.push(i);
    c.stones = on;
  }
  return map;
}

function repair1(w, m, q, stones, t, opts) {
  const t0 = Date.now();
  const N = stones.length;
  const cen = census(w, m, q, stones);
  if (!cen.safe) return { error: 'seed unsafe', cen };
  if (cen.unblocked.length !== 1 || cen.unblocked[0][0] !== t[0] || cen.unblocked[0][1] !== t[1]) {
    return { error: 'seed unblocked set != {t}', unblocked: cen.unblocked };
  }
  const stoneSet = new Set(stones.map((p) => p[0] + ',' + p[1]));
  // target curves: through t with exactly q-2 stones
  const tCurves = [];
  for (const c of curvesThrough(stones, t).values())
    if (c.stones.length === q - 2) tCurves.push(c);
  // candidate s cells: t itself + empty cells on target curves
  const sSet = new Map(); // key -> { x, y, tcurves: [curve refs] }
  sSet.set(t[0] + ',' + t[1], { x: t[0], y: t[1], tcurves: [] });
  for (const c of tCurves)
    for (let y = 0; y < w; y++)
      for (let x = 0; x < m; x++)
        if (onC(c, x, y) && !stoneSet.has(x + ',' + y) && !(x === t[0] && y === t[1])) {
          const k = x + ',' + y;
          if (!sSet.has(k)) sSet.set(k, { x, y, tcurves: [] });
          sSet.get(k).tcurves.push(c);
        }
  const results = [];
  let nCand = 0, nSafeFilter = 0, nTblockFilter = 0;
  for (const sInfo of sSet.values()) {
    const s = [sInfo.x, sInfo.y];
    const isT = s[0] === t[0] && s[1] === t[1];
    // curves through s: safety threats = those with q-1 stones
    const cs = curvesThrough(stones, s);
    const sevenc = [];
    for (const c of cs.values()) if (c.stones.length === q - 1) sevenc.push(c);
    for (let r = 0; r < N; r++) {
      // (a) t-blocking
      if (!isT) {
        let ok = false;
        for (const T of sInfo.tcurves) if (!T.stones.includes(r)) { ok = true; break; }
        if (!ok) { nTblockFilter++; continue; }
      }
      // (b) safety: every (q-1)-stone curve through s must contain r
      let safeOk = true;
      for (const c of sevenc) if (!c.stones.includes(r)) { safeOk = false; break; }
      if (!safeOk) { nSafeFilter++; continue; }
      nCand++;
      const ns = stones.slice();
      ns.splice(r, 1, s);
      const v = S.verifyConfig(w, m, q, ns);
      const rec = { s, r: stones[r], verify: v };
      if (v.ok) {
        rec.hit = true;
        results.push(rec);
        if (!opts.nearmiss) return { hit: rec, nCand, ms: Date.now() - t0, tCurves: tCurves.length, sCells: sSet.size };
      } else if (opts.nearmiss) {
        results.push(rec);
      }
    }
  }
  return {
    hit: null, nCand, nSafeFilter, nTblockFilter, ms: Date.now() - t0,
    tCurves: tCurves.length, sCells: sSet.size, nearmiss: results,
  };
}

// ---- efficient exact move evaluation ----
// prep() precomputes blocking-curve structure of a safe config; uncoveredMove()
// computes the exact unblocked-cell set after a single move (r out, s in),
// assuming the move passes the safety filter (every (q-1)-stone curve through
// s contains r). Multi-unblocked-cell seeds are supported: every unblocked
// cell is vacuously critical for all r.
function prep(w, m, q, stones, t) {
  const N = stones.length;
  const curves = allCurves(stones);
  const blockers = []; // {curve, stones:[idx], cells:[x,y] board cells on it}
  let maxCnt = 0;
  for (const c of curves.values()) {
    if (c.stones.length > maxCnt) maxCnt = c.stones.length;
    if (c.stones.length === q - 1) {
      const cells = [];
      for (let y = 0; y < w; y++)
        for (let x = 0; x < m; x++) if (onC(c, x, y)) cells.push([x, y]);
      blockers.push({ curve: c, stones: c.stones, cells });
    }
  }
  if (maxCnt >= q) throw new Error('prep on unsafe config');
  const stoneSet = new Set(stones.map((p) => p[0] + ',' + p[1]));
  // cellBlockers: empty cell -> [blocker indices through it]
  const cellBlockers = new Map();
  blockers.forEach((b, bi) => {
    for (const [x, y] of b.cells) {
      const k = x + ',' + y;
      if (stoneSet.has(k)) continue;
      if (!cellBlockers.has(k)) cellBlockers.set(k, []);
      cellBlockers.get(k).push(bi);
    }
  });
  // rCrit: stone idx -> [cellKeys] whose every blocking curve contains that stone
  const rCrit = new Map();
  for (let i = 0; i < N; i++) rCrit.set(i, []);
  for (const [k, bis] of cellBlockers) {
    const s0 = blockers[bis[0]].stones;
    const common = s0.filter((idx) => bis.every((bi) => blockers[bi].stones.includes(idx)));
    for (const r of common) rCrit.get(r).push(k);
  }
  // every empty cell with no blocking curve (unblocked) is vacuously critical
  // for all r; blocked cells were handled by the general loop above
  for (let y = 0; y < w; y++)
    for (let x = 0; x < m; x++) {
      const k = x + ',' + y;
      if (stoneSet.has(k) || cellBlockers.has(k)) continue;
      for (let i = 0; i < N; i++) rCrit.get(i).push(k);
    }
  return { w, m, q, stones, N, stoneSet, blockers, cellBlockers, rCrit, curves };
}

// exact uncovered set after move (r idx out, s=[x,y] in), given safety filter passed
function uncoveredMove(P, r, s) {
  const { w, m, q, stones, stoneSet, blockers, cellBlockers, rCrit } = P;
  const sKey = s[0] + ',' + s[1];
  const rPos = stones[r];
  // curves through s (in the seed config, s empty)
  const cs = curvesThrough(stones, s);
  const survivors = []; // (q-1)-stone curves through s containing r: stay (q-1)
  const new7 = []; // (q-2)-stone curves through s not containing r: become (q-1)
  for (const c of cs.values()) {
    const n = c.stones.length;
    if (n === q - 1 && c.stones.includes(r)) survivors.push(c);
    else if (n === q - 2 && !c.stones.includes(r)) new7.push(c);
  }
  const covered = new Set();
  const mark = (c) => {
    for (let y = 0; y < w; y++)
      for (let x = 0; x < m; x++)
        if (onC(c, x, y) && !stoneSet.has(x + ',' + y) && !(x === rPos[0] && y === rPos[1]))
          covered.add(x + ',' + y);
  };
  for (const c of survivors) mark(c);
  for (const c of new7) mark(c);
  const uncovered = [];
  for (const k of P.rCrit.get(r)) {
    if (k === sKey) continue; // s now occupied
    const [x, y] = k.split(',').map(Number);
    if (covered.has(k)) continue;
    // survived via a blocking curve through s?
    let surv = false;
    for (const bi of cellBlockers.get(k) || []) {
      if (onC(blockers[bi].curve, s[0], s[1])) { surv = true; break; }
    }
    if (surv) continue;
    uncovered.push([x, y]);
  }
  // removed stone's position becomes empty: covered iff some survivor passes it
  if (survivors.length === 0) uncovered.push(rPos);
  return { uncovered, survivors: survivors.length, new7: new7.length };
}

// seeds: place a witness from a srcm-wide board onto w x m via dx shifts and
// H/V/HV reflections; report census for each placement.
function seeds(w, m, q, stones, srcm) {
  const out = [];
  const refl = {
    id: (p) => [p[0], p[1]],
    H: (p) => [srcm - 1 - p[0], p[1]],
    V: (p) => [p[0], w - 1 - p[1]],
    HV: (p) => [srcm - 1 - p[0], w - 1 - p[1]],
  };
  for (const [name, f] of Object.entries(refl)) {
    const base = stones.map(f);
    let minx = 1e9, maxx = -1e9;
    for (const p of base) { minx = Math.min(minx, p[0]); maxx = Math.max(maxx, p[0]); }
    for (let dx = -minx; maxx + dx <= m - 1; dx++) {
      if (dx === 0 && name === 'id' && srcm === m) continue; // identical to src board
      const pl = base.map((p) => [p[0] + dx, p[1]]);
      const c = census(w, m, q, pl);
      out.push({ refl: name, dx, minRow: c.minRow, safe: c.safe, unblocked: c.unblocked, n: c.n });
    }
  }
  return out;
}

if (require.main === module) {
  const cmd = process.argv[2];
  const [w, m, q] = process.argv.slice(3, 6).map(Number);
  const stones = loadStones(process.argv[6]);
  if (cmd === 'census') {
    console.log(JSON.stringify(census(w, m, q, stones)));
  } else if (cmd === 'curvesat') {
    const p = process.argv.slice(7, 9).map(Number);
    const h = {};
    for (const c of curvesThrough(stones, p).values())
      h[c.stones.length] = (h[c.stones.length] || 0) + 1;
    console.log(JSON.stringify({ cell: p, hist: h }));
  } else if (cmd === 'repair1') {
    const t = process.argv.slice(7, 9).map(Number);
    const nearmiss = process.argv.includes('--nearmiss');
    console.log(JSON.stringify(repair1(w, m, q, stones, t, { nearmiss })));
  } else if (cmd === 'seeds') {
    const srcm = Number(process.argv[7]);
    console.log(JSON.stringify(seeds(w, m, q, stones, srcm), null, 1));
  } else {
    console.log('cmds: census|curvesat|repair1|seeds');
  }
}
module.exports = { census, repair1, seeds, allCurves, curvesThrough, loadStones, prep, uncoveredMove };
