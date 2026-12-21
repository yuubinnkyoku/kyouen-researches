// search_mu5.js — decide mu(4,m) for q=5 on the 4 x m board (m=12 primary;
// controls at m=10,11; extension to m=13..20).  Derived from the published
// search_mu7.js (K1677) with the q=5 port.  The search core (two-fixed-row
// arrangement search, demand-based branching, quick check, completion check)
// is UNCHANGED from the K1672..K1677 lineage; the q=5 changes are:
//
//   (1) circle catalog threshold >= 5 board points (q=5: any violating or
//       blocking circle carries >= 5 board points — L2, K1641);
//   (2) circle-block condition |C n S| = 4 (q-1) and row cap 4 (L1: only
//       horizontal lines can carry 5 collinear points on a 4-row board);
//   (3) NEED=0 circle blocks are NEW for q=5 (impossible for q=7, where
//       8-point local circles give NEED = 6 - f >= 2): a catalog circle with
//       all 4 block stones already among the two FIXED rows (f = 4, NEED = 0)
//       is a valid circle block for its empty cells, and free-row stones
//       must avoid it (capacity 0, enforced by tryPlace).  satisfied() and
//       completionOK() therefore accept NEED = 0 with aFree = 0, and the
//       q=7 `NEED < 1 -> infeasible` early return is removed.
//   (4) arrangements are ALL tuples (a0,..,a3) with a_i in [0,4] and no
//       per-row lower bounds (none published for q=5);
//   (5) `placed` is carried as TWO 32-bit masks (one per free row): q=5
//       targets m up to 20, so the single-number mask of the q=7 code
//       (2m <= 24 bits) would wrap at t >= 32;
//   (6) 32-bit popcount: the q=7 POP16[x] table only covers 16-bit masks
//       (safe for m <= 12); for m >= 17 row masks reach bit 16+, where
//       POP16[x] is undefined, f becomes NaN and the Int32Array NEED store
//       silently coerces it to 0 (found via the m=19 controlW failure;
//       pc(x) = POP16[x & 0xffff] + POP16[x >>> 16] fixes it);
//   (7) quick check fast path: per-demand viability (satisfied via a
//       NEED=0 circle, or some circle with 1 <= NEED <= cntFree) is checked
//       BEFORE any option-subset enumeration, so quickfail pairs cost
//       O(demands x incidence) instead of building full option lists;
//   (8) catalogs / subset tables are cached per m and per fixPair (the q=7
//       code rebuilt generateCircles per arrangement);
//   (9) run mode is chunked: `run <m> <sigma> <permStart> <permEnd>` appends
//       one JSON line per arrangement to $OUT (resume-capable; permEnd is
//       clamped to the arrangement count), with DUMP_SEARCHED=<prefix>
//       per-arrangement searched-pair CSVs and DUMP_WITNESS=<file> witness
//       JSONL as in K1677.
//
// Published inputs used (not re-proved here):
//   * E-characterization (L4, proved for general q in the q6-q7-mu
//     experiment): maximal safe <=> safe + every empty cell row-blocked
//     (its row has exactly 4 stones) or circle-blocked (a catalog circle
//     through the cell has exactly 4 stones).
//   * L1/L2 (K1641/K1501): non-horizontal lines meet the 4 rows in <= 4
//     points; blocking/violating circles carry >= 5 board points.
//   * K1641 mu(4,m) for m=4..11 (calibration targets: catalog circle counts
//     5,10,17,28,39,62,85,112 and the m=10,11 mu transitions).
//   * K1501 witness band (upper bounds for m=12..19 and positive controls).
//
// Circle generation VERBATIM from the published q48_q6_exclusion.js lineage
// (same code as search_mu7.js), with the >= 7 filter lowered to >= 5.
//
// Modes:
//   node search_mu5.js calib          — catalog census m=4..20 vs K1641
//   node search_mu5.js census <m>     — detailed catalog structure for one m
//   node search_mu5.js controlW <witnesses.jsonl>
//   node search_mu5.js run <m> <sigma> <permStart> <permEnd>
//     env: OUT (append JSONL), DUMP_SEARCHED, DUMP_WITNESS, CAP_NODES, CAP_FILL
//   node search_mu5.js merge <m> <sigma> <jsonl...> — merge chunked run
//     outputs into one result JSON (same schema as the K1677 result files)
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
    if (points.length >= 5) out.push({ mask, points });   // q=5: threshold >= 5
  }
  return out;
}

