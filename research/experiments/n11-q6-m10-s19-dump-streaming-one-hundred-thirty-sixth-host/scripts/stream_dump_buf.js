// search_mu6_census.js — FULL CENSUS of mu-level maximal safe configurations
// for q=6 on the 4 x m board (mu(4,m) = 16,17,17,18,19 for m=10..14;
// controls at m=6..9).  Derived from the published search_mu410.js (K1676)
// with the search core unchanged except the all-solutions census machinery
// taken from the published search_mu7_census.js (q=7 mu-level census,
// 2026-12-05): all-solutions semantics (no first-witness stop, neither
// within a pair nor across pairs), per-pair solution dedup by placed mask,
// failedSet reused as a fully-explored memo.
//
// q=6 levels (verbatim from search_mu410.js / K1676):
//   * circle catalog threshold >= 6 board points, circle-block condition
//     |C n S| = 5, row cap 5 (6 horizontal collinear is the only line
//     violation: non-horizontal lines meet 4 horizontal rows in <= 4 < 6
//     points).
//   * E-characterization (L4, proved): maximal safe <=> safe + every empty
//     cell row-blocked (its row has exactly 5 stones) or circle-blocked (a
//     catalog circle through the cell has exactly 5 stones).
//   * published circle census (q48_q6_exclusion lineage / K1662 bounds
//     experiment): the >=6-point circles on 4 x m number
//     17,24,35,46,61,76,95,114,137,162,191 for m=6..16.
//
// Arrangement enumeration: per-row-bounded tuples, using the PUBLISHED row
// lower bounds for maximal safe configurations (per-A complete elimination,
// four-row-q6-bounds-m10-m15-20261204, all unknown=0):
//   m=10: outer rows (0,3) in [2,5], inner rows (1,2) in [1,5]
//   m=11,12: all rows in [2,5]
//   m=13: all rows in [3,5]
//   m=14: all rows in [4,5]
//   m=15: inner rows exactly 5, outer rows in [4,5]
//   m<=9: NO published bounds -> all tuples in [0,5] (complete without
//     relying on any bound; census at Sigma=mu only).
// Completeness: every maximal safe configuration on 4 x m satisfies the
// row bounds (for m>=10, published per-A elimination) and has its profile
// tuple enumerated, and within its arrangement the two smallest rows are
// exactly the fixed rows (same covering argument as K1672..K1676).
//
// Modes:
//   node search_mu6_census.js calib
//   node search_mu6_census.js controlW <witnesses.jsonl>   -- for each
//        witness: fix its two smallest rows, searchPair must find a witness
//   node search_mu6_census.js control10    -- m=10 16-stone witness, fix
//        rows (0,1) = (full, 1 stone): 9 demands
//   node search_mu6_census.js control10z   -- m=10 witness, fix rows (2,3)
//        = (full, full): zero demands, fill (5,1) + completion on 1-row
//   node search_mu6_census.js census <m> <sigma> -- ALL solutions of every
//        arrangement of that Sigma (no witness stop).  env: PERM_FROM
//        (default 0), PERM_TO (default all), DUMP_SEARCHED=<prefix>,
//        DUMP_WITNESS=<file>, CAP_NODES (default 2e9), CAP_FILL (5e8).
//   node search_mu6_census.js run <m> <sigma>   -- first-witness sweep
'use strict';

