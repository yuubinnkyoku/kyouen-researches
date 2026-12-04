// mu415_twotarget.js — decide mu(4,m) for the Sigma=18 layer on 4 x m (q=6).
//
// Setting (m=15): by the published per-A elimination (four-row-q6-bounds-m10-m15,
// unknown_subsets=0 for every target subset), every maximal safe configuration on
// 4x15 has inner rows (y=1,2) FULL (5 stones) and outer rows (y=0,3) with >=4 stones.
// Hence Sigma=18 maximal configs are exactly rows (4,5,5,4).
//
// This script exhaustively decides whether such a configuration exists:
//   fix A0 (row 0, |A0|=4) and A3 (row 3, |A3|=4);
//   search rows 1,2 (exactly 5 stones each) such that
//     (safety)  for every catalog circle c:  f[c] + a12[c] <= 5
//               (f[c] = stones of A0 u A3 on c; a12[c] = stones of rows 1,2 on c)
//     (block)   every empty cell x of rows 0,3 has a circle c ~ x with f[c]+a12[c] = 5.
//   Rows 1,2 are full, so their empty cells are auto-blocked (a 6th stone in the row
//   would be 6 collinear). Rows 0,3 have 4 stones, so a 5th in-row stone is legal and
//   circle blocking is required. Horizontal rows are the only >=6-point lines on 4xm.
//
// A witness  => mu(4,15) = 18 (lower bound 18 is published).
// No witness and no UNKNOWN pair => mu(4,15) = 19.
//
// The circle catalog generator is copied VERBATIM from the published
// q48_q6_exclusion.js (four-row-q6-bounds-m10-m15-20261204), which reproduces the
// known circle census for m=6..16 (17,24,35,46,61,76,95,114,137,162,191).
//
// Modes:
//   node mu415_twotarget.js calib              -- circle census m=6..16
//   node mu415_twotarget.js control            -- positive control: published 19-stone
//                                                m=15 witness, rows 0,3 fixed
//   node mu415_twotarget.js search <m> [cap]  -- full (A0,A3) enumeration (default m=15)
'use strict';

// ---------- circle generation (VERBATIM from published q48_q6_exclusion.js) ----------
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

// ---------- catalog ----------
function buildCatalog(m) {
  const circles = generateCircles(m);
  const NC = circles.length;
  const r0 = new Int32Array(NC), r3 = new Int32Array(NC);
  const pts12 = new Array(NC);
  const cnt12 = new Int32Array(NC);
  for (let id = 0; id < NC; id++) {
    pts12[id] = [];
    for (const k of circles[id].points) {
      const y = (k / m) | 0, x = k % m;
      if (y === 0) r0[id] |= 1 << x;
      else if (y === 3) r3[id] |= 1 << x;
      else pts12[id].push((y - 1) * m + x);
    }
    cnt12[id] = pts12[id].length;
  }
  const inc0 = Array.from({ length: m }, () => []);
  const inc3 = Array.from({ length: m }, () => []);
  const inc12 = Array.from({ length: 2 * m }, () => []);
  for (let id = 0; id < NC; id++) {
    for (let x = 0; x < m; x++) {
      if (r0[id] & (1 << x)) inc0[x].push(id);
      if (r3[id] & (1 << x)) inc3[x].push(id);
    }
    for (const t of pts12[id]) inc12[t].push(id);
  }
  return { circles, NC, r0, r3, pts12, cnt12, inc0, inc3, inc12, m };
}

const POP15 = new Uint8Array(1 << 15);
for (let i = 1; i < (1 << 15); i++) POP15[i] = POP15[i >> 1] + (i & 1);
function pc15(x) { return POP15[x]; }

// list of k-subset masks of 0..m-1, deterministic order
function subsetMasks(m, k) {
  const out = [];
  const rec = (start, rem, cur) => {
    if (rem === 0) { out.push(cur); return; }
    for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x));
  };
  rec(0, k, 0);
  return out;
}

// ---------- per-pair search ----------
// Global state for the inner DFS (reset per pair).
let NEED = null;        // Int32Array per circle: 5 - f[c]
let a12 = null;         // Int32Array per circle: current rows-1,2 stones on c
let rowCnt = null;      // [row1, row2]
let placed = 0;         // 30-bit mask over rows 1,2 cells
let failedSet = null;
let nodes = 0, cap = 0n, aborted = false;
let CAT = null;
let witnessRows = null;