// ---- caches ----
const CIRCLE_CACHE = new Map();
function circlesFor(m) {
  if (!CIRCLE_CACHE.has(m)) CIRCLE_CACHE.set(m, generateCircles(m));
  return CIRCLE_CACHE.get(m);
}
const SUBSET_CACHE = new Map();
function subsetMasks(m, k) {
  const key = m * 32 + k;
  if (SUBSET_CACHE.has(key)) return SUBSET_CACHE.get(key);
  const out = [];
  const rec = (start, rem, cur) => {
    if (rem === 0) { out.push(cur); return; }
    for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x));
  };
  rec(0, k, 0);
  SUBSET_CACHE.set(key, out);
  return out;
}

const CAT_CACHE = new Map();
function buildCatalog(m, fixPair, freePair) {
  const key = m + ':' + fixPair[0] + ',' + fixPair[1];
  if (CAT_CACHE.has(key)) return CAT_CACHE.get(key);
  const circles = circlesFor(m);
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
  const cat = { circles, NC, rFix, ptsFree, cntFree, incFix, incFree, m, fixPair, freePair };
  CAT_CACHE.set(key, cat);
  return cat;
}

const POP16 = new Uint8Array(1 << 16);
for (let i = 1; i < (1 << 16); i++) POP16[i] = POP16[i >> 1] + (i & 1);
// 32-bit popcount (change (6)): q=5 needs m up to 20, so row masks reach
// bit 16+ where the bare POP16[x] of the q=7 code would read out of bounds.
function pc(x) { return POP16[x & 0xffff] + POP16[x >>> 16]; }