function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function generateCircles(width) {
  const products = Array.from({ length: 2 * width - 1 }, () => []);
  for (let a = 0; a < width; a++) for (let b = a + 1; b < width; b++) products[a + b].push(a * b);
  const keys = new Set();
  const keyStr = (k) => k.join(',');
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const h = j - i;
    for (let s = 0; s < 2 * width - 1; s++) {
      for (const pa of products[s]) for (const pb of products[s]) {
        const c = pb - pa - h * (i + j);
        const d = h * pa - h * i * i - c * i;
        const key = [h, -s * h, c, d];
        let g = 0;
        for (const v of key) g = gcd2(g, v);
        for (let idx = 0; idx < 4; idx++) key[idx] = Math.trunc(key[idx] / g);
        keys.add(keyStr(key));
      }
    }
  }
  const out = [];
  for (const ks of keys) {
    const [a, b, c, d] = ks.split(',').map(Number);
    let mask = 0n;
    const points = [];
    for (let y = 0; y < 4; y++) {
      const disc = b * b - 4 * a * (a * y * y + c * y + d);
      if (disc < 0) continue;
      let root = Math.floor(Math.sqrt(disc));
      while ((root + 1) * (root + 1) <= disc) root++;
      while (root * root > disc) root--;
      if (root * root !== disc) continue;
      for (const sign of [-1, 1]) {
        const numerator = -b + sign * root;
        if (numerator % (2 * a) !== 0) continue;
        const x = numerator / (2 * a);
        if (x < 0 || x >= width) continue;
        const k = y * width + x;
        if (((mask >> BigInt(k)) & 1n) === 0n) { mask |= 1n << BigInt(k); points.push(k); }
      }
    }
    if (points.length >= 6) out.push({ mask, points });
  }
  return out;
}

function buildCatalog(m, fixPair, freePair) {
  const circles = generateCircles(m);
  const NC = circles.length;
  const rFix = [new Int32Array(NC), new Int32Array(NC)];
  const ptsFree = new Array(NC);
  const cntFree = new Int32Array(NC);
  for (let id = 0; id < NC; id++) {
    ptsFree[id] = [];
    for (const k of circles[id].points) {
      const y = (k / m) | 0, x = k % m;
      const fp = fixPair.indexOf(y);
      if (fp >= 0) rFix[fp][id] |= 1 << x;
      else ptsFree[id].push(freePair.indexOf(y) * m + x);
    }
    cntFree[id] = ptsFree[id].length;
  }
  const incFix = [Array.from({ length: m }, () => []), Array.from({ length: m }, () => [])];
  const incFree = Array.from({ length: 2 * m }, () => []);
  for (let id = 0; id < NC; id++) {
    for (let p = 0; p < 2; p++)
      for (let x = 0; x < m; x++)
        if (rFix[p][id] & (1 << x)) incFix[p][x].push(id);
    for (const t of ptsFree[id]) incFree[t].push(id);
  }
  return { circles, NC, rFix, ptsFree, cntFree, incFix, incFree, m, fixPair, freePair };
}

const POP16 = new Uint8Array(1 << 16);
for (let i = 1; i < (1 << 16); i++) POP16[i] = POP16[i >> 1] + (i & 1);
function pc(x) { return POP16[x]; }

function subsetMasks(m, k) {
  const out = [];
  const rec = (start, rem, cur) => {
    if (rem === 0) { out.push(cur); return; }
    for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x));
  };
  rec(0, k, 0);
  return out;
}

// Per-row-bounded arrangements for q=6 (row cap 5).  Bounds are published
// per-A eliminations for m=10..15; m<=9 has none, so all tuples in [0,5].
function rowBounds(m) {
  // BOUNDS=published: per-A published row lower bounds (see header).
  // BOUNDS=none (default): unbounded tuples in [0,5] — complete without
  // relying on any bound (used for the mu+1 census and for controls).
  if (process.env.BOUNDS === 'published') {
    if (m === 10) return [2, 1, 1, 2];
    if (m === 11 || m === 12) return [2, 2, 2, 2];
    if (m === 13) return [3, 3, 3, 3];
    if (m === 14) return [4, 4, 4, 4];
    if (m === 15) return [4, 5, 5, 4];
  }
  return [0, 0, 0, 0];
}
function arrangementsQ6(m, sigma) {
  const lo = rowBounds(m);
  const out = [];
  for (let a0 = lo[0]; a0 <= 5; a0++) for (let a1 = lo[1]; a1 <= 5; a1++)
    for (let a2 = lo[2]; a2 <= 5; a2++) for (let a3 = lo[3]; a3 <= 5; a3++) {
      if (a0 + a1 + a2 + a3 === sigma) out.push([a0, a1, a2, a3]);
    }
  return out;
}