function demandsOf(a0mask, a3mask) {
  // Demand cells: empty cells of rows 0 and 3, but ONLY if the row is not full:
  // a row with 5 stones auto-blocks its own empty cells (a 6th stone in the row
  // would be 6 collinear). In the Sigma=18 search both outer rows have 4 stones,
  // so all their empty cells are demands.
  const list = [];
  if (pc15(a0mask) < 5) for (let x = 0; x < CAT.m; x++) if (!(a0mask & (1 << x))) list.push({ row: 0, x });
  if (pc15(a3mask) < 5) for (let x = 0; x < CAT.m; x++) if (!(a3mask & (1 << x))) list.push({ row: 3, x });
  return list;
}

function buildOptions(demands) {
  // per demand: list of options {id, cells:[...]} (cells: subset of pts12[id] of size NEED[id])
  const per = demands.map(d => {
    const inc = d.row === 0 ? CAT.inc0[d.x] : CAT.inc3[d.x];
    const opts = [];
    for (const id of inc) {
      if (NEED[id] >= 1 && NEED[id] <= CAT.cnt12[id]) {
        const cells = CAT.pts12[id];
        const need = NEED[id];
        const n = cells.length;
        for (let bits = 0; bits < (1 << n); bits++) {
          if (POP15[bits] !== need) continue; // n<=4 so bits < 16
          const T = [];
          for (let i = 0; i < n; i++) if ((bits >> i) & 1) T.push(cells[i]);
          opts.push({ id, cells: T });
        }
      }
    }
    return opts;
  });
  return per;
}

function satisfied(d, options) {
  const inc = d.row === 0 ? CAT.inc0[d.x] : CAT.inc3[d.x];
  for (const id of inc) if (a12[id] === NEED[id] && NEED[id] >= 1) return true;
  return false;
}

function tryPlace(cells, addOut) {
  // check capacity + safety for placing the not-yet-placed cells; mutate counts on success
  const delta = [0, 0];
  const toAdd = [];
  for (const t of cells) {
    if (!((placed >> t) & 1)) { toAdd.push(t); delta[(t / CAT.m) | 0]++; }
  }
  if (rowCnt[0] + delta[0] > 5 || rowCnt[1] + delta[1] > 5) return false;
  // safety: for each circle touched by toAdd, projected count <= NEED
  const touched = [];
  for (const t of toAdd) {
    for (const id of CAT.inc12[t]) {
      // projected addition on id: count of toAdd on id
      let extra = 0;
      for (const v of toAdd) {
        // is v on circle id?
        if (CAT.pts12[id].indexOf(v) >= 0) extra++;
      }
      if (a12[id] + extra > NEED[id]) return false;
    }
  }
  // mutate
  for (const t of toAdd) {
    placed |= (1 << t);
    rowCnt[(t / CAT.m) | 0]++;
    for (const id of CAT.inc12[t]) a12[id]++;
    addOut.push(t);
  }
  return true;
}

function undo(addOut) {
  for (const t of addOut) {
    placed &= ~(1 << t);
    rowCnt[(t / CAT.m) | 0]--;
    for (const id of CAT.inc12[t]) a12[id]--;
  }
}

function fillRows() {
  // fill rows 1,2 to exactly 5 stones each, keeping safety (a12[id] <= NEED[id]).
  if (rowCnt[0] === 5 && rowCnt[1] === 5) return true;
  // pick the row with fewer stones (deterministic), try its free cells in order
  let r = 0;
  if (rowCnt[0] === 5) r = 1; else if (rowCnt[1] === 5) r = 0;
  else r = rowCnt[0] <= rowCnt[1] ? 0 : 1;
  for (let x = 0; x < CAT.m; x++) {
    const t = r * CAT.m + x;
    if ((placed >> t) & 1) continue;
    const addOut = [];
    if (tryPlace([t], addOut)) {
      if (fillRows()) return true;
      undo(addOut);
    }
  }
  return false;
}