// ALL arrangements for q=5: tuples (a0,a1,a2,a3), each a_i in [0,4] (row cap
// q-1=4), summing to sigma.  No per-row lower bounds (none published for q=5).
function arrangementsQ5(sigma) {
  const out = [];
  for (let a0 = 0; a0 <= 4; a0++) for (let a1 = 0; a1 <= 4; a1++)
    for (let a2 = 0; a2 <= 4; a2++) for (let a3 = 0; a3 <= 4; a3++) {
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
  for (let p = 0; p < 2; p++) if (targets[p] < 4) completion.push(p);
  return { profile, fix: fixRows, free: freeRows, targets, completion };
}

// ---------- search core (same contract as the K1672..K1677 lineage, q=5 levels) ----------
// `placed` is two 32-bit masks, one per free row (bits x in [0,m)); the q=7
// single mask would wrap for 2m > 32 (m >= 17).
let NEED = null, aFree = null, rowCnt = null, placed0 = 0, placed1 = 0, failedSet = null;
let nodes = 0n, cap = 0n, aborted = false;
let CAT = null, TARGETS = null, COMPLETION = null;
let fillLeafs = 0, fillCap = 0, fillAborted = false;
let failedScratch = null;

function placedKey(m) { return placed0 * Math.pow(2, m) + placed1; }
function placedHas(t, m) { return (t < m ? ((placed0 >> t) & 1) : ((placed1 >> (t - m)) & 1)) === 1; }

function demandsOf(mFix) {
  const list = [];
  for (let p = 0; p < 2; p++) {
    if (pc(mFix[p]) < 4)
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
  for (const id of inc) if (aFree[id] === NEED[id]) return true;  // q=5: NEED=0 (aFree=0) is a valid block
  return false;
}
function tryPlace(cells, addOut) {
  const m = CAT.m;
  const delta = [0, 0];
  const toAdd = [];
  for (const t of cells) {
    if (!placedHas(t, m)) { toAdd.push(t); delta[(t / m) | 0]++; }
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
    if (t < m) placed0 |= (1 << t); else placed1 |= (1 << (t - m));
    rowCnt[(t / m) | 0]++;
    for (const id of CAT.incFree[t]) aFree[id]++;
    addOut.push(t);
  }
  return true;
}
function undo(addOut) {
  const m = CAT.m;
  for (const t of addOut) {
    if (t < m) placed0 &= ~(1 << t); else placed1 &= ~(1 << (t - m));
    rowCnt[(t / m) | 0]--;
    for (const id of CAT.incFree[t]) aFree[id]--;
  }
}
function completionOK() {
  const m = CAT.m;
  for (const p of COMPLETION) {
    for (let x = 0; x < m; x++) {
      const t = p * m + x;
      if (placedHas(t, m)) continue;
      const inc = CAT.incFree[t];
      let ok = false;
      for (const id of inc) if (aFree[id] === NEED[id]) { ok = true; break; }  // q=5: NEED=0 allowed
      if (!ok) return false;
    }
  }
  return true;
}
function fillAll() {
  const m = CAT.m;
  if (rowCnt[0] === TARGETS[0] && rowCnt[1] === TARGETS[1]) {
    fillLeafs++;
    if (fillLeafs > fillCap) { fillAborted = true; return false; }
    if (COMPLETION.length === 0) return true;
    return completionOK();
  }
  let r = 0;
  if (rowCnt[0] === TARGETS[0]) r = 1;
  else if (rowCnt[1] === TARGETS[1]) r = 0;
  else r = (TARGETS[0] - rowCnt[0] <= TARGETS[1] - rowCnt[1]) ? 0 : 1;
  for (let x = 0; x < m; x++) {
    const t = r * m + x;
    if (placedHas(t, m)) continue;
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
  const key = placedKey(CAT.m);
  if (failedSet.has(key)) return false;
  if (++nodes > cap) { aborted = true; return false; }
  let best = -1, bestLen = Infinity, anyUnsat = false;
  for (let di = 0; di < demands.length; di++) {
    if (satisfied(demands[di])) continue;
    anyUnsat = true;
    if (options[di].length < bestLen) { bestLen = options[di].length; best = di; }
    if (bestLen === 0) break;
  }
  if (!anyUnsat) {
    if (fillAll()) return true;
    failedSet.add(key);
    return false;
  }
  if (bestLen === 0) { failedSet.add(key); return false; }
  for (const o of options[best]) {
    const addOut = [];
    if (tryPlace(o.cells, addOut)) {
      if (visit(demands, options)) return true;
      undo(addOut);
      if (aborted || fillAborted) return false;
    }
  }
  failedSet.add(key);
  return false;
}
function searchPair(mFix, cat, targets, completion, capBig, fillCapBig) {
  CAT = cat; TARGETS = targets; COMPLETION = completion;
  cap = capBig; nodes = 0n; aborted = false; placed0 = 0; placed1 = 0;
  fillLeafs = 0; fillCap = fillCapBig; fillAborted = false;
  rowCnt = [0, 0];
  const NC = cat.NC;
  if (!NEED || NEED.length < NC) { NEED = new Int32Array(NC); aFree = new Int32Array(NC); }
  else { NEED.fill(0); aFree.fill(0); }
  for (let id = 0; id < NC; id++) {
    const f = pc(mFix[0] & cat.rFix[0][id]) + pc(mFix[1] & cat.rFix[1][id]);
    NEED[id] = 4 - f;           // q=5 block level 4; NEED=0 is a valid fixed-only block
  }
  const demands = demandsOf(mFix);
  // ---- q=5 quick check fast path: per-demand viability before option building
  for (const d of demands) {
    const inc = cat.incFix[d.p][d.x];
    let sat = false, viable = false;
    for (const id of inc) {
      const nd = NEED[id];
      if (nd === 0) { sat = true; break; }
      if (nd >= 1 && nd <= cat.cntFree[id]) { viable = true; }
    }
    if (sat) continue;
    if (!viable) return { status: 'quickfail', demand: d };
  }
  failedSet = failedScratch || (failedScratch = new Set());
  failedSet.clear();
  const options = buildOptions(demands);
  if (visit(demands, options)) {
    const rows = [[], [], [], []];
    for (let x = 0; x < cat.m; x++) {
      if ((mFix[0] >> x) & 1) rows[cat.fixPair[0]].push(x);
      if ((mFix[1] >> x) & 1) rows[cat.fixPair[1]].push(x);
    }
    for (let t = 0; t < 2 * cat.m; t++) if (placedHas(t, cat.m)) rows[cat.freePair[(t / cat.m) | 0]].push(t % cat.m);
    for (const r of rows) r.sort((a, b) => a - b);
    return { status: 'witness', rows, nodes: Number(nodes), fillLeafs };
  }
  if (fillAborted) return { status: 'unknown', reason: 'fillcap', nodes: Number(nodes), fillLeafs };
  return { status: aborted ? 'unknown' : 'eliminated', nodes: Number(nodes), fillLeafs };
}

const mode = process.argv[2];
const fs = require('fs');

if (mode === 'calib') {
  // q=5 catalog census m=4..20: circle counts must match the published K1641
  // counts for m=4..11 (5,10,17,28,39,62,85,112); m=12..20 are new census
  // values.  Also reports size histogram and max point incidence (for q=5
  // the q=7-style "incidences <= 2" structural input FAILS — documented).
  const published = { 4: 5, 5: 10, 6: 17, 7: 28, 8: 39, 9: 62, 10: 85, 11: 112 };
  let allOK = true;
  const out = [];
  for (let m = 4; m <= 20; m++) {
    const cat = buildCatalog(m, [0, 3], [1, 2]);
    const sizeHist = {};
    const inc = new Map();
    let maxInc = 0, maxIncAt = null;
    for (const c of cat.circles) {
      sizeHist[c.points.length] = (sizeHist[c.points.length] || 0) + 1;
      for (const k of c.points) {
        const v = (inc.get(k) || 0) + 1;
        inc.set(k, v);
        if (v > maxInc) { maxInc = v; maxIncAt = k; }
      }
    }
    let match = null;
    if (published[m] !== undefined) { match = (cat.NC === published[m]); if (!match) allOK = false; }
    out.push({ m, circles: cat.NC, published: published[m] !== undefined ? published[m] : null, match,
      sizeHist, maxPointIncidence: maxInc, maxIncidenceCell: maxIncAt !== null ? [maxIncAt % m, (maxIncAt / m) | 0] : null });
  }
  out.push({ calib: allOK ? 'PASS' : 'FAIL' });
  console.log(JSON.stringify(out, null, 1));
  process.exit(allOK ? 0 : 1);
}

if (mode === 'census') {
  const m = parseInt(process.argv[3]);
  const cat = buildCatalog(m, [0, 3], [1, 2]);
  const perCell = Array.from({ length: 4 }, () => Array(m).fill(0));
  const sizeHist = {};
  for (const c of cat.circles) {
    sizeHist[c.points.length] = (sizeHist[c.points.length] || 0) + 1;
    for (const k of c.points) perCell[(k / m) | 0][k % m]++;
  }
  console.log(JSON.stringify({ m, circles: cat.NC, sizeHist, perCellIncidence: perCell }, null, 1));
  process.exit(0);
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

if (mode === 'run') {
  const m = parseInt(process.argv[3]);
  const sigma = parseInt(process.argv[4]);
  const permStart = parseInt(process.argv[5]);
  const permEnd = parseInt(process.argv[6]);
  const capBig = BigInt(process.env.CAP_NODES || '20000000');
  const fillCapBig = parseInt(process.env.CAP_FILL || '2000000');
  const dumpPrefix = process.env.DUMP_SEARCHED || null;
  const pairFrom = parseInt(process.env.PAIR_FROM || '0');
  const pairTo = parseInt(process.env.PAIR_TO || '-1'); // -1 = no upper bound
  const dumpWitness = process.env.DUMP_WITNESS || null;
  const outPath = process.env.OUT || null;
  const t0 = Date.now();
  const allPerms = arrangementsQ5(sigma);
  const permEndC = Math.min(permEnd, allPerms.length);
  let witLines = [];
  const outLines = [];
  let totalPairs = 0, totalQF = 0, totalSearched = 0, totalUnk = 0, totalWit = 0;
  for (let pi = permStart; pi < permEndC; pi++) {
    const profile = allPerms[pi];
    const arr = arrangementOf(profile);
    const cat = buildCatalog(m, arr.fix, arr.free);
    const A0 = subsetMasks(m, profile[arr.fix[0]]);
    const A1 = subsetMasks(m, profile[arr.fix[1]]);
    let pairs = 0, quickfail = 0, searched = 0, eliminated = 0, unknown = 0, witnesses = 0;
    let maxNodes = 0, sumNodes = 0n, maxFill = 0, sumFill = 0n, reachedFill = 0;
    let firstWitness = null;
    const searchedPairs = [];
    const permPairs = A0.length * A1.length;
    let pairIdx = -1;
    outer:
    for (let i = 0; i < A0.length; i++) for (let j = 0; j < A1.length; j++) {
      pairIdx++;
      if (pairIdx < pairFrom) continue;
      if (pairTo >= 0 && pairIdx >= pairTo) break outer;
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
        if (dumpWitness) witLines.push(JSON.stringify({ m, q: 5, size: sigma, profile, perm: pi, i, j, rows: res.rows }));
        break outer;
      }
      else if (res.status === 'unknown') unknown++;
      else eliminated++;
    }
    if (dumpPrefix) fs.writeFileSync(`${dumpPrefix}_s${sigma}_p${pi}.csv`, searchedPairs.join('\n') + (searchedPairs.length ? '\n' : ''));
    const rec = { perm: pi, profile, fix: arr.fix, free: arr.free, targets: arr.targets, completion: arr.completion,
      pairFrom, pairTo: pairTo < 0 ? permPairs : Math.min(pairTo, permPairs), permPairs, partial: pairFrom > 0 || (pairTo >= 0 && pairTo < permPairs),
      fixSizes: [profile[arr.fix[0]], profile[arr.fix[1]]], pairs, quickfail, searched, eliminated, unknown,
      witnesses, reachedFill, fill_stats: { max: maxFill, sum: Number(sumFill) },
      nodes_stats: { max: maxNodes, sum: Number(sumNodes) }, first_witness: firstWitness };
    outLines.push(JSON.stringify(rec));
    if (outPath) fs.appendFileSync(outPath, JSON.stringify(rec) + '\n');
    totalPairs += pairs; totalQF += quickfail; totalSearched += searched; totalUnk += unknown; totalWit += witnesses;
    console.error(JSON.stringify({ perm: pi, profile: profile.join(','), pairs, quickfail, searched, unknown, witnesses, ms: Date.now() - t0 }));
  }
  if (dumpWitness && witLines.length) fs.appendFileSync(dumpWitness, witLines.join('\n') + '\n');
  // (records are already flushed per-perm above)
  console.log(JSON.stringify({ summary: 'mu5-profile-sweep', q: 5, m, sigma, permStart, permEnd: permEndC, perms: allPerms.length,
    total: { pairs: totalPairs, quickfail: totalQF, searched: totalSearched, unknown: totalUnk, witnesses: totalWit },
    ms: Date.now() - t0 }));
  process.exit(totalWit > 0 ? 0 : (totalUnk > 0 ? 4 : 3));
}

if (mode === 'merge') {
  // merge <m> <sigma> <jsonl...> — merge chunked run outputs into one result
  // JSON (same schema as the K1677 result files), verifying perm coverage.
  const m = parseInt(process.argv[3]);
  const sigma = parseInt(process.argv[4]);
  const files = process.argv.slice(5);
  const byPerm = new Map();
  for (const f of files) {
    const lines = fs.readFileSync(f, 'utf8').split('\n').filter(Boolean);
    for (const line of lines) {
      const rec = JSON.parse(line);
      if (byPerm.has(rec.perm)) throw new Error('duplicate perm ' + rec.perm);
      byPerm.set(rec.perm, rec);
    }
  }
  const perms = arrangementsQ5(sigma).length;
  const missing = [];
  for (let p = 0; p < perms; p++) if (!byPerm.has(p)) missing.push(p);
  if (missing.length) { console.error('missing perms: ' + JSON.stringify(missing)); process.exit(4); }
  const arrangements = [];
  let total = { pairs: 0, quickfail: 0, searched: 0, unknown: 0, witnesses: 0 };
  for (let p = 0; p < perms; p++) {
    const r = byPerm.get(p);
    arrangements.push(r);
    total.pairs += r.pairs; total.quickfail += r.quickfail; total.searched += r.searched;
    total.unknown += r.unknown; total.witnesses += r.witnesses;
  }
  console.log(JSON.stringify({ summary: 'mu5-profile-sweep', q: 5, m, sigma, perms,
    total, arrangements }, null, 1));
  process.exit(total.unknown > 0 ? 4 : (total.witnesses > 0 ? 0 : 3));
}

if (!mode) { console.error('no mode'); process.exit(1); }