// arrangement for a profile tuple: fix the two smallest rows (ties -> lower index)
function arrangementOf(profile) {
  const order = profile.map((s, r) => ({ s, r })).sort((x, y) => x.s - y.s || x.r - y.r);
  const fixRows = [order[0].r, order[1].r];
  const freeRows = [order[2].r, order[3].r];
  freeRows.sort((x, y) => x - y);
  fixRows.sort((x, y) => x - y);
  const targets = [profile[freeRows[0]], profile[freeRows[1]]];
  const completion = [];
  for (let p = 0; p < 2; p++) if (targets[p] < 5) completion.push(p);
  return { profile, fix: fixRows, free: freeRows, targets, completion };
}

// ---------- search core (same contract as search_mu410.js, q=7 levels) ----------
let NEED = null, aFree = null, rowCnt = null, placed = 0, failedSet = null;
let solutions = null; // Set of placed masks (all-solutions census)
let nodes = 0n, cap = 0n, aborted = false;
let CAT = null, TARGETS = null, COMPLETION = null;
let fillLeafs = 0, fillCap = 0, fillAborted = false;

function demandsOf(mFix) {
  const list = [];
  for (let p = 0; p < 2; p++) {
    if (pc(mFix[p]) < 5)
      for (let x = 0; x < CAT.m; x++) if (!(mFix[p] & (1 << x))) list.push({ p, x });
  }
  return list;
}
function buildOptions(demands) {
  return demands.map(d => {
    const inc = CAT.incFix[d.p][d.x];
    const opts = [];
    for (const id of inc) {
      if (NEED[id] >= 1 && NEED[id] <= CAT.cntFree[id]) {
        const cells = CAT.ptsFree[id];
        const need = NEED[id];
        const n = cells.length;
        for (let bits = 0; bits < (1 << n); bits++) {
          if (POP16[bits] !== need) continue;
          const T = [];
          for (let i = 0; i < n; i++) if ((bits >> i) & 1) T.push(cells[i]);
          opts.push({ id, cells: T });
        }
      }
    }
    return opts;
  });
}
function satisfied(d) {
  const inc = CAT.incFix[d.p][d.x];
  for (const id of inc) if (aFree[id] === NEED[id] && NEED[id] >= 1) return true;
  return false;
}
function tryPlace(cells, addOut) {
  const delta = [0, 0];
  const toAdd = [];
  for (const t of cells) {
    if (!((placed >> t) & 1)) { toAdd.push(t); delta[(t / CAT.m) | 0]++; }
  }
  if (rowCnt[0] + delta[0] > TARGETS[0] || rowCnt[1] + delta[1] > TARGETS[1]) return false;
  for (const t of toAdd) {
    for (const id of CAT.incFree[t]) {
      let extra = 0;
      for (const v of toAdd) if (CAT.ptsFree[id].indexOf(v) >= 0) extra++;
      if (aFree[id] + extra > NEED[id]) return false;
    }
  }
  for (const t of toAdd) {
    placed |= (1 << t);
    rowCnt[(t / CAT.m) | 0]++;
    for (const id of CAT.incFree[t]) aFree[id]++;
    addOut.push(t);
  }
  return true;
}
function undo(addOut) {
  for (const t of addOut) {
    placed &= ~(1 << t);
    rowCnt[(t / CAT.m) | 0]--;
    for (const id of CAT.incFree[t]) aFree[id]--;
  }
}
function completionOK() {
  for (const p of COMPLETION) {
    for (let x = 0; x < CAT.m; x++) {
      const t = p * CAT.m + x;
      if ((placed >> t) & 1) continue;
      const inc = CAT.incFree[t];
      let ok = false;
      for (const id of inc) if (aFree[id] === NEED[id] && NEED[id] >= 1) { ok = true; break; }
      if (!ok) return false;
    }
  }
  return true;
}
function fillAll() {
  if (rowCnt[0] === TARGETS[0] && rowCnt[1] === TARGETS[1]) {
    fillLeafs++;
    if (fillLeafs > fillCap) { fillAborted = true; return false; }
    if (COMPLETION.length === 0 || completionOK()) {
      if (solutions !== null) { solutions.add(placed); return false; }
      return true;  // first-witness semantics (searchPair / controlW / run)
    }
    return false;
  }
  let r = 0;
  if (rowCnt[0] === TARGETS[0]) r = 1;
  else if (rowCnt[1] === TARGETS[1]) r = 0;
  else r = (TARGETS[0] - rowCnt[0] <= TARGETS[1] - rowCnt[1]) ? 0 : 1;
  for (let x = 0; x < CAT.m; x++) {
    const t = r * CAT.m + x;
    if ((placed >> t) & 1) continue;
    const addOut = [];
    if (tryPlace([t], addOut)) {
      if (fillAll()) return true;
      undo(addOut);
      if (fillAborted) return false;
    }
  }
  return false;
}
function visit(demands, options) {
  if (failedSet.has(placed)) return false;
  if (++nodes > cap) { aborted = true; return false; }
  let best = -1, bestLen = Infinity, anyUnsat = false;
  for (let di = 0; di < demands.length; di++) {
    if (satisfied(demands[di])) continue;
    anyUnsat = true;
    if (options[di].length < bestLen) { bestLen = options[di].length; best = di; }
    if (bestLen === 0) break;
  }
  if (!anyUnsat) {
    const r = fillAll();
    if (solutions === null && r) return true;
    if (!fillAborted) failedSet.add(placed);
    return false;
  }
  if (bestLen === 0) { failedSet.add(placed); return false; }
  for (const o of options[best]) {
    const addOut = [];
    if (tryPlace(o.cells, addOut)) {
      const r = visit(demands, options);
      if (solutions === null && r) return true;
      undo(addOut);
      if (aborted || fillAborted) return false;
    }
  }
  failedSet.add(placed);
  return false;
}
function searchPair(mFix, cat, targets, completion, capBig, fillCapBig) {
  CAT = cat; TARGETS = targets; COMPLETION = completion;
  cap = capBig; nodes = 0n; aborted = false; placed = 0;
  fillLeafs = 0; fillCap = fillCapBig; fillAborted = false;
  rowCnt = [0, 0];
  failedSet = new Set();
  solutions = null; // first-witness semantics (controlW / controlK1177_10 / run)
  const NC = cat.NC;
  NEED = new Int32Array(NC);
  aFree = new Int32Array(NC);
  for (let id = 0; id < NC; id++) {
    const f = pc(mFix[0] & cat.rFix[0][id]) + pc(mFix[1] & cat.rFix[1][id]);
    NEED[id] = 5 - f;
    if (NEED[id] < 1) return { status: 'infeasible' };
  }
  const demands = demandsOf(mFix);
  const options = buildOptions(demands);
  for (let di = 0; di < demands.length; di++) {
    if (options[di].length === 0) return { status: 'quickfail', demand: demands[di] };
  }
  if (visit(demands, options)) {
    const rows = [[], [], [], []];
    for (let x = 0; x < cat.m; x++) {
      if ((mFix[0] >> x) & 1) rows[cat.fixPair[0]].push(x);
      if ((mFix[1] >> x) & 1) rows[cat.fixPair[1]].push(x);
    }
    for (let t = 0; t < 2 * cat.m; t++) if ((placed >> t) & 1) rows[cat.freePair[(t / cat.m) | 0]].push(t % cat.m);
    for (const r of rows) r.sort((a, b) => a - b);
    return { status: 'witness', rows, nodes: Number(nodes), fillLeafs };
  }
  if (fillAborted) return { status: 'unknown', reason: 'fillcap', nodes: Number(nodes), fillLeafs };
  return { status: aborted ? 'unknown' : 'eliminated', nodes: Number(nodes), fillLeafs };
}