function visit(demands, options) {
  if (failedSet.has(placed)) return false;
  if (++nodes > cap) { aborted = true; return false; }
  // find unsatisfied demand with fewest options
  let best = -1, bestLen = Infinity, anyUnsat = false;
  for (let di = 0; di < demands.length; di++) {
    if (satisfied(demands[di], options[di])) continue;
    anyUnsat = true;
    // count viable options (cheap pre-filter: cells not violating capacity is checked in tryPlace)
    if (options[di].length < bestLen) { bestLen = options[di].length; best = di; }
    if (bestLen === 0) break;
  }
  if (!anyUnsat) {
    if (fillRows()) return true;
    failedSet.add(placed);
    return false;
  }
  if (bestLen === 0) { failedSet.add(placed); return false; }
  const opts = options[best];
  for (const o of opts) {
    const addOut = [];
    if (tryPlace(o.cells, addOut)) {
      if (visit(demands, options)) return true;
      undo(addOut);
      if (aborted) return false;
    }
  }
  failedSet.add(placed);
  return false;
}

function searchPair(a0mask, a3mask, cat, capBig) {
  CAT = cat;
  cap = capBig; nodes = 0; aborted = false; placed = 0;
  rowCnt = [0, 0];
  failedSet = new Set();
  const NC = cat.NC;
  NEED = new Int32Array(NC);
  a12 = new Int32Array(NC);
  let feasible = true;
  for (let id = 0; id < NC; id++) {
    const f = pc15(a0mask & cat.r0[id]) + pc15(a3mask & cat.r3[id]);
    NEED[id] = 5 - f;
    if (NEED[id] < 0) { feasible = false; break; }  // f<=4 always, cannot happen
  }
  if (!feasible) return { status: 'infeasible' };
  const demands = demandsOf(a0mask, a3mask);
  const options = buildOptions(demands);
  for (let di = 0; di < demands.length; di++) {
    if (options[di].length === 0) return { status: 'quickfail', demand: demands[di] };
  }
  if (visit(demands, options)) {
    // build witness rows
    const rows = [[], [], [], []];
    for (let x = 0; x < cat.m; x++) if ((a0mask >> x) & 1) rows[0].push(x);
    for (let x = 0; x < cat.m; x++) if ((a3mask >> x) & 1) rows[3].push(x);
    for (let t = 0; t < 2 * cat.m; t++) if ((placed >> t) & 1) rows[1 + ((t / cat.m) | 0)].push(t % cat.m);
    for (const r of rows) r.sort((a, b) => a - b);
    witnessRows = rows;
    return { status: 'witness', rows, nodes: Number(nodes) };
  }
  return { status: aborted ? 'unknown' : 'eliminated', nodes: Number(nodes) };
}

// ---------- modes ----------
const mode = process.argv[2] || 'search';

if (mode === 'calib') {
  const expect = { 6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114, 14: 137, 15: 162, 16: 191 };
  let allOK = true;
  for (let m = 6; m <= 16; m++) {
    const cat = buildCatalog(m);
    const ok = cat.NC === expect[m];
    if (!ok) allOK = false;
    console.log(JSON.stringify({ m, circles: cat.NC, expect: expect[m], ok }));
  }
  console.log(JSON.stringify({ calib: allOK ? 'PASS' : 'FAIL' }));
  process.exit(allOK ? 0 : 1);
}