// CENSUS: all-solutions variant.  Same init/quickfail contract as searchPair;
// explores the whole space, records every solution (deduped by placed mask).
function searchPairAll(mFix, cat, targets, completion, capBig, fillCapBig) {
  CAT = cat; TARGETS = targets; COMPLETION = completion;
  cap = capBig; nodes = 0n; aborted = false; placed = 0;
  fillLeafs = 0; fillCap = fillCapBig; fillAborted = false;
  rowCnt = [0, 0];
  failedSet = new Set();
  solutions = new Set();
  const NC = cat.NC;
  NEED = new Int32Array(NC);
  aFree = new Int32Array(NC);
  for (let id = 0; id < NC; id++) {
    const f = pc(mFix[0] & cat.rFix[0][id]) + pc(mFix[1] & cat.rFix[1][id]);
    NEED[id] = 5 - f;
    if (NEED[id] < 1) return { status: 'infeasible', sols: [] };
  }
  const demands = demandsOf(mFix);
  const options = buildOptions(demands);
  for (let di = 0; di < demands.length; di++) {
    if (options[di].length === 0) return { status: 'quickfail', demand: demands[di], sols: [] };
  }
  visit(demands, options);
  const sols = [];
  for (const pm of solutions) {
    const rows = [[], [], [], []];
    for (let x = 0; x < cat.m; x++) {
      if ((mFix[0] >> x) & 1) rows[cat.fixPair[0]].push(x);
      if ((mFix[1] >> x) & 1) rows[cat.fixPair[1]].push(x);
    }
    for (let t = 0; t < 2 * cat.m; t++) if ((pm >> t) & 1) rows[cat.freePair[(t / cat.m) | 0]].push(t % cat.m);
    for (const r of rows) r.sort((a, b) => a - b);
    sols.push(rows);
  }
  sols.sort((A, B) => JSON.stringify(A) < JSON.stringify(B) ? -1 : 1);
  if (fillAborted) return { status: 'unknown', reason: 'fillcap', nodes: Number(nodes), fillLeafs, sols };
  if (aborted) return { status: 'unknown', reason: 'nodecap', nodes: Number(nodes), fillLeafs, sols };
  return { status: sols.length ? 'witness' : 'eliminated', nodes: Number(nodes), fillLeafs, sols };
}

const mode = process.argv[2];
const fs = require('fs');

if (mode === 'calib') {
  // q=6 catalog census m=6..16: published counts (q48_q6_exclusion
  // lineage / K1662 bounds experiment catalog_check):
  //   17,24,35,46,61,76,95,114,137,162,191 for m=6..16 (>=6-point circles).
  const expect = {6:17,7:24,8:35,9:46,10:61,11:76,12:95,13:114,14:137,15:162,16:191};
  let allOK = true;
  const out = [];
  for (let m = 6; m <= 16; m++) {
    const cat = buildCatalog(m, [0, 3], [1, 2]);
    const ok = cat.NC === expect[m];
    if (!ok) allOK = false;
    out.push({ m, circles: cat.NC, expect: expect[m], ok });
  }
  out.push({ calib: allOK ? 'PASS' : 'FAIL' });
  console.log(JSON.stringify(out));
  process.exit(allOK ? 0 : 1);
}

if (mode === 'controlW') {
  // positive control: for each published witness (JSONL rows), fix its two
  // smallest rows (same rule as arrangementOf) and require searchPair to
  // find a witness completion.
  const file = process.argv[3];
  const lines = fs.readFileSync(file, 'utf8').trim().split('\n').filter(Boolean);
  let pass = 0, fail = 0;
  const fails = [];
  for (const line of lines) {
    const w = JSON.parse(line);
    const m = w.m;
    const profile = w.rows.map(r => r.length);
    const arr = arrangementOf(profile);
    const cat = buildCatalog(m, arr.fix, arr.free);
    const mFix = [w.rows[arr.fix[0]].reduce((a, x) => a | (1 << x), 0),
                  w.rows[arr.fix[1]].reduce((a, x) => a | (1 << x), 0)];
    const res = searchPair(mFix, cat, arr.targets, arr.completion, 20000000n, 2000000);
    if (res.status === 'witness') pass++;
    else { fail++; if (fails.length < 10) fails.push({ rows: w.rows, status: res.status }); }
  }
  console.log(JSON.stringify({ control: 'controlW', file, n: lines.length, pass, fail, fails }));
  process.exit(fail === 0 && pass > 0 ? 0 : 1);
}