if (mode === 'control') {
  // Published 19-stone m=15 witness (best_witnesses.json, four-row-q6-bounds):
  // rows [0,1,4,6], [4,5,8,9,11], [2,3,6,11,12], [3,4,5,9,10].
  // Fix rows 0 and 3; the inner search must find rows 1,2 with 5+5 stones
  // satisfying safety + all row-0/3 demands. Also direct-check the witness rows.
  const m = 15;
  const cat = buildCatalog(m);
  const W = [[0, 1, 4, 6], [4, 5, 8, 9, 11], [2, 3, 6, 11, 12], [3, 4, 5, 9, 10]];
  const a0 = W[0].reduce((a, x) => a | (1 << x), 0);
  const a3 = W[3].reduce((a, x) => a | (1 << x), 0);
  // direct check of the witness's own rows 1,2
  const NEEDc = new Int32Array(cat.NC);
  const a12c = new Int32Array(cat.NC);
  for (let id = 0; id < cat.NC; id++) {
    const f = pc15(a0 & cat.r0[id]) + pc15(a3 & cat.r3[id]);
    NEEDc[id] = 5 - f;
    let s = 0;
    for (const t of cat.pts12[id]) {
      const y = 1 + ((t / m) | 0), x = t % m;
      if (W[y].indexOf(x) >= 0) s++;
    }
    a12c[id] = s;
  }
  let safetyOK = true, badCircle = -1;
  for (let id = 0; id < cat.NC; id++) if (a12c[id] > NEEDc[id]) { safetyOK = false; badCircle = id; break; }
  // demands: empty cells of rows 0,3 that are NOT auto-blocked (row with <5 stones)
  const dem = [];
  for (let x = 0; x < m; x++) if (W[0].indexOf(x) < 0) dem.push({ row: 0, x });
  // row 3 has 5 stones (full) -> its empty cells are auto-blocked; rows 1,2 full too.
  const blocked = dem.map(d => {
    const inc = d.row === 0 ? cat.inc0[d.x] : cat.inc3[d.x];
    for (const id of inc) if (NEEDc[id] >= 1 && a12c[id] === NEEDc[id]) return true;
    return false;
  });
  const allBlocked = blocked.every(b => b);
  // run the search
  const res = searchPair(a0, a3, cat, 20000000n);
  console.log(JSON.stringify({
    control: 'm15-published-witness', circles: cat.NC,
    witness_own_rows_safety: safetyOK, witness_all_demands_blocked: allBlocked,
    blocked_count: blocked.filter(Boolean).length, demands: dem.length,
    search: { status: res.status, nodes: res.nodes, rows: res.rows || null }
  }, null, 1));
  process.exit(res.status === 'witness' && safetyOK && allBlocked ? 0 : 1);
}

if (mode === 'search') {
  const m = parseInt(process.argv[3] || '15');
  const capBig = BigInt(process.argv[4] || '20000000');
  const t0 = Date.now();
  const cat = buildCatalog(m);
  const A = subsetMasks(m, 4);   // 4-stone outer rows
  let pairs = 0, quickfail = 0, searched = 0, eliminated = 0, unknown = 0, witnesses = 0;
  const unknownList = [];
  let firstWitness = null;
  let maxNodes = 0, sumNodes = 0;
  const hist = { '1-10': 0, '11-100': 0, '101-1000': 0, '1001-10000': 0, '10001-100000': 0, '100001-1e6': 0, '>1e6': 0 };
  const searchedPairsFile = [];
  outer:
  for (let i = 0; i < A.length; i++) {
    for (let j = 0; j < A.length; j++) {
      pairs++;
      const res = searchPair(A[i], A[j], cat, capBig);
      if (res.status === 'quickfail') { quickfail++; continue; }
      searched++;
      searchedPairsFile.push(i + ',' + j);
      const n = res.nodes || 0;
      sumNodes += n; if (n > maxNodes) maxNodes = n;
      if (n <= 10) hist['1-10']++; else if (n <= 100) hist['11-100']++; else if (n <= 1000) hist['101-1000']++;
      else if (n <= 10000) hist['1001-10000']++; else if (n <= 100000) hist['10001-100000']++;
      else if (n <= 1000000) hist['100001-1e6']++; else hist['>1e6']++;
      if (res.status === 'witness') {
        witnesses++;
        firstWitness = { a0: A[i], a3: A[j], rows: res.rows, nodes: res.nodes };
        break outer;
      } else if (res.status === 'unknown') {
        unknown++;
        if (unknownList.length < 100) unknownList.push({ a0: A[i], a3: A[j], nodes: res.nodes });
      } else eliminated++;
    }
    if ((i & 63) === 63 || i === A.length - 1) {
      console.error(JSON.stringify({ progress: i + 1, of: A.length, pairs, quickfail, searched, eliminated, unknown, witnesses, ms: Date.now() - t0 }));
    }
  }
  const fs = require('fs');
  if (process.env.DUMP_SEARCHED) fs.writeFileSync(process.env.DUMP_SEARCHED, searchedPairsFile.join('\n') + '\n');
  console.log(JSON.stringify({
    summary: 'two-outer-deficient-enumeration', m, circles: cat.NC,
    outer_subsets: A.length, pairs, quickfail, searched, eliminated, unknown, witnesses,
    nodes_stats: { max: maxNodes, sum: sumNodes, hist },
    first_witness: firstWitness, ms: Date.now() - t0
  }, null, 1));
  process.exit(witnesses > 0 ? 0 : (unknown > 0 ? 4 : 3));
}