if (mode === 'control10') {
  // published m=10 16-stone witness, profile (5,1,5,5):
  // rows [2,3,4,5,6],[0],[1,3,4,5,8],[3,4,5,6,7]. Fix rows (0,1)=(full,1):
  // demands from the 1-stone row only (9 cells, row-block impossible);
  // free rows (2,3) targets (5,5).
  const m = 10;
  const cat = buildCatalog(m, [0, 1], [2, 3]);
  const W = [[2,3,4,5,6],[0],[1,3,4,5,8],[3,4,5,6,7]];
  const mFix = [W[0].reduce((a, x) => a | (1 << x), 0), W[1].reduce((a, x) => a | (1 << x), 0)];
  const res = searchPair(mFix, cat, [5, 5], [], 20000000n, 2000000);
  console.log(JSON.stringify({ control: 'm10-witness-fix01-(full,1)', circles: cat.NC,
    search: { status: res.status, nodes: res.nodes, rows: res.rows || null } }, null, 1));
  process.exit(res.status === 'witness' ? 0 : 1);
}

if (mode === 'control10z') {
  // m=10 16-stone witness, profile (5,1,5,5): fix rows (2,3) = (full, full)
  // -> zero demands; free rows (0,1) targets (5,1), completion on the 1-row.
  const m = 10;
  const cat = buildCatalog(m, [2, 3], [0, 1]);
  const W = [[2,3,4,5,6],[0],[1,3,4,5,8],[3,4,5,6,7]];
  const mFix = [W[2].reduce((a, x) => a | (1 << x), 0), W[3].reduce((a, x) => a | (1 << x), 0)];
  const res = searchPair(mFix, cat, [5, 1], [1], 20000000n, 2000000);
  console.log(JSON.stringify({ control: 'm10-witness-fix23-(full,full)-targets(5,1)-completion1row', circles: cat.NC,
    search: { status: res.status, nodes: res.nodes, fillLeafs: res.fillLeafs, rows: res.rows || null } }, null, 1));
  process.exit(res.status === 'witness' ? 0 : 1);
}

if (mode === 'census') {
  const m = parseInt(process.argv[3]);
  const sigma = parseInt(process.argv[4]);
  const capBig = BigInt(process.env.CAP_NODES || '2000000000');
  const fillCapBig = parseInt(process.env.CAP_FILL || '500000000');
  const permFrom = parseInt(process.env.PERM_FROM || '0');
  const permTo = parseInt(process.env.PERM_TO || '999');
  const dumpPrefix = process.env.DUMP_SEARCHED || null;
  const dumpWitness = process.env.DUMP_WITNESS || null;
  const t0 = Date.now();
  const allPerms = arrangementsQ6(m, sigma);
  const out = [];
  let totalPairs = 0, totalQF = 0, totalSearched = 0, totalUnk = 0, totalWit = 0, totalSol = 0;
  const witFd = dumpWitness ? fs.openSync(dumpWitness, 'w') : null;
  const witBuf = []; const WIT_FLUSH = 65536;
  for (let pi = 0; pi < allPerms.length; pi++) {
    if (pi < permFrom || pi >= permTo) continue;
    const profile = allPerms[pi];
    const arr = arrangementOf(profile);
    const cat = buildCatalog(m, arr.fix, arr.free);
    const A0 = subsetMasks(m, profile[arr.fix[0]]);
    const A1 = subsetMasks(m, profile[arr.fix[1]]);
    let pairs = 0, quickfail = 0, searched = 0, eliminated = 0, unknown = 0, witnessPairs = 0, sols = 0;
    let maxNodes = 0, sumNodes = 0n, maxFill = 0, sumFill = 0n, reachedFill = 0;
    const searchedPairs = [];
    for (let i = 0; i < A0.length; i++) for (let j = 0; j < A1.length; j++) {
      pairs++;
      const res = searchPairAll([A0[i], A1[j]], cat, arr.targets, arr.completion, capBig, fillCapBig);
      if (res.status === 'quickfail' || res.status === 'infeasible') { quickfail++; continue; }
      searched++;
      if (dumpPrefix) searchedPairs.push(i + ',' + j);
      const n = res.nodes || 0;
      sumNodes += BigInt(n); if (n > maxNodes) maxNodes = n;
      if (res.fillLeafs > 0) { reachedFill++; sumFill += BigInt(res.fillLeafs); if (res.fillLeafs > maxFill) maxFill = res.fillLeafs; }
      if (res.status === 'witness') {
        witnessPairs++; sols += res.sols.length;
        if (witFd !== null) for (const rows of res.sols) {
          witBuf.push(JSON.stringify({ m, q: 6, size: sigma, profile, perm: pi, i, j, rows }));
          if (witBuf.length >= WIT_FLUSH) { fs.writeSync(witFd, witBuf.join('\n') + '\n'); witBuf.length = 0; }
        }
      }
      else if (res.status === 'unknown') unknown++;
      else eliminated++;
    }
    if (dumpPrefix) fs.writeFileSync(`${dumpPrefix}_s${sigma}_p${pi}.csv`, searchedPairs.join('\n') + (searchedPairs.length ? '\n' : ''));
    out.push({ perm: pi, profile, fix: arr.fix, free: arr.free, targets: arr.targets, completion: arr.completion,
      fixSizes: [profile[arr.fix[0]], profile[arr.fix[1]]], pairs, quickfail, searched, eliminated, unknown,
      witnessPairs, solutions: sols, reachedFill, fill_stats: { max: maxFill, sum: Number(sumFill) }, nodes_stats: { max: maxNodes, sum: Number(sumNodes) } });
    totalPairs += pairs; totalQF += quickfail; totalSearched += searched; totalUnk += unknown;
    totalWit += witnessPairs; totalSol += sols;
    console.error(JSON.stringify({ perm: pi, profile: profile.join(','), pairs, quickfail, searched, unknown, witnessPairs, solutions: sols, ms: Date.now() - t0 }));
  }
  if (witFd !== null) { if (witBuf.length) fs.writeSync(witFd, witBuf.join('\n') + '\n'); fs.closeSync(witFd); }
  console.log(JSON.stringify({ summary: 'mu6-mu-level-full-census', q: 6, m, sigma, perms: allPerms.length,
    permRange: [permFrom, Math.min(permTo, allPerms.length)],
    total: { pairs: totalPairs, quickfail: totalQF, searched: totalSearched, unknown: totalUnk, witnessPairs: totalWit, solutions: totalSol },
    arrangements: out, ms: Date.now() - t0 }, null, 1));
  process.exit(totalUnk > 0 ? 4 : (totalSol > 0 ? 0 : 3));
}

if (mode === 'run') {
  const m = parseInt(process.argv[3]);
  const sigma = parseInt(process.argv[4]);
  const capBig = BigInt(process.env.CAP_NODES || '20000000');
  const fillCapBig = parseInt(process.env.CAP_FILL || '2000000');
  const dumpPrefix = process.env.DUMP_SEARCHED || null;
  const dumpWitness = process.env.DUMP_WITNESS || null;
  const t0 = Date.now();
  const allPerms = arrangementsQ6(m, sigma);
  const out = [];
  let totalPairs = 0, totalQF = 0, totalSearched = 0, totalUnk = 0, totalWit = 0;
  const witLines = [];
  for (let pi = 0; pi < allPerms.length; pi++) {
    const profile = allPerms[pi];
    const arr = arrangementOf(profile);
    const cat = buildCatalog(m, arr.fix, arr.free);
    const A0 = subsetMasks(m, profile[arr.fix[0]]);
    const A1 = subsetMasks(m, profile[arr.fix[1]]);
    let pairs = 0, quickfail = 0, searched = 0, eliminated = 0, unknown = 0, witnesses = 0;
    let maxNodes = 0, sumNodes = 0n, maxFill = 0, sumFill = 0n, reachedFill = 0;
    let firstWitness = null;
    const searchedPairs = [];
    outer:
    for (let i = 0; i < A0.length; i++) for (let j = 0; j < A1.length; j++) {
      pairs++;
      const res = searchPair([A0[i], A1[j]], cat, arr.targets, arr.completion, capBig, fillCapBig);
      if (res.status === 'quickfail') { quickfail++; continue; }
      searched++;
      if (dumpPrefix) searchedPairs.push(i + ',' + j);
      const n = res.nodes || 0;
      sumNodes += BigInt(n); if (n > maxNodes) maxNodes = n;
      if (res.fillLeafs > 0) { reachedFill++; sumFill += BigInt(res.fillLeafs); if (res.fillLeafs > maxFill) maxFill = res.fillLeafs; }
      if (res.status === 'witness') {
        witnesses++; firstWitness = { i, j, rows: res.rows };
        if (dumpWitness) witLines.push(JSON.stringify({ m, q: 6, size: sigma, profile, perm: pi, i, j, rows: res.rows }));
        break outer;
      }
      else if (res.status === 'unknown') unknown++;
      else eliminated++;
    }
    if (dumpPrefix) fs.writeFileSync(`${dumpPrefix}_s${sigma}_p${pi}.csv`, searchedPairs.join('\n') + (searchedPairs.length ? '\n' : ''));
    out.push({ perm: pi, profile, fix: arr.fix, free: arr.free, targets: arr.targets, completion: arr.completion,
      fixSizes: [profile[arr.fix[0]], profile[arr.fix[1]]], pairs, quickfail, searched, eliminated, unknown,
      witnesses, reachedFill, fill_stats: { max: maxFill, sum: Number(sumFill) }, nodes_stats: { max: maxNodes, sum: Number(sumNodes) }, first_witness: firstWitness });
    totalPairs += pairs; totalQF += quickfail; totalSearched += searched; totalUnk += unknown; totalWit += witnesses;
    console.error(JSON.stringify({ perm: pi, profile: profile.join(','), pairs, quickfail, searched, unknown, witnesses, ms: Date.now() - t0 }));
  }
  if (dumpWitness) fs.writeFileSync(dumpWitness, witLines.join('\n') + (witLines.length ? '\n' : ''));
  console.log(JSON.stringify({ summary: 'mu6-profile-sweep', q: 6, m, sigma, perms: allPerms.length,
    total: { pairs: totalPairs, quickfail: totalQF, searched: totalSearched, unknown: totalUnk, witnesses: totalWit },
    arrangements: out, ms: Date.now() - t0 }, null, 1));
  process.exit(totalWit > 0 ? 0 : (totalUnk > 0 ? 4 : 3));
}
